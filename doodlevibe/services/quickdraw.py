"""Google Quick, Draw! doodles: stream a few drawings of a category and render them."""
import json
from urllib.parse import quote

from PIL import Image, ImageDraw

from doodlevibe import config

CACHE = config.CACHE_DIR / "quickdraw"


def render_strokes(strokes, size=128, margin=0.12, width=3):
    """Draw Quick, Draw! strokes ([[xs],[ys]] per stroke) centred on a white square."""
    pts = [(x, y) for s in strokes for x, y in zip(s[0], s[1])]
    img = Image.new("L", (size, size), 255)
    if not pts:
        return img.convert("RGB")
    xs, ys = zip(*pts)
    span = max(max(xs) - min(xs), max(ys) - min(ys), 1)
    k = size * (1 - 2 * margin) / span
    ox = (size - (max(xs) - min(xs)) * k) / 2 - min(xs) * k
    oy = (size - (max(ys) - min(ys)) * k) / 2 - min(ys) * k
    d = ImageDraw.Draw(img)
    for s in strokes:
        line = [(x * k + ox, y * k + oy) for x, y in zip(s[0], s[1])]
        if len(line) == 1:
            line.append(line[0])
        d.line(line, fill=0, width=width, joint="curve")
    return img.convert("RGB")


def fetch_quickdraw(category, n=config.QUICKDRAW_FETCH):
    """First n recognised drawings of a category as images (cached on disk)."""
    import requests
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / (category.replace(" ", "_") + ".json")
    if f.exists():
        raw = json.loads(f.read_text())
    else:
        raw = []
        try:
            with requests.get(config.QUICKDRAW_URL.format(quote(category)), stream=True, timeout=15,
                              headers={"User-Agent": config.USER_AGENT}) as r:
                if r.status_code != 200:
                    return []
                for line in r.iter_lines():
                    if not line:
                        continue
                    row = json.loads(line)
                    if row.get("recognized"):
                        raw.append(row["drawing"])
                    if len(raw) >= n:
                        break
        except Exception:
            return []
        if raw:
            f.write_text(json.dumps(raw))
    return [render_strokes(d) for d in raw[:n]]
