"""Quiz question page."""

from collections.abc import Callable

from nicegui import ui

from src.settings import SETTINGS
from src.web.components.feedback import show_feedback_dialog
from src.web.components.layout import page_shell
from src.web.state import AppState


def render_quiz_page(state: AppState, refresh: Callable[[], None]) -> None:
    question = state.current_question()
    if question is None:
        state.finish_quiz_block()
        refresh()
        return

    with page_shell(state, show_score=True, title="Quiz"):
        ui.label(question["question_text"]).classes(
            "text-xl font-bold text-center w-full"
        ).style("color: var(--quiz-text);")

        with ui.column().classes("w-full gap-2 mt-2"):
            for index, option in enumerate(question["options"]):

                def make_handler(idx: int):
                    def _answer():
                        show_feedback_dialog(
                            state,
                            question,
                            idx,
                            on_continue=lambda: _after_feedback(state, refresh),
                        )

                    return _answer

                ui.button(
                    option.get("answer_text", ""),
                    on_click=make_handler(index),
                ).classes("quizzer-answer-btn")


def _after_feedback(state: AppState, refresh: Callable[[], None]) -> None:
    state.advance_question()
    refresh()
