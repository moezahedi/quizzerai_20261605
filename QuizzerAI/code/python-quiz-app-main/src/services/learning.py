"""Learning material helpers."""

from src.data.learning_material_data import learning_material


def get_learning_material(topic: str) -> list[dict]:
    """Return learning material entries for the given topic."""
    return [m for m in learning_material if m.get("topic") == topic]
