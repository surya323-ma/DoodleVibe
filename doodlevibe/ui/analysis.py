"""Glue between the core logic and the UI: image -> predictions + description."""
from doodlevibe.core import describe
from doodlevibe.data.labels import all_labels
from doodlevibe.ui import cache


def analyze(prep, n_strokes, settings):
    rec = cache.load_rec()
    emb = rec.embed_images([prep.image])[0]
    top = rec.classify(emb, all_labels(settings.custom), settings.top_k)
    wiki = cache.cached_wiki(top[0][0])
    return {"prep": prep, "emb": emb, "top": top, "wiki": wiki, "n": n_strokes,
            "text": describe.build_description(top, prep.stats, n_strokes, wiki.get("extract", ""))}
