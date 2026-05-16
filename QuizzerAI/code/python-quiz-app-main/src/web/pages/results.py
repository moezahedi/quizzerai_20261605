"""Results page."""

from collections.abc import Callable

from nicegui import ui

from src.settings import SETTINGS
from src.web.components.layout import page_shell
from src.web.state import AppState


def render_results_page(state: AppState, refresh: Callable[[], None]) -> None:
    translations = SETTINGS["translations"]

    with page_shell(state, title=translations["results_en"]):
        ui.label(str(state.score.get_score())).classes("quizzer-result-score")
        ui.label("points").classes("text-center text-lg").style(
            "color: var(--quiz-text);"
        )

        ui.button(
            translations["restart_en"],
            on_click=lambda: _restart(state, refresh),
        ).classes("quizzer-action-btn mt-4")


def _restart(state: AppState, refresh: Callable[[], None]) -> None:
    state.reset_for_restart()
    refresh()
