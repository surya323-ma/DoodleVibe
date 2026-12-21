"""Session-state defaults."""
import random

import streamlit as st

from doodlevibe.data.labels import CHALLENGE_WORDS


def init():
    ss = st.session_state
    ss.setdefault("canvas_id", 0)
    ss.setdefault("history", [])
    ss.setdefault("score", 0)
    ss.setdefault("target", random.choice(CHALLENGE_WORDS))
    ss.setdefault("solved", False)
    ss.setdefault("claude", {})
