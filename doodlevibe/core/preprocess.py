"""Turn raw canvas pixels into a clean, centred, black-on-white sketch."""
from dataclasses import dataclass

import numpy as np
from PIL import Image, ImageFilter

from doodlevibe.config import INK_THRESHOLD, MIN_INK_PIXELS, PREP_SIZE


@dataclass
class Prepared:
    image: Image.Image          # 224x224 RGB, black strokes on white
    stats: dict | None          # shape statistics (None for uploaded photos)


def ink_strength(arr):
    """0..255 'how inked is this pixel' map; white background -> 0, any colour -> >0."""
    arr = np.asarray(arr)
    if arr.ndim == 2:
        ink = 255 - arr.astype(np.int16)
    else:
        rgb = arr[..., :3].astype(np.float32)
        if arr.shape[-1] == 4:
            a = arr[..., 3:4].astype(np.float32) / 255.0
            rgb = rgb * a + 255.0 * (1.0 - a)
        ink = (255.0 - rgb).max(axis=2)
    return np.clip(ink, 0, 255).astype(np.uint8)


def _symmetry(mask):
    """Share of ink pixels whose mirror image also lands on (dilated) ink."""
    total = int(mask.sum())
    if total == 0:
        return 0.0, 0.0
    k = max(3, (min(mask.shape) // 20) | 1)
    dil = np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(k))) > 0
    lr = (mask & dil[:, ::-1]).sum() / total
    tb = (mask & dil[::-1, :]).sum() / total
    return float(lr), float(tb)


def shape_stats(mask):
    h, w = mask.shape
    lr, tb = _symmetry(mask)
    return {"aspect": w / h, "coverage": float(mask.mean()), "lr_sym": lr, "tb_sym": tb}


def prepare(rgba, size=PREP_SIZE, margin=0.10):
    """Crop to the drawing, centre it on a square, return None if (nearly) empty."""
    ink = ink_strength(rgba)
    mask = ink > INK_THRESHOLD
    if mask.sum() < MIN_INK_PIXELS:
        return None
    ys, xs = np.where(mask)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    crop = ink[y0:y1, x0:x1]
    h, w = crop.shape
    side = max(h, w)
    sq = np.zeros((side, side), np.uint8)
    oy, ox = (side - h) // 2, (side - w) // 2
    sq[oy:oy + h, ox:ox + w] = crop
    inner = int(size * (1 - 2 * margin))
    small = Image.fromarray(sq).resize((inner, inner), Image.LANCZOS)
    out = Image.new("L", (size, size), 0)
    off = (size - inner) // 2
    out.paste(small, (off, off))
    boosted = np.clip(np.asarray(out, dtype=np.float32) * 1.6, 0, 255)
    img = Image.fromarray((255 - boosted).astype(np.uint8)).convert("RGB")
    return Prepared(img, shape_stats(mask[y0:y1, x0:x1]))


def prepare_upload(img, size=PREP_SIZE):
    """Photos / scans are kept as they are, just padded to a white square."""
    img = img.convert("RGB")
    side = max(img.size)
    sq = Image.new("RGB", (side, side), "white")
    sq.paste(img, ((side - img.width) // 2, (side - img.height) // 2))
    return Prepared(sq.resize((size, size), Image.LANCZOS), None)


def count_strokes(json_data):
    """Number of drawn objects on the canvas, ignoring white (eraser) strokes."""
    objs = (json_data or {}).get("objects", [])
    return sum(1 for o in objs if str(o.get("stroke", "")).lower() not in ("#ffffff", "white"))
