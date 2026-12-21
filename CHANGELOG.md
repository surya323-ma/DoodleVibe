# Changelog

## 1.1.0
- Restructured into layers: `core/` (logic), `services/` (network), `data/` (labels), `ui/` (Streamlit).
- `app.py` is now a thin entry point; all constants live in `doodlevibe/config.py`.
- Claude description client moved to `services/claude.py`.
- Added UI smoke + end-to-end tests, service tests, ruff linting in CI.
- Unpinned numpy/pyarrow so installs work on Python 3.12/3.13.

## 1.0.0
- First release: CLIP sketch recognition, similar doodles, photos, Wikipedia, challenge mode.
