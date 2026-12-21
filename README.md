# ✏️ DoodleVibe

> **Draw it. AI gets the vibe.**

Draw anything on a canvas. An AI **recognises** it, **describes** it, and shows **similar doodles and real-world photos**.

## Features

- 🎨 Drawing studio: pen, eraser, line / rectangle / circle, colours, brush size, undo / redo
- 🧠 Open-vocabulary recognition with OpenAI **CLIP**: 345 doodle categories plus **any word you add**, no training needed
- 📝 Written description: confidence, runner-up guesses, proportions, symmetry, stroke count, Wikipedia facts
- 🔎 Similar **Quick, Draw! doodles** ranked by visual similarity to your drawing
- 📷 Real-world look-alike photos (Openverse) and a Wikipedia "About" card
- 🖼️ Upload an image or use the camera
- 🎯 Challenge mode with random words and a score
- 🕘 History, PNG download, optional richer description from Claude (API key)

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The first run downloads the CLIP model (~600 MB) once.

## Push to GitHub

```bash
git init
git add .
git commit -m "DoodleVibe: AI sketch recognition app"
git branch -M main
git remote add origin https://github.com/<your-username>/doodlevibe.git
git push -u origin main
```

## Deploy free on Streamlit Community Cloud

1. Push to GitHub (above).
2. Go to <https://share.streamlit.io> → **New app** → pick the repo, branch `main`, file `app.py`.
3. Optional: in **Advanced settings → Secrets** add `ANTHROPIC_API_KEY = "sk-ant-..."`.

## Docker

```bash
docker build -t doodlevibe .
docker run -p 8501:8501 doodlevibe
```

## Project layout

```
DoodleVibe/
├── app.py                     thin Streamlit entry point
├── doodlevibe/
│   ├── config.py              all constants and settings
│   ├── utils.py
│   ├── core/                  pure logic (no Streamlit / network)
│   │   ├── preprocess.py      crop, centre, clean strokes, shape stats
│   │   ├── recognizer.py      CLIP zero-shot classifier + embeddings
│   │   └── describe.py        text description builder
│   ├── data/                  labels.py + categories.txt (345 classes)
│   ├── services/              quickdraw.py, wikipedia.py, openverse.py, claude.py
│   └── ui/                    theme, state, sidebar, cache, analysis, components
│       └── tabs/              draw.py, upload.py, history.py, about.py
├── tests/                     unit, service and full-app flow tests
├── docs/ARCHITECTURE.md       diagram and request flow
├── .github/                   CI workflow, PR and issue templates
├── .streamlit/config.toml     dark theme
├── Dockerfile  .dockerignore
├── requirements.txt           runtime
├── requirements-test.txt      what CI installs
├── requirements-dev.txt       tests + ruff
├── pytest.ini  pyproject.toml test and lint config
└── CHANGELOG.md  CONTRIBUTING.md  LICENSE  README.md
```

Run checks with `pip install -r requirements-dev.txt && ruff check . && python -m pytest -q`. See `docs/ARCHITECTURE.md`.

## Notes

- Pinned to `streamlit==1.38.0` because `streamlit-drawable-canvas` breaks on newer Streamlit versions.
- Set `DOODLEVIBE_MODEL=openai/clip-vit-large-patch14` for higher accuracy (slower, larger download).
- Credits: Quick, Draw! dataset © Google (CC BY 4.0) · CLIP © OpenAI (MIT) · Wikipedia · Openverse.
