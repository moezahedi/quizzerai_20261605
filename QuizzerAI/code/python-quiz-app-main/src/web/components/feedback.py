"""Answer feedback dialog."""

from collections.abc import Callable

from nicegui import ui

from src.settings import SETTINGS
from src.services.quiz import is_correct_answer
from src.web.state import AppState


def show_feedback_dialog(
    state: AppState,
    question: dict,
    selected_index: int,
    on_continue: Callable[[], None],
) -> None:
    """Show modal feedback after answering a question."""
    correct = is_correct_answer(question, selected_index)
    if correct:
        state.score.increase_score()

    translations = SETTINGS["translations"]
    heading = (
        f"{translations['correct_en']}!"
        if correct
        else f"{translations['incorrect_en']}!"
    )
    heading_class = (
        "quizzer-feedback-correct" if correct else "quizzer-feedback-incorrect"
    )
    explanation = question["options"][selected_index]["explanation"]

    with ui.dialog() as dialog, ui.card().classes("quizzer-card").style(
        "min-width: min(400px, 90vw);"
    ):
        ui.label(heading).classes(heading_class)
        ui.label(explanation).classes("text-lg").style(f"color: {SETTINGS['colors']['text_primary']};")
        ui.button(
            translations["next_en"],
            on_click=lambda: _close_and_continue(dialog, on_continue),
        ).classes("quizzer-action-btn")

    dialog.open()


def _close_and_continue(dialog, on_continue: Callable[[], None]) -> None:
    dialog.close()
    on_continue()
