# Architecture

```mermaid
flowchart TD
    A[app.py] --> B[ui/sidebar.py Settings]
    A --> C[ui/tabs: draw, upload, history, about]
    C --> D[ui/analysis.py]
    D --> E[core/preprocess.py]
    D --> F[core/recognizer.py CLIP]
    D --> G[core/describe.py]
    C --> H[ui/components.py]
    H --> I[services/quickdraw.py]
    H --> J[services/openverse.py]
    D --> K[services/wikipedia.py]
    H --> L[services/claude.py optional]
    F --> M[data/labels.py]
```

## Layers
| Layer | Folder | Rule |
|---|---|---|
| Config | `config.py` | constants only |
| Core | `core/` | pure logic, no Streamlit, no network |
| Data | `data/` | label vocabulary |
| Services | `services/` | all HTTP calls, fail soft (return empty) |
| UI | `ui/` | Streamlit only, reads `Settings` |

## Request flow
1. Canvas pixels -> `preprocess.prepare` (crop, centre, black-on-white, shape stats).
2. `Recognizer.embed_images` -> CLIP image vector; `classify` compares it with cached prompt embeddings.
3. `describe.build_description` turns top guesses + shape stats + Wikipedia text into prose.
4. Explore tabs rank Quick, Draw! doodles by cosine similarity to the user's vector.

## Testing
`tests/test_core.py` and `tests/test_services.py` need no model or internet.
`tests/test_app_flow.py` runs the whole Streamlit app with a fake canvas and fake model.
