# THE T — Squash Tournament Tracker

A read-only website for squash tournament info: world rankings, fixtures
in Sweden, and live PSA scores. Built as two independent services: a
**FastAPI** JSON API (data proxy) and a **Vue 3** single-page app (display
only), styled with a dark, Material 3 inspired design system pulling from
the **Sportradar Squash API**.

## Architecture

The frontend and backend are fully separate projects that only talk to
each other over HTTP. Either can be deployed, scaled, or replaced
independently.

```
squash-tracker/
├── backend/                     FastAPI JSON API — no knowledge of the frontend
│   ├── app/
│   │   ├── main.py              Routes: /api/rankings, /api/matches/*, /api/health
│   │   ├── config.py            Settings (.env): Sportradar key, cache TTLs, CORS
│   │   ├── sportradar_client.py Rate-limited, cached Sportradar calls
│   │   ├── adapters.py          Raw Sportradar JSON -> our response shape
│   │   ├── models.py            Pydantic response models (the API contract)
│   │   ├── cache.py             Tiny in-memory TTL cache
│   │   └── mock_data.py         Bundled demo data
│   ├── requirements.txt
│   └── .env.example
└── frontend/                    Vue 3 SPA (Vite) — talks to the API over HTTP only
    ├── index.html
    ├── vite.config.js           Dev-server proxy to the backend
    ├── .env.example             VITE_API_BASE_URL
    └── src/
        ├── main.js               App bootstrap (Vue, Router, Pinia)
        ├── App.vue                Root layout (nav + router-view + footer)
        ├── router/                Route table
        ├── stores/                Pinia store for shared live-match count
        ├── services/api.js        fetch wrapper, reads VITE_API_BASE_URL
        ├── composables/           useDateFormat, usePolling
        ├── components/            AppNav, AppFooter, SourceBadge, SegmentedControl, …
        ├── views/                 HomeView, RankingsView, SwedenView, LiveView
        └── assets/                tokens.css (Material 3 tokens), base.css
```

- **A proxy, not a passthrough.** Sportradar's API is B2B-only and isn't
  meant to be called from a browser (no CORS, and your key would be
  exposed). The backend holds the key, calls Sportradar, caches the
  result, and reshapes it into a small, stable JSON contract for the
  frontend.
- **Always browsable.** If no API key is configured (or a live call
  fails), each endpoint falls back to bundled demo data instead of
  breaking the page. The UI shows a small "Demo data" vs "Live data"
  badge so it's always clear which one you're looking at.
- **CORS, not co-hosting.** The backend no longer serves the frontend's
  static files; it's a pure JSON API guarded by `CORSMiddleware`
  (`CORS_ORIGINS` in `.env`). The frontend can be deployed to any static
  host (Vercel, Netlify, S3 + CDN, etc.) pointed at the API's URL.

## Running it

**Backend:**

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env        # fill in your Sportradar key, or leave blank for demo data
uvicorn app.main:app --reload --port 8000
```

**Frontend** (in a second terminal):

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`. The Vite dev server proxies `/api/*`
straight to `http://localhost:8000`, so no `.env` is needed for local
development. The four pages live at `/`, `/rankings`, `/sweden`, and
`/live`.

### Building for production

```bash
cd frontend
echo "VITE_API_BASE_URL=https://your-deployed-api.example.com" > .env.production
npm run build
```

This produces a static `dist/` folder you can deploy anywhere. Point
`VITE_API_BASE_URL` at wherever the FastAPI backend ends up running, and
make sure that origin is included in the backend's `CORS_ORIGINS`.

## Connecting a real Sportradar key

1. Get a trial key for the **Squash API** from the Sportradar developer
   portal and put it in `backend/.env` as `SPORTRADAR_API_KEY`.
2. Set `SPORTRADAR_ACCESS_LEVEL=t` for a trial key or `p` for production.

**Worth checking before you go live:** Sportradar gates full schema docs
behind a login on their developer portal, and exact field names can
shift slightly between sports/API versions. `sportradar_client.py` calls
the standard General Sport API v2 endpoints (`/rankings.json`,
`/schedules/{date}/schedule.json`, `/schedules/live/summaries.json`),
and `adapters.py` parses the response defensively — but once you have
trial access, open the interactive sandbox for the Squash API and
compare a real response against `adapters.py`'s field lookups
(`competitors[].qualifier`, `venue.country_code`, `sport_event_context.competition.name`,
etc.) and adjust any that differ. Everything Sportradar-specific is
isolated to those two files, so tweaks shouldn't touch routes or the
frontend.

Trial keys are usually capped around 1 request/second and a modest
monthly quota — `config.py` enforces a minimum gap between outgoing
calls, and every endpoint is cached (rankings for an hour, schedules
for 10 minutes, live scores for 20 seconds) to stay well inside that.

## Notes on "matches in Sweden"

There's no single Sportradar endpoint for "fixtures in country X", so
the backend pulls a window of daily schedules (yesterday through the
next 7 days) and filters by venue country, with a competition-name
fallback (`"Swedish"` / `"Sweden"`) for sparser entries. Adjust the
window in `sportradar_client.get_schedule_range()` if you want more or
less lookahead.

## Design system

The frontend follows Material 3: tonal surface containers stepping up
from a court-navy backdrop (`surface-dim` → `surface-container-highest`),
a primary role carried by an under-court ice-blue, pill-shaped
navigation with an active tonal indicator, the M3 shape scale (full pills
for chips and nav, extra-large rounded corners for cards), and a
service-line red reserved for the one true "attention" use: the live
indicator and downward rank movement. Tokens live in
`frontend/src/assets/tokens.css`; component styles consume them via CSS
variables rather than hardcoded hex values.
