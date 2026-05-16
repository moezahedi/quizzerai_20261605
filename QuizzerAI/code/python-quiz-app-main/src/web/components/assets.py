"""Static asset URL helpers."""

from src.paths import IMAGES_DIR, PROJECT_ROOT, STATIC_DIR
from src.settings import SETTINGS


def asset_url(relative_path: str) -> str | None:
    """Return a URL path for a project asset if the file exists."""
    full_path = PROJECT_ROOT / relative_path
    if full_path.is_file():
        return f"/assets/{relative_path.replace(chr(92), '/')}"
    return None


def topic_icon_url(topic: str) -> str | None:
    """Topic button image (legacy naming: images/{topic lower}.png)."""
    filename = f"{topic.lower().replace(' ', '_')}.png"
    legacy = IMAGES_DIR / f"{topic.lower()}.png"
    spaced = IMAGES_DIR / filename
    if legacy.is_file():
        return f"/assets/images/{legacy.name}"
    if spaced.is_file():
        return f"/assets/images/{spaced.name}"
    return None


def background_image_url() -> str | None:
    rel = SETTINGS["images_and_icons"]["background_image"]
    return asset_url(rel)


def mount_static_files(app) -> None:
    """Register static routes for images and CSS."""
    if IMAGES_DIR.is_dir():
        app.add_static_files("/assets/images", str(IMAGES_DIR))
    css_dir = STATIC_DIR
    if css_dir.is_dir():
        app.add_static_files("/static", str(css_dir))
