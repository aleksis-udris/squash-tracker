"""Translate raw Sportradar payloads into the shapes models.py expects.

Sportradar's General Sport API family (the structure Squash, Badminton,
and Table Tennis all share) is consistent but verbose, and a few field
names differ slightly by sport/competition. Every lookup here is
defensive (`.get` with fallbacks) on purpose: a missing field should
degrade to "unknown", never crash a page.
"""
from typing import Any


def _competitor_country(competitor: dict[str, Any]) -> str | None:
    return (
        competitor.get("country_code")
        or competitor.get("country")
        or competitor.get("nationality")
    )


def _split_competitors(sport_event: dict[str, Any]) -> tuple[dict | None, dict | None]:
    home, away = None, None
    for c in sport_event.get("competitors", []) or []:
        qualifier = (c.get("qualifier") or "").lower()
        entry = {"name": c.get("name", "Unknown"), "country": _competitor_country(c)}
        if qualifier == "home" or home is None:
            home = home or entry
        elif qualifier == "away" or away is None:
            away = away or entry
    return home, away


def _competition_name(sport_event: dict[str, Any]) -> str | None:
    ctx = sport_event.get("sport_event_context", {}) or {}
    competition = ctx.get("competition", {}) or {}
    return competition.get("name") or sport_event.get("competition_name")


def _venue_label(sport_event: dict[str, Any]) -> str | None:
    venue = sport_event.get("venue", {}) or {}
    name = venue.get("name")
    city = venue.get("city_name")
    if name and city:
        return f"{name}, {city}"
    return name or city


def _round_label(sport_event: dict[str, Any]) -> str | None:
    round_info = sport_event.get("tournament_round", {}) or {}
    return round_info.get("name") or (
        f"Round {round_info['number']}" if round_info.get("number") else None
    )


def _venue_country_codes(sport_event: dict[str, Any]) -> set[str]:
    venue = sport_event.get("venue", {}) or {}
    codes = set()
    for key in ("country_code", "country_name", "country"):
        value = venue.get(key)
        if value:
            codes.add(str(value).strip().lower())
    return codes


def is_in_sweden(sport_event: dict[str, Any]) -> bool:
    """Best-effort match on venue country, with a competition-name
    fallback for cases where Sportradar leaves venue fields sparse."""
    codes = _venue_country_codes(sport_event)
    if codes & {"swe", "se", "sweden"}:
        return True
    competition = (_competition_name(sport_event) or "").lower()
    return "sweden" in competition or "swedish" in competition


def adapt_schedule_event(sport_event: dict[str, Any]) -> dict[str, Any]:
    home, away = _split_competitors(sport_event)
    return {
        "id": sport_event.get("id", "unknown"),
        "competition": _competition_name(sport_event),
        "venue": _venue_label(sport_event),
        "round": _round_label(sport_event),
        "scheduled": sport_event.get("start_time"),
        "home": home,
        "away": away,
        "status": (sport_event.get("sport_event_status", {}) or {}).get("status"),
    }


def adapt_live_summary(summary: dict[str, Any]) -> dict[str, Any]:
    sport_event = summary.get("sport_event", {}) or {}
    status = summary.get("sport_event_status", {}) or {}
    home, away = _split_competitors(sport_event)

    game_scores: list[dict[str, Any]] = []
    for idx, period in enumerate(status.get("period_scores", []) or [], start=1):
        game_scores.append(
            {
                "game": idx,
                "home": period.get("home_score"),
                "away": period.get("away_score"),
            }
        )

    return {
        "id": sport_event.get("id", "unknown"),
        "competition": _competition_name(sport_event),
        "venue": _venue_label(sport_event),
        "round": _round_label(sport_event),
        "status": status.get("status"),
        "match_status": status.get("match_status"),
        "current_game": len(game_scores) or None,
        "home": home,
        "away": away,
        "game_scores": game_scores,
    }


def adapt_rankings(raw: dict[str, Any]) -> dict[str, list[dict[str, Any]]]:
    men: list[dict[str, Any]] = []
    women: list[dict[str, Any]] = []

    for ranking_list in raw.get("rankings", []) or []:
        label = f"{ranking_list.get('gender', '')} {ranking_list.get('type', '')} {ranking_list.get('name', '')}".lower()
        bucket = women if "women" in label else men if "men" in label else None
        if bucket is None:
            continue
        for entry in ranking_list.get("competitor_rankings", []) or []:
            competitor = entry.get("competitor", {}) or {}
            bucket.append(
                {
                    "rank": entry.get("rank", 0),
                    "name": competitor.get("name", "Unknown"),
                    "country": _competitor_country(competitor),
                    "points": entry.get("points"),
                    "movement": entry.get("movement"),
                }
            )

    men.sort(key=lambda r: r["rank"])
    women.sort(key=lambda r: r["rank"])
    return {"men": men, "women": women}
