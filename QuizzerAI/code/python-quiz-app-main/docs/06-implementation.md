# Implementation Guide

## Prerequisites

- Python **3.11+**
- Project root: `python-quiz-app-main/`

## Install and run

```bash
pip install -r requirements.txt
export PYTHONPATH=$PWD
python src/main.py
```

**Windows (PowerShell):**

```powershell
$env:PYTHONPATH = (Get-Location).Path
python src\main.py
```

Or: `.\scripts\run_web.ps1`

Open: **http://localhost:8080**  
Health: **http://localhost:8080/health**

## Docker

```bash
docker compose up --build
```

Container exposes port **8080**; `PYTHONPATH=/app`.

## Embed in another website

1. Deploy QuizzerAI (e.g. `https://learn.example.com/quiz/`).
2. Set `QUIZZER_ROOT_PATH=/quiz` if served under a subpath.
3. In the parent page:

```html
<iframe
  src="https://learn.example.com/quiz/"
  title="QuizzerAI"
  style="width:100%; min-height:600px; border:0;"
></iframe>
```

See `src/web/static/embed.example.html`.

## Key modules

| File | Responsibility |
|------|----------------|
| `src/main.py` | Calls `src.web.app.run()` |
| `src/web/app.py` | `create_app()`, `@ui.page('/')`, `ui.run()` |
| `src/web/state.py` | `AppState`, `Page`; topic/quiz progression |
| `src/web/navigation.py` | `Navigator.refresh()` → page renderer |
| `src/web/pages/*.py` | UI for each step |
| `src/web/components/feedback.py` | Answer check + dialog |
| `src/services/quiz.py` | `load_questions()`, `is_correct_answer()` |
| `src/services/learning.py` | `get_learning_material(topic)` |

## State transitions (developer reference)

| Event | State change |
|-------|----------------|
| App load | `Page.START`, score 0 |
| Topic chosen | `select_topic()` → materials loaded, `Page.LEARNING` |
| Learning “Next” | `start_quiz_for_current_material()` → `Page.QUIZ`, index++ |
| Answer + dialog “Next” | `advance_question()` → re-render quiz or finish block |
| Quiz block done | `finish_quiz_block()` → `LEARNING` or `RESULTS` |
| Restart | `reset_for_restart()` → `Page.START` |

## Content changes

Edit only under `src/data/`:

- `topic_data.py` — topic names
- `learning_material_data.py` — text blocks + `question_ids`
- `question_data.py` — questions, options, `answer` index, explanations

Run tests:

```bash
export PYTHONPATH=$PWD
python -m unittest src.tests.TestDataStructures.TestDataStructures
python -m unittest src.tests.TestSettings.TestSettings
```

## Assets

Place under `images/`:

- `Stars5.jpg` (background) — name from `settings.py`
- Optional topic icons (e.g. `deepfakes.png`)

Served at `/assets/images/<filename>` when files exist.

## Settings

`src/settings.py` — title, fonts, colors, translations, `web` block (host, port, `root_path`).

Do not commit secrets; the app has no API keys.
