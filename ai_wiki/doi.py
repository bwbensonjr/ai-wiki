import re
from urllib.parse import unquote, urlsplit


DOI = re.compile(r"10\.[0-9]+(?:\.[0-9]+)*/[^\s\x00-\x1f\x7f]+")
ASCII_LOWER = str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz")


def normalize_doi(value):
    if not isinstance(value, str):
        return None
    value = value.strip().translate(ASCII_LOWER)
    if value.startswith("doi:"):
        value = value.removeprefix("doi:").strip()
    elif value.startswith(("https://", "http://")):
        try:
            url = urlsplit(value)
            if url.hostname not in {"doi.org", "dx.doi.org"}:
                return None
        except ValueError:
            return None
        value = unquote(url.path.removeprefix("/")).translate(ASCII_LOWER)
    return value if DOI.fullmatch(value) else None
