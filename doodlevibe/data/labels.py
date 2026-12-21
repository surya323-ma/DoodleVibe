"""Label vocabulary: the 345 Quick, Draw! categories plus user-supplied words."""
from functools import lru_cache
from pathlib import Path

from doodlevibe.config import MAX_CUSTOM_WORDS

_FILE = Path(__file__).parent / "categories.txt"

CHALLENGE_WORDS = [
    "cat", "house", "tree", "sun", "bicycle", "car", "fish", "flower", "pizza",
    "umbrella", "star", "moon", "airplane", "clock", "guitar", "apple", "banana",
    "mountain", "snowman", "butterfly", "camera", "key", "hat", "cup", "chair",
    "bed", "bird", "dog", "cow", "horse", "ladder", "cloud", "eye", "hand",
    "ice cream", "mushroom", "spider", "tooth", "truck", "tent", "rainbow",
]


@lru_cache(maxsize=1)
def load_categories():
    return tuple(l.strip() for l in _FILE.read_text(encoding="utf-8").splitlines() if l.strip())


def parse_custom(text):
    """Turn 'dragon, laptop ,pikachu' into a clean, de-duplicated list."""
    seen, out = set(), []
    for w in (text or "").replace("\n", ",").split(","):
        w = w.strip().lower()
        if w and w not in seen:
            seen.add(w)
            out.append(w)
    return out[:MAX_CUSTOM_WORDS]


def all_labels(custom_text=""):
    base = load_categories()
    extra = [w for w in parse_custom(custom_text) if w not in base]
    return list(base) + extra
