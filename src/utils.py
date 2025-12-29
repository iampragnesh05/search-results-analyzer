from urllib.parse import urlparse

def normalize_keyword(k: str) -> str:
    return (k or "").strip()

def get_domain(url: str) -> str:
    try:
        return urlparse(url).netloc.replace("www.", "")
    except Exception:
        return ""
