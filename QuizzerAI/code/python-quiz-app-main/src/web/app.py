"""NiceGUI application factory and routes."""

import os

from nicegui import app, ui

from src.settings import SETTINGS
from src.web.components.assets import mount_static_files
from src.web.navigation import Navigator
from src.web.state import AppState


def _static_prefix() -> str:
    root = os.environ.get("QUIZZER_ROOT_PATH", SETTINGS["web"]["root_path"]) or ""
    return root.rstrip("/")


def create_app() -> None:
    """Register routes, static files, and the main quiz UI."""
    mount_static_files(app)
    css_href = f"{_static_prefix()}/static/quizzer.css"

    @ui.page("/")
    def quiz_home() -> None:
        ui.add_head_html(
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<link rel="stylesheet" href="{css_href}">',
            shared=True,
        )
        state = AppState()
        with ui.column().classes("w-full min-h-screen items-center"):
            content = ui.column().classes("w-full")
            navigator = Navigator(state, content)
            navigator.refresh()

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok", "app": SETTINGS["general"]["title"]}


def run() -> None:
    """Start the web server."""
    create_app()
    web_cfg = SETTINGS["web"]
    host = os.environ.get("QUIZZER_HOST", web_cfg["host"])
    port = int(os.environ.get("QUIZZER_PORT", str(web_cfg["port"])))
    root_path = os.environ.get("QUIZZER_ROOT_PATH", web_cfg["root_path"]) or ""

    ui.run(
        host=host,
        port=port,
        title=SETTINGS["general"]["title"],
        root_path=root_path,
        favicon="🎓",
        reload=os.environ.get("QUIZZER_RELOAD", "").lower() in ("1", "true", "yes"),
    )
