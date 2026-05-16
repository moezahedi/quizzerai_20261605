# System After Migration (NiceGUI Web)

## Architecture

- **HTTP server** (NiceGUI on FastAPI/Starlette), default port **8080**
- **Single route** `/` — SPA-style: one content container, pages re-rendered on navigation
- **`AppState`** holds session data (page, topic, indices, questions, score)
- **`Navigator`** clears the container and calls the matching page renderer
- **`services/`** holds logic that does not depend on NiceGUI

## User flow (same pedagogy)

```
Start → Learning → Quiz → [Feedback dialog] → Quiz …
     → Learning → … → Results → Restart → Start
```

Feedback is a **`ui.dialog`** (modal), not a separate routed page.

## Tech stack

| Component | Technology |
|-----------|------------|
| UI | NiceGUI (Python → web components) |
| Styling | CSS (`quizzer.css`) + Quasar/Tailwind classes |
| Assets | Static mount `/assets/images`, `/static` |
| Deploy | Docker, `docker compose`, `GET /health` |
| CI | Unit tests + Docker image build on `main` |

## Configuration (environment)

| Variable | Purpose |
|----------|---------|
| `QUIZZER_HOST` | Bind address (default `0.0.0.0`) |
| `QUIZZER_PORT` | Port (default `8080`) |
| `QUIZZER_ROOT_PATH` | Subpath prefix (e.g. `/quiz` for embedding) |
| `QUIZZER_RELOAD` | Dev hot reload |
| `PYTHONPATH` | Project root (parent of `src/`) |

## Improvements

- **Browser-based** — no local install for end users
- **Docker-ready** — repeatable deploy with health check
- **Embeddable** — iframe + optional subpath for parent sites
- **Separation of concerns** — data / services / state / UI
- **Responsive layout** — CSS breakpoints for smaller screens
- **Stable asset paths** — `paths.PROJECT_ROOT` instead of `os.getcwd()`
- **Gradient fallback** — works without background image files

## Current limitations

- **Session in memory** — refresh or new tab starts a new session (no persistence)
- **No authentication** — suitable for classroom/kiosk use, not multi-user accounts
- **Images optional** — place files in `images/` for full visual parity with the desktop app
