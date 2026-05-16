# QuizzerAI — Complete Documentation

Short technical reference for the Tkinter → NiceGUI migration.  
**Version:** web (NiceGUI) · **App title:** QuizzerAI

---

## 1. Migration summary

QuizzerAI was moved from a **Windows Tkinter desktop app** to a **NiceGUI web app**.

**Done:** New `src/web/` UI layer, `src/services/` for shared logic, `AppState` + `Navigator`, CSS styling, Docker + `/health`, updated CI and `requirements.txt`.

**Kept:** All `src/data/` content, `Score`, `settings.py`, logging, unit tests.

**Flow unchanged:** Start → Learning → Quiz → Feedback → (repeat) → Results → Restart.

**Run:** `PYTHONPATH=$PWD python src/main.py` → http://localhost:8080

*Detail:* [01-migration-summary.md](01-migration-summary.md)

---

## 2. Project structure

```
src/
  main.py, paths.py, settings.py, score.py
  data/          # topics, learning material, questions
  services/      # learning + quiz logic (UI-free)
  web/
    app.py       # server + routes
    state.py     # session + Page enum
    navigation.py
    pages/       # start, learning, quiz, results
    components/  # layout, feedback, assets
    static/      # quizzer.css
  tests/
images/          # optional assets
Dockerfile, docker-compose.yml
```

| Layer | Role |
|-------|------|
| `data/` | Content |
| `services/` | Rules |
| `web/state.py` | Session |
| `web/pages/` | Screens |
| `web/components/` | Shared UI |

*Detail:* [02-project-structure.md](02-project-structure.md)

---

## 3. Original project goal

Educational quiz for ages **10–15** on **deepfakes** and **AI myths & facts**, promoting AI literacy through short reading + multiple-choice questions with immediate explanations.

Originally shipped as a **desktop** tool; now delivered as a **web** app for easier classroom use and embedding in larger sites.

*Detail:* [03-project-goal.md](03-project-goal.md)

---

## 4. System before migration

**Stack:** Tkinter/ttk, Pillow backgrounds, PyInstaller, fixed **960×540** window.

**Pattern:** `MainApplication` + four stacked `Frame`s, `show_frame()` / `tkraise()`, `Toplevel` for feedback.

**Issues:**

- Desktop-only, not embeddable
- Fixed size, not responsive
- UI and navigation mixed in page classes
- Duplicated background code; fragile `os.getcwd()` paths
- Heavy PyInstaller CI; no HTTP health endpoint

*Detail:* [04-system-before.md](04-system-before.md)

---

## 5. System after migration

**Stack:** NiceGUI, CSS, Docker, static assets under `/assets/images` and `/static`.

**Pattern:** `AppState` + `Navigator` re-renders one container; `ui.dialog` for feedback; `services/` for quiz rules.

**Benefits:** Browser access, Docker deploy, iframe embedding (`QUIZZER_ROOT_PATH`), modular code, responsive CSS.

**Limits:** In-memory session (lost on refresh); no user accounts; images optional in `images/`.

*Detail:* [05-system-after.md](05-system-after.md)

---

## 6. Implementation (quick start)

```bash
pip install -r requirements.txt
export PYTHONPATH=$PWD
python src/main.py
```

| Variable | Default | Use |
|----------|---------|-----|
| `QUIZZER_PORT` | 8080 | HTTP port |
| `QUIZZER_ROOT_PATH` | _(empty)_ | Subpath for embedding |
| `PYTHONPATH` | project root | Required for imports |

**Docker:** `docker compose up --build`  
**Tests:** `python -m unittest src.tests.TestDataStructures.TestDataStructures`  
**Content:** edit `src/data/*.py` only for new questions/topics.

*Detail:* [06-implementation.md](06-implementation.md)

---

## 7. Document index

| File | Contents |
|------|----------|
| [01-migration-summary.md](01-migration-summary.md) | What changed in the migration |
| [02-project-structure.md](02-project-structure.md) | Directories and layers |
| [03-project-goal.md](03-project-goal.md) | Educational purpose and audience |
| [04-system-before.md](04-system-before.md) | Tkinter architecture and issues |
| [05-system-after.md](05-system-after.md) | Web architecture and improvements |
| [06-implementation.md](06-implementation.md) | Run, deploy, embed, extend |
| **QUIZZERAI_DOCUMENTATION.md** (this file) | Combined reference |

---

*QuizzerAI — Lara, Cate, Linda & Yannick (original authors); web migration documented for maintainers and integrators.*
