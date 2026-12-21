import json

import numpy as np
import requests

from doodlevibe.services import quickdraw, wikipedia


def test_render_strokes():
    img = quickdraw.render_strokes([[[0, 255, 255], [0, 0, 255]]])
    assert img.size == (128, 128) and np.asarray(img).min() == 0
    assert np.asarray(quickdraw.render_strokes([])).min() == 255


class FakeStream:
    status_code = 200

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def iter_lines(self):
        rows = [{"recognized": False, "drawing": [[[0], [0]]]}] + \
               [{"recognized": True, "drawing": [[[0, 100], [0, 100]]]}] * 5
        return [json.dumps(r).encode() for r in rows]


def test_fetch_quickdraw_streams_and_caches(monkeypatch, tmp_path):
    monkeypatch.setattr(quickdraw, "CACHE", tmp_path)
    monkeypatch.setattr(requests, "get", lambda *a, **k: FakeStream())
    assert len(quickdraw.fetch_quickdraw("cat", 3)) == 3
    monkeypatch.setattr(requests, "get", lambda *a, **k: (_ for _ in ()).throw(AssertionError("cache miss")))
    assert len(quickdraw.fetch_quickdraw("cat", 3)) == 3          # served from disk


def test_fetch_quickdraw_offline_returns_empty(monkeypatch, tmp_path):
    monkeypatch.setattr(quickdraw, "CACHE", tmp_path)
    monkeypatch.setattr(requests, "get", lambda *a, **k: (_ for _ in ()).throw(requests.ConnectionError()))
    assert quickdraw.fetch_quickdraw("cat") == []


def test_wikipedia_falls_back_to_search_on_disambiguation(monkeypatch):
    pages = {"Bat": {"type": "disambiguation"},
             "Bat (animal)": {"type": "standard", "extract": "Bats fly.", "thumbnail": {"source": "u"},
                              "content_urls": {"desktop": {"page": "p"}}}}
    monkeypatch.setattr(wikipedia, "_summary", lambda t: pages.get(t))

    class R:
        def json(self):
            return {"query": {"search": [{"title": "Bat (animal)"}]}}
    monkeypatch.setattr(requests, "get", lambda *a, **k: R())
    info = wikipedia.wiki_info("bat")
    assert info["extract"] == "Bats fly." and info["url"] == "p"
