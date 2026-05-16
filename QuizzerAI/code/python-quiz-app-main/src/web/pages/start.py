"""Start page — topic selection."""

from collections.abc import Callable

from nicegui import ui

from src.data.topic_data import topic_data
from src.settings import SETTINGS
from src.web.components.assets import topic_icon_url
from src.web.components.layout import page_shell
from src.web.state import AppState, Page


def render_start_page(state: AppState, refresh: Callable[[], None]) -> None:
    state.score.reset_score()
    translations = SETTINGS["translations"]

    with page_shell(state, title=SETTINGS["general"]["title"]):
        ui.label(translations["choose_en"]).classes("quizzer-subheading")

        with ui.column().classes("w-full items-center gap-3 mt-4"):
            for topic in topic_data:
                icon = topic_icon_url(topic)

                def make_handler(t: str):
                    def _select():
                        state.select_topic(t)
                        refresh()

                    return _select

                with ui.button(on_click=make_handler(topic)).classes(
                    "quizzer-topic-btn"
                ):
                    with ui.row().classes("items-center gap-3"):
                        if icon:
                            ui.image(icon).classes("w-10 h-10")
                        ui.label(topic)
