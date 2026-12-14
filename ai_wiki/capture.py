import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

from source_ingest import convert

from .storage import atomic, digest, fingerprint, inside, load, save


def capture(root, url):
    key = digest(url.encode())
    folder = inside(root, "wiki/Sources")
    body = inside(folder, f"{key}.md")
    record = inside(folder, f"{key}.json")
    if record.exists():
        meta = load(record)
        if meta["source"] != url or fingerprint(body) != meta["sha256"]:
            raise ValueError("Saved source differs from its provenance record")
        return body

    name = Path(unquote(urlsplit(url).path)).name
    local = inside(root, Path("inbox") / name)
    paired = local.suffix.lower() == ".pdf" and local.is_file()
    result = convert(local, source_url=url) if paired else convert(url)
    markdown = result.markdown
    if not markdown.strip() or re.match(
        r"^\s*(?:#+\s*|Title:\s*)?(?:access denied|403 forbidden|404 not found|sign in to continue)\b",
        markdown, re.I
    ):
        raise ValueError("Conversion returned empty text or an access/error page")
    data = markdown.encode()
    if body.exists() and body.read_bytes() != data:
        raise ValueError("Unverified capture differs from conversion")
    atomic(body, data)
    save(record, {
        "source": url, "local_copy": f"inbox/{name}" if paired else None,
        "converter": result.converter, "acquired_via": result.acquired_via,
        "fetched_from": result.fetched_from, "sha256": digest(data),
    })
    return body
