"""✏️ Draw tab: canvas, live recognition, challenge mode."""
import random

import streamlit as st
import streamlit_drawable_canvas as sdc
from PIL import Image

from doodlevibe import config
from doodlevibe.core import preprocess
from doodlevibe.data.labels import CHALLENGE_WORDS
from doodlevibe.ui.analysis import analyze
from doodlevibe.ui.components import placeholder, render_explore, render_summary

TOOLS = {"Pen": "freedraw", "Eraser": "freedraw", "Line": "line", "Rectangle": "rect", "Circle": "circle"}
EMPTY_MSG = "Start drawing on the canvas and I'll tell you what I see."


def _challenge_banner():
    ss = st.session_state
    c1, c2 = st.columns([4, 1])
    c1.markdown(f'<div class="challenge">🎯 <b>Challenge:</b> draw a <b>{ss.target}</b> '
                f'&nbsp;·&nbsp; Score: <b>{ss.score}</b></div>', unsafe_allow_html=True)
    if c2.button("🎲 New word", use_container_width=True):
        ss.target, ss.solved = random.choice(CHALLENGE_WORDS), False
        ss.canvas_id += 1
        st.rerun()


def _check_challenge(result):
    ss = st.session_state
    if ss.target in [l for l, _ in result["top"][:3]] and not ss.solved:
        ss.solved = True
        ss.score += 1
        st.balloons()
    if ss.solved:
        st.success(f"✅ Nailed it — that's a {ss.target}! Press “New word” for the next one.")


def render(s):
    ss = st.session_state
    if s.mode == "Challenge":
        _challenge_banner()

    left, right = st.columns([5, 6], gap="large")
    with left:
        tool = st.radio("Tool", list(TOOLS), horizontal=True, label_visibility="collapsed")
        res = sdc.st_canvas(
            fill_color="rgba(255,255,255,0)", stroke_width=s.brush * (2 if tool == "Eraser" else 1),
            stroke_color="#FFFFFF" if tool == "Eraser" else s.ink, background_color="#FFFFFF",
            height=config.CANVAS_SIZE, width=config.CANVAS_SIZE, drawing_mode=TOOLS[tool],
            update_streamlit=True, display_toolbar=True, key=f"canvas_{ss.canvas_id}")
        b1, b2 = st.columns(2)
        go = b1.button("✨ Recognize", type="primary", use_container_width=True)
        if b2.button("🗑️ Clear canvas", use_container_width=True):
            ss.canvas_id += 1
            st.rerun()

    result = None
    with right:
        data = None if res is None else res.image_data
        if data is None:
            placeholder(EMPTY_MSG)
        elif not (s.live or go):
            placeholder("Press <b>Recognize</b> when you're done.", "👆")
        else:
            prep = preprocess.prepare(data)
            if prep is None:
                placeholder(EMPTY_MSG)
            else:
                result = analyze(prep, preprocess.count_strokes(res.json_data), s)
                render_summary(result, "draw", s, Image.fromarray(data.astype("uint8")))
                if s.mode == "Challenge":
                    _check_challenge(result)
    if result:
        render_explore(result, "draw", s)
