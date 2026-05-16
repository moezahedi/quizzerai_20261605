"""Shared page layout shell."""

from contextlib import contextmanager

from nicegui import ui

from src.settings import SETTINGS
from src.web.components.assets import background_image_url
from src.web.state import AppState


@contextmanager
def page_shell(
    state: AppState,
    *,
    show_score: bool = False,
    title: str | None = None,
):
    """Wrap page content in the shared quiz shell; yield the inner content column."""
    max_w = SETTINGS["web"]["max_width"]
    with ui.column().classes("quizzer-root").style(f"max-width: {max_w}; margin: 0 auto;"):
        shell_classes = "quizzer-shell w-full"
        bg_url = background_image_url()
        if not bg_url:
            shell_classes += " quizzer-shell--gradient"
        with ui.column().classes(shell_classes):
            if bg_url:
                ui.image(bg_url).classes("quizzer-bg")
            if show_score:
                ui.label(f"Score: {state.score.get_score()}").classes("quizzer-score")
            if title:
                ui.label(title).classes("quizzer-heading")
            with ui.column().classes("quizzer-panel w-full") as panel:
                yield panel
