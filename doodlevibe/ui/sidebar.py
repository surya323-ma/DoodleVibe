"""Sidebar controls -> a plain Settings object the rest of the UI reads."""
import os
from dataclasses import dataclass

import streamlit as st


@dataclass
class Settings:
    mode: str
    brush: int
    ink: str
    live: bool
    top_k: int
    n_similar: int
    show_photos: bool
    custom: str
    api_key: str


def _secret_key():
    try:
        return st.secrets.get("ANTHROPIC_API_KEY", "")
    except Exception:
        return ""


def render():
    with st.sidebar:
        st.markdown("## ⚙️ Studio")
        mode = st.radio("Mode", ["Free draw", "Challenge"], horizontal=True)
        brush = st.slider("Brush size", 2, 30, 8)
        ink = st.color_picker("Ink colour", "#111111")
        live = st.toggle("Live recognition", True, help="Recognise after every stroke. Turn off to use the button.")
        top_k = st.slider("Predictions shown", 3, 8, 5)
        n_similar = st.slider("Similar doodles", 3, 12, 6)
        show_photos = st.toggle("Real-world photos", True)
        custom = st.text_area("Extra words I should know", placeholder="dragon, laptop, pikachu",
                              help="Comma separated. CLIP is open-vocabulary, so any word works.")
        api_key = st.text_input("Claude API key (optional)", type="password",
                                value=os.getenv("ANTHROPIC_API_KEY", "") or _secret_key(),
                                help="Enables a richer written description of your drawing.")
        st.caption("Recognition runs locally with OpenAI CLIP. Nothing you draw is stored.")
    return Settings(mode, brush, ink, live, top_k, n_similar, show_photos, custom, api_key)
