"""Learning material page."""

from collections.abc import Callable

from nicegui import ui

from src.settings import SETTINGS
from src.web.components.layout import page_shell
from src.web.state import AppState, Page


def render_learning_page(state: AppState, refresh: Callable[[], None]) -> None:
    material = state.current_material()
    if material is None:
        state.page = Page.RESULTS
        refresh()
        return

    translations = SETTINGS["translations"]
    subtopic = material.get("subtopic", "")
    content = material.get("content", "")

    with page_shell(
        state,
        show_score=True,
        title=state.selected_topic or SETTINGS["general"]["title"],
    ):
        if subtopic:
            ui.label(subtopic).classes("text-xl font-bold").style(
                "color: var(--quiz-text);"
            )

        with ui.column().classes("quizzer-card quizzer-card--scroll w-full"):
            ui.markdown(content.replace("\n", "\n\n")).classes("text-base")

        ui.button(
            translations["next_en"],
            on_click=lambda: _go_to_quiz(state, refresh),
        ).classes("quizzer-action-btn")


def _go_to_quiz(state: AppState, refresh: Callable[[], None]) -> None:
    state.start_quiz_for_current_material()
    refresh()
