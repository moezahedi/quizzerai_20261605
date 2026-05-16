# Project Structure

```
python-quiz-app-main/
├── src/
│   ├── main.py              # Entry: starts NiceGUI server
│   ├── paths.py             # PROJECT_ROOT, IMAGES_DIR, STATIC_DIR
│   ├── settings.py          # Title, colors, translations, web config
│   ├── score.py             # Score counter (in-memory)
│   ├── data/                # Static content (topics, materials, questions)
│   ├── services/            # Business logic (no UI)
│   │   ├── learning.py      # Filter materials by topic
│   │   └── quiz.py          # Load questions, check answers
│   ├── web/                 # NiceGUI application
│   │   ├── app.py           # Routes, static mounts, ui.run()
│   │   ├── state.py         # AppState + Page enum
│   │   ├── navigation.py    # Navigator: renders active page
│   │   ├── pages/           # start, learning, quiz, results
│   │   ├── components/      # layout, feedback dialog, assets
│   │   └── static/          # quizzer.css, embed.example.html
│   ├── utils/               # Data accessors
│   ├── loggers_home/        # Logging decorators
│   └── tests/               # Unit tests
├── images/                  # Background + topic icons (optional assets)
├── scripts/                 # run_web.ps1, run_web.sh, setup scripts
├── docs/                    # This documentation package
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Layer responsibilities

| Layer | Role |
|-------|------|
| `data/` | Content only — topics, learning text, questions, explanations |
| `services/` | Reusable rules (load questions, filter material, validate answers) |
| `web/state.py` | Session: current page, topic, indices, score |
| `web/pages/` | One renderer per screen; calls services + updates state |
| `web/components/` | Shared shell, score badge area, feedback dialog, asset URLs |
| `web/navigation.py` | Clears content container and invokes the correct page renderer |

## Extension points

- **New topic:** add to `topic_data.py`, `learning_material_data.py`, `question_data.py`
- **New page:** add `Page` value, renderer in `web/pages/`, register in `navigation.py`
- **Embed in parent site:** set `QUIZZER_ROOT_PATH`, use iframe (see `embed.example.html`)
