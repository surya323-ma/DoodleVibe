"""🕘 History tab."""
import streamlit as st

from doodlevibe.ui.components import placeholder


def render():
    ss = st.session_state
    if not ss.history:
        placeholder("Saved drawings will appear here.", "🕘")
        return
    if st.button("Clear history"):
        ss.history = []
        st.rerun()
    for start in range(0, len(ss.history), 4):
        cols = st.columns(4)
        for col, h in zip(cols, ss.history[start:start + 4]):
            col.image(h["png"], caption=f"{h['label']} · {h['p']:.0%} · {h['t']}", use_column_width=True)
