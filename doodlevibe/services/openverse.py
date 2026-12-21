"""Real-world photos with attribution from Openverse."""
from doodlevibe import config


def openverse_photos(label, n=config.PHOTO_COUNT):
    import requests
    try:
        r = requests.get("https://api.openverse.org/v1/images/", timeout=12,
                         headers={"User-Agent": config.USER_AGENT},
                         params={"q": label, "page_size": n, "mature": "false", "category": "photograph"})
        return [{"thumb": x.get("thumbnail") or x.get("url"), "title": x.get("title") or label,
                 "by": x.get("creator") or "unknown", "license": (x.get("license") or "").upper(),
                 "link": x.get("foreign_landing_url")} for x in r.json().get("results", [])[:n]]
    except Exception:
        return []
