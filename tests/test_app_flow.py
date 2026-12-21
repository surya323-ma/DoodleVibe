"""UI smoke + end-to-end flow with a stubbed canvas and a fake model (no downloads)."""
import types
from pathlib import Path

import numpy as np
import pytest
from PIL import Image, ImageDraw

pytest.importorskip("streamlit")
pytest.importorskip("streamlit_drawable_canvas")
import streamlit as st  # noqa: E402
import streamlit_drawable_canvas as sdc  # noqa: E402
from streamlit.testing.v1 import AppTest  # noqa: E402

from doodlevibe.core import recognizer  # noqa: E402
from doodlevibe.services import openverse, quickdraw, wikipedia  # noqa: E402

APP = str(Path(__file__).resolve().parent.parent / "app.py")


class FakeRecognizer:
    def embed_images(self, imgs):
        v = np.random.default_rng(len(imgs)).normal(size=(len(imgs), 16))
        return v / np.linalg.norm(v, axis=1, keepdims=True)

    def classify(self, emb, labels, k=5):
        return [("sun", 0.62), ("moon", 0.2), ("clock", 0.08), ("apple", 0.04), ("ball", 0.02)][:k]


@pytest.fixture(autouse=True)
def clear_caches():
    st.cache_data.clear()
    st.cache_resource.clear()


def test_first_render_has_no_errors():
    at = AppTest.from_file(APP, default_timeout=60).run()
    assert not at.exception
    assert [t.label for t in at.tabs][:4] == ["✏️ Draw", "🖼️ Upload / Camera", "🕘 History", "ℹ️ About"]


def test_draw_flow_and_challenge(monkeypatch):
    img = Image.new("RGBA", (440, 440), (255, 255, 255, 255))
    ImageDraw.Draw(img).ellipse((120, 120, 320, 320), outline=(0, 0, 0, 255), width=8)
    fake = types.SimpleNamespace(image_data=np.asarray(img), json_data={"objects": [{"stroke": "#111111"}]})
    monkeypatch.setattr(sdc, "st_canvas", lambda **k: fake)
    monkeypatch.setattr(recognizer, "Recognizer", FakeRecognizer)
    monkeypatch.setattr(quickdraw, "fetch_quickdraw",
                        lambda c, n=40: [quickdraw.render_strokes([[[0, 255, 128, 0], [0, 0, 255, 0]]])] * 12)
    monkeypatch.setattr(wikipedia, "wiki_info",
                        lambda l: {"extract": "The Sun is a star. It is hot.", "thumbnail": None, "url": "u"})
    monkeypatch.setattr(openverse, "openverse_photos", lambda l, n=6: [])

    at = AppTest.from_file(APP, default_timeout=60).run()
    assert not at.exception
    md = " ".join(m.value for m in at.markdown)
    assert "pred-label" in md and "sun" in md and "mirror-symmetric" in md

    at.sidebar.radio[0].set_value("Challenge").run()
    assert not at.exception
