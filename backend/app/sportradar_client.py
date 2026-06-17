"""Thin async client around the Sportradar Squash API (General Sport API v2
family, the same shape Sportradar uses for badminton / table tennis /
volleyball). See README.md for notes on confirming exact field names
against your own trial key sandbox, since Sportradar gates full schema
docs behind a login.

Endpoints used:
    GET /{locale}/seasons/{urn_season}/standings   -> world rankings
    GET /{locale}/schedules/{date}/summaries       -> fixtures for one day
    GET /{locale}/schedules/live/summaries         -> currently live matches

Sportradar trial keys are tightly rate limited, so every outgoing call
goes through a small async lock that enforces a minimum gap between
requests, and every result is cached (see cache.py) before it is
returned to the frontend.
"""
import asyncio
import logging
import time
from datetime import date, timedelta
from typing import Any

import httpx

from .cache import cache
from .config import Settings

logger = logging.getLogger(__name__)


class SportradarError(RuntimeError):
    """Raised when Sportradar can't be reached or returns an error status."""


class SportradarClient:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._lock = asyncio.Lock()
        self._last_request_at = 0.0

    async def _throttle(self) -> None:
        async with self._lock:
            wait = self._settings.sportradar_min_request_interval - (
                time.monotonic() - self._last_request_at
            )
            if wait > 0:
                await asyncio.sleep(wait)
            self._last_request_at = time.monotonic()

    async def _get(self, path: str, cache_key: str, ttl: float) -> dict[str, Any]:
        cached = cache.get(cache_key)
        if cached is not None:
            return cached

        await self._throttle()
        url = f"{self._settings.sportradar_base_url}{path}"
        params = {"api_key": self._settings.sportradar_api_key}
        
        logger.info(f"Calling Sportradar: {url}")

        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(url, params=params)
        except httpx.HTTPError as exc:
            raise SportradarError(f"Network error calling Sportradar: {exc}") from exc

        if response.status_code == 429:
            raise SportradarError("Sportradar rate limit hit (429). Try again shortly.")
        if response.status_code >= 400:
            raise SportradarError(
                f"Sportradar returned HTTP {response.status_code} for {url}"
            )

        try:
            data = response.json()
        except ValueError as exc:
            raise SportradarError(f"Sportradar returned non-JSON for {path}") from exc

        cache.set(cache_key, data, ttl)
        return data

    async def get_rankings(self) -> dict[str, Any]:
        """Get current season standings/rankings."""
        # Fetch seasons to get the current one's URN
        seasons = await self._get(
            f"/{self._settings.sportradar_language}/seasons", "seasons_list", 86400
        )
        
        urn_season = seasons.get("seasons", [{}])[0].get("id")
        if not urn_season:
            raise SportradarError("Could not determine current season URN")
        
        return await self._get(
            f"/{self._settings.sportradar_language}/seasons/{urn_season}/standings",
            f"standings:{urn_season}",
            self._settings.cache_ttl_rankings
        )

    async def get_schedule(self, for_date: date) -> dict[str, Any]:
        iso = for_date.isoformat()
        return await self._get(
            f"/{self._settings.sportradar_language}/schedules/{iso}/summaries",
            f"schedule:{iso}",
            self._settings.cache_ttl_schedule,
        )

    async def get_schedule_range(self, days_ahead: int = 7, days_back: int = 1) -> list[dict[str, Any]]:
        """Fetch several days of schedule and flatten into one list of
        sport events. Sportradar's daily-schedule endpoint is the most
        reliable way to sweep for events in a given country."""
        today = date.today()
        events: list[dict[str, Any]] = []
        for offset in range(-days_back, days_ahead + 1):
            day = today + timedelta(days=offset)
            try:
                payload = await self.get_schedule(day)
            except SportradarError:
                continue
            events.extend(payload.get("sport_events", []))
        return events

    async def get_live_summaries(self) -> dict[str, Any]:
        return await self._get(
            f"/{self._settings.sportradar_language}/schedules/live/summaries", "live", self._settings.cache_ttl_live
        )
