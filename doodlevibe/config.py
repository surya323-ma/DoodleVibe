"""Single place for every constant and tunable. No Streamlit imports here."""
import os
from pathlib import Path

APP_NAME = "DoodleVibe"
APP_ICON = "✏️"
TAGLINE = "Draw it. AI gets the vibe."
HERO_TEXT = ("Scribble anything and I will guess it, describe it and find "
             "look-alike doodles and photos.")

# Recognition model (CLIP, zero-shot)
MODEL_ID = os.getenv("DOODLEVIBE_MODEL", "openai/clip-vit-base-patch32")
PROMPT_TEMPLATES = [
    "a black and white line drawing of a {}",
    "a quick hand-drawn doodle of a {}",
    "a simple sketch of a {}",
]

# Optional Claude vision description
CLAUDE_MODEL = "claude-sonnet-5-5"
CLAUDE_URL = "https://api.anthropic.com/v1/messages"

# Canvas / image processing
CANVAS_SIZE = 440
PREP_SIZE = 224
MIN_INK_PIXELS = 40
INK_THRESHOLD = 40

# Similar images
QUICKDRAW_FETCH = 40
QUICKDRAW_URL = "https://storage.googleapis.com/quickdraw_dataset/full/simplified/{}.ndjson"
PHOTO_COUNT = 6
CACHE_DIR = Path(".cache")
CACHE_TTL = 86400

# App behaviour
HISTORY_LIMIT = 16
MAX_CUSTOM_WORDS = 60
USER_AGENT = "DoodleVibe/1.1 (open-source sketch recognizer)"
