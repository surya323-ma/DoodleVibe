"""ℹ️ About tab."""
import streamlit as st

from doodlevibe import __version__


def render():
    st.markdown(f"""
**How it works** (v{__version__})
1. Your strokes are cropped, centred and cleaned (`core/preprocess.py`).
2. **OpenAI CLIP** compares the sketch to text prompts for 345 doodle categories plus any extra words you add (`core/recognizer.py`).
3. Look-alike doodles come from Google's **Quick, Draw!**, photos from **Openverse**, facts from **Wikipedia** (`services/`).
4. A written description combines the top guesses with measured shape traits such as proportions, symmetry and stroke count (`core/describe.py`).

Open source · MIT licence. Quick, Draw! data © Google (CC BY 4.0).
""")
