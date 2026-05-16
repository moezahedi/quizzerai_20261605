"""Page routing and rendering."""

from collections.abc import Callable

from nicegui import ui

from src.web.state import AppState, Page
from src.web.pages.start import render_start_page
from src.web.pages.learning import render_learning_page
from src.web.pages.quiz import render_quiz_page
from src.web.pages.results import render_results_page


class Navigator:
    """Renders the active page inside a shared content container."""

    def __init__(self, state: AppState, content: ui.element) -> None:
        self.state = state
        self.content = content
        self._renderers: dict[Page, Callable[[AppState, Callable[[], None]], None]] = {
            Page.START: render_start_page,
            Page.LEARNING: render_learning_page,
            Page.QUIZ: render_quiz_page,
            Page.RESULTS: render_results_page,
        }

    def go_to(self, page: Page) -> None:
        self.state.page = page
        self.refresh()

    def refresh(self) -> None:
        self.content.clear()
        with self.content:
            renderer = self._renderers[self.state.page]
            renderer(self.state, self.refresh)
