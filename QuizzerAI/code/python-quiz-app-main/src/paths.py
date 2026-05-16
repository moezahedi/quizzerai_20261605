"""Project paths for assets and static files."""

from pathlib import Path

# python-quiz-app-main/ (parent of the src package)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
SRC_ROOT = Path(__file__).resolve().parent
IMAGES_DIR = PROJECT_ROOT / "images"
STATIC_DIR = SRC_ROOT / "web" / "static"
