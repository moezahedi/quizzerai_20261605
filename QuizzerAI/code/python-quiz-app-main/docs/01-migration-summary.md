# Migration Summary

## What was done

QuizzerAI was migrated from a **Windows desktop app (Python + Tkinter)** to a **web application (Python + NiceGUI)**.

| Area | Action |
|------|--------|
| UI | Removed Tkinter pages; built modular NiceGUI pages and shared components |
| Entry point | `src/main.py` now starts an HTTP server instead of `tk.mainloop()` |
| Logic | Extracted topic/quiz helpers into `src/services/` (framework-agnostic) |
| State | Centralized session flow in `src/web/state.py` (`AppState`, `Page` enum) |
| Styling | Added `src/web/static/quizzer.css` (responsive, kid-friendly) |
| Deployment | Added `Dockerfile`, `docker-compose.yml`, `/health` endpoint |
| CI | GitLab pipeline updated for web tests and Docker build (replaced PyInstaller binary job) |
| Dependencies | `requirements.txt` now uses NiceGUI; Tkinter, Pillow, PyInstaller removed |

## What was preserved

- All quiz **content** (`src/data/`)
- **Score** logic (`src/score.py`)
- **Settings** and translations (`src/settings.py`)
- **Logging** decorators (`src/loggers_home/`)
- **Unit tests** for data structures and settings

## User flow

Unchanged: **Start → Learning → Quiz → Feedback → Learning/Results → Restart**

## How to run (quick reference)

```bash
pip install -r requirements.txt
export PYTHONPATH=$PWD    # PowerShell: $env:PYTHONPATH = (Get-Location).Path
python src/main.py
```

Default URL: **http://localhost:8080**
