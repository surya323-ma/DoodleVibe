# Contributing

```bash
python -m venv .venv && .venv\Scripts\activate      # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
ruff check . --fix
python -m pytest -q
streamlit run app.py
```

Where things go:
- image maths / model / text building -> `doodlevibe/core/` (no Streamlit imports)
- anything that calls the internet -> `doodlevibe/services/`
- widgets and pages -> `doodlevibe/ui/`
- constants and tunables -> `doodlevibe/config.py`

Keep `core/`, `services/` and `data/` free of `streamlit` so they stay unit-testable.
