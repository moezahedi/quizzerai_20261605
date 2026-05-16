"""Quiz question helpers."""

from src.utils.utils import get_question_data


def load_questions(topic: str, question_ids: list[int]) -> list[dict]:
    """Load questions for a topic filtered by id."""
    all_questions = get_question_data().get(topic, [])
    id_set = set(question_ids)
    return [q for q in all_questions if q.get("id") in id_set]


def is_correct_answer(question: dict, selected_index: int) -> bool:
    """Return whether the selected option index is correct."""
    return selected_index == question["answer"]
