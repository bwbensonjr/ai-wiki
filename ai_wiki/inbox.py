import re
from collections import Counter
from urllib.parse import urlsplit

from .storage import atomic

LINE = re.compile(r"^(\s*- \[)([ x!])(\][ \t]*)(.*?)(\r?\n)?$")
REASON = " <!-- ai-wiki: "


def entries(text):
    seen = Counter()
    for row, line in enumerate(text.splitlines(keepends=True)):
        match = LINE.fullmatch(line)
        if match:
            citation = match[4].partition(REASON)[0]
            key = [citation, seen[citation]]
            seen[citation] += 1
            yield row, match, key


def url_for(citation):
    words = citation.split()
    url = words[-1] if words else ""
    parsed = urlsplit(url)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise ValueError("Expected a trailing HTTP(S) source URL")
    return url


def replace_queue(path, original, content):
    if path.read_bytes() != original:
        raise ValueError("Queue changed during update; retry")
    atomic(path, content.encode())


def update(path, key, status, reason=""):
    original = path.read_bytes()
    lines = original.decode().splitlines(keepends=True)
    for row, match, candidate in entries(original.decode()):
        if candidate != key:
            continue
        if match[2] == status:
            return
        if match[2] != " ":
            break
        note = ""
        if reason:
            reason = " ".join(reason.split()).replace("--", "-")[:350]
            note = f"{REASON}{reason} -->"
        lines[row] = "".join([match[1], status, match[3], key[0], note, match[5] or ""])
        replace_queue(path, original, "".join(lines))
        return
    raise ValueError("Queue entry changed; review the original citation")
