"""Fallback demo data.

Used whenever no Sportradar API key is configured, or a live call fails,
so the four pages always have something real-looking to render. Every
payload returned to the frontend includes a `source` field set to
"mock" in this case, so the UI can show a small "demo data" badge.
"""

MOCK_RANKINGS = {
    "men": [
        {"rank": 1, "name": "Mostafa Asal", "country": "EGY", "points": 11020, "movement": 0},
        {"rank": 2, "name": "Ali Farag", "country": "EGY", "points": 9870, "movement": 1},
        {"rank": 3, "name": "Diego Elias", "country": "PER", "points": 8930, "movement": -1},
        {"rank": 4, "name": "Mohamed ElShorbagy", "country": "EGY", "points": 8410, "movement": 0},
        {"rank": 5, "name": "Paul Coll", "country": "NZL", "points": 7995, "movement": 2},
        {"rank": 6, "name": "Marwan ElShorbagy", "country": "EGY", "points": 6870, "movement": -1},
        {"rank": 7, "name": "Victor Crouin", "country": "FRA", "points": 6420, "movement": 3},
        {"rank": 8, "name": "Mazen Hesham", "country": "EGY", "points": 6105, "movement": 0},
    ],
    "women": [
        {"rank": 1, "name": "Nour El Sherbini", "country": "EGY", "points": 10890, "movement": 0},
        {"rank": 2, "name": "Nouran Gohar", "country": "EGY", "points": 9760, "movement": 0},
        {"rank": 3, "name": "Hania El Hammamy", "country": "EGY", "points": 8540, "movement": 1},
        {"rank": 4, "name": "Nele Gilis", "country": "BEL", "points": 7330, "movement": -1},
        {"rank": 5, "name": "Amina Orfi", "country": "EGY", "points": 6980, "movement": 2},
        {"rank": 6, "name": "Olivia Fiechter", "country": "USA", "points": 5640, "movement": 0},
        {"rank": 7, "name": "Tinne Gilis", "country": "BEL", "points": 5410, "movement": -2},
        {"rank": 8, "name": "Sarah-Jane Perry", "country": "ENG", "points": 5120, "movement": 1},
    ],
}

MOCK_SWEDEN_MATCHES = [
    {
        "id": "sr:sport_event:demo-se-1",
        "competition": "Swedish Open",
        "venue": "Eriksdalshallen, Stockholm",
        "round": "Quarter-final",
        "scheduled": "2026-06-19T17:00:00+02:00",
        "home": {"name": "Hannes Hellman", "country": "SWE"},
        "away": {"name": "Daniel Mekbib", "country": "SWE"},
        "status": "not_started",
    },
    {
        "id": "sr:sport_event:demo-se-2",
        "competition": "Swedish Open",
        "venue": "Eriksdalshallen, Stockholm",
        "round": "Quarter-final",
        "scheduled": "2026-06-19T19:00:00+02:00",
        "home": {"name": "Filip Nielsen", "country": "DEN"},
        "away": {"name": "Felix Bergstrom", "country": "SWE"},
        "status": "not_started",
    },
    {
        "id": "sr:sport_event:demo-se-3",
        "competition": "Goteborg Open",
        "venue": "Lindholmen Squash Club, Gothenburg",
        "round": "Round of 16",
        "scheduled": "2026-06-21T14:30:00+02:00",
        "home": {"name": "Erik Wahlstrom", "country": "SWE"},
        "away": {"name": "Jonas Lindqvist", "country": "SWE"},
        "status": "not_started",
    },
]

MOCK_LIVE_MATCHES = [
    {
        "id": "sr:sport_event:demo-live-1",
        "competition": "PSA World Championship",
        "venue": "Cairo, Egypt",
        "round": "Semi-final",
        "status": "live",
        "match_status": "in_progress",
        "home": {"name": "Mostafa Asal", "country": "EGY"},
        "away": {"name": "Diego Elias", "country": "PER"},
        "current_game": 3,
        "game_scores": [
            {"game": 1, "home": 11, "away": 7},
            {"game": 2, "home": 9, "away": 11},
            {"game": 3, "home": 6, "away": 4},
        ],
    },
    {
        "id": "sr:sport_event:demo-live-2",
        "competition": "PSA World Championship",
        "venue": "Cairo, Egypt",
        "round": "Semi-final",
        "status": "live",
        "match_status": "in_progress",
        "home": {"name": "Nour El Sherbini", "country": "EGY"},
        "away": {"name": "Hania El Hammamy", "country": "EGY"},
        "current_game": 2,
        "game_scores": [
            {"game": 1, "home": 11, "away": 13},
            {"game": 2, "home": 8, "away": 5},
        ],
    },
]
