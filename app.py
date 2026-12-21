"""DoodleVibe entry point. All logic lives in the `doodlevibe` package."""
import streamlit as st

from doodlevibe import config

st.set_page_config(page_title=f"{config.APP_NAME} · {config.TAGLINE}", page_icon=config.APP_ICON, layout="wide")

from doodlevibe.ui import sidebar, state, theme  # noqa: E402
from doodlevibe.ui.tabs import about, draw, history, upload  # noqa: E402

theme.inject()
theme.hero()
state.init()
settings = sidebar.render()

tab_draw, tab_up, tab_hist, tab_about = st.tabs(["✏️ Draw", "🖼️ Upload / Camera", "🕘 History", "ℹ️ About"])
with tab_draw:
    draw.render(settings)
with tab_up:
    upload.render(settings)
with tab_hist:
    history.render()
with tab_about:
    about.render()
