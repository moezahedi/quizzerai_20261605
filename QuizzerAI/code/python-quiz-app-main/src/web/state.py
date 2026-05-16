"""Application session state."""

from enum import Enum

from src.score import Score
from src.services.learning import get_learning_material
from src.services.quiz import load_questions


class Page(str, Enum):
    START = "start"
    LEARNING = "learning"
    QUIZ = "quiz"
    RESULTS = "results"


class AppState:
    """In-memory session state for one quiz run."""

    def __init__(self) -> None:
        self.page = Page.START
        self.selected_topic: str | None = None
        self.material_index = 0
        self.topic_materials: list[dict] = []
        self.questions_loaded: list[dict] = []
        self.question_index = 0
        self.score = Score()

    def reset_for_restart(self) -> None:
        """Clear session and return to the start page."""
        self.page = Page.START
        self.selected_topic = None
        self.material_index = 0
        self.topic_materials = []
        self.questions_loaded = []
        self.question_index = 0
        self.score.reset_score()

    def select_topic(self, topic: str) -> None:
        self.selected_topic = topic
        self.material_index = 0
        self.topic_materials = get_learning_material(topic)
        self.page = Page.LEARNING

    def current_material(self) -> dict | None:
        if self.material_index < len(self.topic_materials):
            return self.topic_materials[self.material_index]
        return None

    def start_quiz_for_current_material(self) -> None:
        material = self.current_material()
        if material is None:
            self.page = Page.RESULTS
            return
        self.questions_loaded = load_questions(
            self.selected_topic, material.get("question_ids", [])
        )
        self.question_index = 0
        self.material_index += 1
        self.page = Page.QUIZ

    def current_question(self) -> dict | None:
        if self.question_index < len(self.questions_loaded):
            return self.questions_loaded[self.question_index]
        return None

    def advance_question(self) -> None:
        self.question_index += 1

    def finish_quiz_block(self) -> None:
        """After all questions in the current block, show next material or results."""
        self.questions_loaded = []
        self.question_index = 0
        if self.material_index < len(self.topic_materials):
            self.page = Page.LEARNING
        else:
            self.page = Page.RESULTS
