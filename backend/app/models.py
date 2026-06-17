"""Response models. Kept intentionally loose (lots of Optional fields)
because real-world sport feeds vary slightly by competition and the app
should degrade gracefully rather than 500 on a missing field.
"""
from typing import Any, Literal, Optional

from pydantic import BaseModel


class Competitor(BaseModel):
    name: str
    country: Optional[str] = None


class RankingEntry(BaseModel):
    rank: int
    name: str
    country: Optional[str] = None
    points: Optional[float] = None
    movement: Optional[int] = None


class RankingsResponse(BaseModel):
    source: Literal["live", "mock"]
    updated_at: str
    men: list[RankingEntry] = []
    women: list[RankingEntry] = []


class MatchEntry(BaseModel):
    id: str
    competition: Optional[str] = None
    venue: Optional[str] = None
    round: Optional[str] = None
    scheduled: Optional[str] = None
    home: Optional[Competitor] = None
    away: Optional[Competitor] = None
    status: Optional[str] = None


class MatchesResponse(BaseModel):
    source: Literal["live", "mock"]
    updated_at: str
    count: int
    matches: list[MatchEntry] = []


class GameScore(BaseModel):
    game: int
    home: Optional[int] = None
    away: Optional[int] = None


class LiveMatchEntry(BaseModel):
    id: str
    competition: Optional[str] = None
    venue: Optional[str] = None
    round: Optional[str] = None
    status: Optional[str] = None
    match_status: Optional[str] = None
    current_game: Optional[int] = None
    home: Optional[Competitor] = None
    away: Optional[Competitor] = None
    game_scores: list[GameScore] = []


class LiveMatchesResponse(BaseModel):
    source: Literal["live", "mock"]
    updated_at: str
    count: int
    matches: list[LiveMatchEntry] = []


class ErrorDetail(BaseModel):
    detail: str
    raw: Optional[Any] = None
