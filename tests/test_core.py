import numpy as np
from PIL import Image, ImageDraw

from doodlevibe.core import describe, preprocess
from doodlevibe.data.labels import CHALLENGE_WORDS, all_labels, load_categories, parse_custom


def canvas_with_circle(size=400):
    img = Image.new("RGBA", (size, size), (255, 255, 255, 255))
    ImageDraw.Draw(img).ellipse((100, 120, 300, 280), outline=(0, 0, 0, 255), width=8)
    return np.asarray(img)


def test_categories_and_challenge_words():
    cats = load_categories()
    assert len(cats) == 345
    assert set(CHALLENGE_WORDS) <= set(cats)


def test_custom_words():
    assert parse_custom("Dragon, laptop ,dragon\n pikachu") == ["dragon", "laptop", "pikachu"]
    assert "pikachu" in all_labels("pikachu") and len(all_labels("pikachu")) == 346


def test_empty_canvas_is_rejected():
    assert preprocess.prepare(np.full((300, 300, 4), 255, np.uint8)) is None


def test_prepare_centres_and_normalises():
    p = preprocess.prepare(canvas_with_circle())
    assert p.image.size == (224, 224) and p.image.mode == "RGB"
    arr = np.asarray(p.image.convert("L"))
    assert arr.min() < 50 and arr[0, 0] == 255
    assert p.stats["aspect"] > 1.0 and p.stats["lr_sym"] > 0.8


def test_coloured_ink_is_detected():
    img = Image.new("RGBA", (200, 200), (255, 255, 255, 255))
    ImageDraw.Draw(img).line((20, 20, 180, 180), fill=(220, 30, 30, 255), width=8)
    assert preprocess.prepare(np.asarray(img)) is not None


def test_upload_is_padded_square():
    p = preprocess.prepare_upload(Image.new("RGB", (300, 100), "red"))
    assert p.image.size == (224, 224) and p.stats is None


def test_count_strokes_ignores_eraser():
    data = {"objects": [{"stroke": "#111111"}, {"stroke": "#FFFFFF"}, {"stroke": "#ff0000"}]}
    assert preprocess.count_strokes(data) == 2 and preprocess.count_strokes(None) == 0


def test_description_text():
    p = preprocess.prepare(canvas_with_circle())
    text = describe.build_description([("sun", 0.7), ("moon", 0.1), ("clock", 0.05)], p.stats, 1,
                                      "A sun is a star. It is hot.")
    assert "**sun**" in text and "mirror-symmetric" in text and "single continuous stroke" in text
    assert "About sun" in text


def test_low_confidence_gives_tip():
    assert "Tip" in describe.build_description([("cat", 0.1), ("dog", 0.09)])
