"""Wikipedia summary + thumbnail for a label."""
from urllib.parse import quote

from doodlevibe import config

_HEADERS = {"User-Agent": config.USER_AGENT}


def _summary(title):
    import requests
    r = requests.get("https://en.wikipedia.org/api/rest_v1/page/summary/" + quote(title.replace(" ", "_")),
                     timeout=10, headers=_HEADERS)
    return r.json() if r.status_code == 200 else None


def wiki_info(label):
    """{'extract', 'thumbnail', 'url'} or {} when nothing sensible is found."""
    import requests
    try:
        data = _summary(label)
        if not data or data.get("type") == "disambiguation":
            q = requests.get("https://en.wikipedia.org/w/api.php", timeout=10, headers=_HEADERS, params={
                "action": "query", "list": "search", "srsearch": label, "srlimit": 1, "format": "json"})
            hits = q.json().get("query", {}).get("search", [])
            data = _summary(hits[0]["title"]) if hits else None
        if not data:
            return {}
        return {"extract": data.get("extract", ""),
                "thumbnail": (data.get("thumbnail") or {}).get("source"),
                "url": (data.get("content_urls") or {}).get("desktop", {}).get("page")}
    except Exception:
        return {}
