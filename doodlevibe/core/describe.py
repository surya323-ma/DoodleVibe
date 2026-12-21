"""Turn predictions + shape statistics into a human-readable description."""
import re


def shape_sentence(stats, n_strokes=None):
    if not stats:
        return ""
    bits = []
    a = stats["aspect"]
    bits.append("wide and horizontal" if a > 1.35 else "tall and upright" if a < 0.74 else "compact, with balanced proportions")
    if stats["lr_sym"] > 0.8:
        bits.append("mirror-symmetric left to right")
    elif stats["tb_sym"] > 0.8:
        bits.append("symmetric top to bottom")
    c = stats["coverage"]
    bits.append("drawn with light, minimal lines" if c < 0.06 else "filled with dense, heavy strokes" if c > 0.18 else "drawn with a medium level of detail")
    text = "Your sketch is " + ", ".join(bits[:-1]) + (", and " if len(bits) > 1 else "") + bits[-1] + "."
    if n_strokes:
        word = ("a single continuous stroke" if n_strokes == 1 else
                f"{n_strokes} strokes, so it is a simple shape" if n_strokes <= 3 else
                f"{n_strokes} strokes" if n_strokes <= 8 else
                f"{n_strokes} strokes, so there is a lot of detail")
        text += f" It took {word}."
    return text


def confidence_phrase(p):
    return "I'm quite sure" if p >= 0.6 else "My best guess" if p >= 0.3 else "I'm not certain, but it could be"


def first_sentences(text, n=2, limit=420):
    parts = re.split(r"(?<=[.!?])\s+", (text or "").strip())
    out = " ".join(parts[:n])
    return out if len(out) <= limit else out[:limit].rsplit(" ", 1)[0] + "…"


def build_description(top, stats=None, n_strokes=None, wiki_extract=""):
    (best, p), rest = top[0], top[1:3]
    lines = [f"{confidence_phrase(p)}: this is a **{best}** ({p:.0%})."]
    if rest:
        also = " and ".join(f"*{l}* ({q:.0%})" for l, q in rest)
        lines.append(f"It also resembles {also}.")
    s = shape_sentence(stats, n_strokes)
    if s:
        lines.append(s)
    if wiki_extract:
        lines.append(f"**About {best}:** {first_sentences(wiki_extract)}")
    if p < 0.3:
        lines.append("💡 *Tip: add a few more defining details (ears, wheels, leaves…) to make it clearer.*")
    return "\n\n".join(lines)
