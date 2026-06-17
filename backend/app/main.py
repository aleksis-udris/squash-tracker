"""Squash Tournament Tracker API.

Serves four read-only feeds for the frontend: rankings, Sweden matches,
live matches, plus a health check. This is a standalone JSON API — the
Vue 3 frontend is a separate project/process and talks to it over HTTP
(CORS is configured via CORS_ORIGINS in .env).
"""
import logging
from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .adapters import adapt_live_summary, adapt_rankings, adapt_schedule_event, is_in_sweden
from .config import get_settings
from .mock_data import MOCK_LIVE_MATCHES, MOCK_RANKINGS, MOCK_SWEDEN_MATCHES
from .models import LiveMatchesResponse, MatchesResponse, RankingsResponse
from .sportradar_client import SportradarClient, SportradarError

logger = logging.getLogger(__name__)

settings = get_settings()
client = SportradarClient(settings)

app = FastAPI(
    title="Squash Tournament Tracker API",
    description="Read-only feeds for global rankings, Sweden fixtures, and live squash scores.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_methods=["GET"],
    allow_headers=["*"],
)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "live_credentials_configured": settings.has_live_credentials}


@app.get("/api/rankings", response_model=RankingsResponse)
async def get_rankings() -> RankingsResponse:
    if settings.has_live_credentials:
        try:
            raw = await client.get_rankings()
            parsed = adapt_rankings(raw)
            return RankingsResponse(source="live", updated_at=_now(), **parsed)
        except SportradarError as e:
            logger.error(f"Sportradar error: {e}")
    return RankingsResponse(source="mock", updated_at=_now(), **MOCK_RANKINGS)


@app.get("/api/matches/sweden", response_model=MatchesResponse)
async def get_sweden_matches() -> MatchesResponse:
    if settings.has_live_credentials:
        try:
            events = await client.get_schedule_range(days_ahead=7, days_back=1)
            matches = [adapt_schedule_event(e) for e in events if is_in_sweden(e)]
            return MatchesResponse(
                source="live", updated_at=_now(), count=len(matches), matches=matches
            )
        except SportradarError as e:
            logger.error(f"Sportradar error: {e}")
    return MatchesResponse(
        source="mock",
        updated_at=_now(),
        count=len(MOCK_SWEDEN_MATCHES),
        matches=MOCK_SWEDEN_MATCHES,
    )


@app.get("/api/matches/live", response_model=LiveMatchesResponse)
async def get_live_matches() -> LiveMatchesResponse:
    if settings.has_live_credentials:
        try:
            raw = await client.get_live_summaries()
            matches = [adapt_live_summary(s) for s in raw.get("summaries", []) or []]
            return LiveMatchesResponse(
                source="live", updated_at=_now(), count=len(matches), matches=matches
            )
        except SportradarError as e:
            logger.error(f"Sportradar error: {e}")
    return LiveMatchesResponse(
        source="mock",
        updated_at=_now(),
        count=len(MOCK_LIVE_MATCHES),
        matches=MOCK_LIVE_MATCHES,
    )
