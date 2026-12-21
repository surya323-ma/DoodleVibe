"""Optional richer description from Claude's vision (needs an API key)."""
import base64

from doodlevibe import config


def claude_describe(png_bytes, guess, api_key, model=config.CLAUDE_MODEL):
    import requests
    body = {
        "model": model,
        "max_tokens": 300,
        "messages": [{"role": "user", "content": [
            {"type": "image", "source": {"type": "base64", "media_type": "image/png",
                                         "data": base64.b64encode(png_bytes).decode()}},
            {"type": "text", "text": f"This is a hand-drawn sketch. A model guessed it is a '{guess}'. "
                                     "In 3 friendly sentences, describe what the drawing shows, "
                                     "what is good about it, and what one detail would make it clearer."},
        ]}],
    }
    r = requests.post(config.CLAUDE_URL, timeout=40, json=body,
                      headers={"x-api-key": api_key, "anthropic-version": "2023-06-01",
                               "content-type": "application/json"})
    r.raise_for_status()
    return "".join(b.get("text", "") for b in r.json()["content"] if b.get("type") == "text").strip()
