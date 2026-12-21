"""🖼️ Upload / Camera tab."""
import streamlit as st
from PIL import Image

from doodlevibe.core import preprocess
from doodlevibe.ui.analysis import analyze
from doodlevibe.ui.components import placeholder, render_explore, render_summary


def render(s):
    st.markdown("Upload a drawing or photo, or take a picture of a sketch on paper.")
    u1, u2 = st.columns(2)
    up = u1.file_uploader("Upload an image", type=["png", "jpg", "jpeg", "webp"])
    cam = u2.camera_input("…or use the camera")
    src = up or cam
    if src is None:
        placeholder("Upload a picture to analyse it.", "🖼️")
        return
    original = Image.open(src)
    prep = preprocess.prepare_upload(original)
    a, b = st.columns([5, 6], gap="large")
    a.image(original, caption="Your image", use_column_width=True)
    with b:
        r = analyze(prep, None, s)
        render_summary(r, "up", s, original.convert("RGB"))
    render_explore(r, "up", s)
