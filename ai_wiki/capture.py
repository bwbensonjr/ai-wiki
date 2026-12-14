import re
from itertools import count
from pathlib import Path
from urllib.parse import unquote, urlsplit

from source_ingest import convert

from .storage import atomic, digest, fingerprint, inside, load, save


def titled_path(folder, title, current=None):
    # Reserve room for a collision suffix and both companion extensions.
    stem = re.sub(r"[<>:\"/\\|?*#^\[\]\x00-\x1f]+", " - ", title)
    stem = " ".join(stem.split()).encode()[:230].decode(errors="ignore").strip(" .")
    if not stem:
        raise ValueError("Paper title has no usable filename characters")
    for index in count(1):
        name = stem if index == 1 else f"{stem} ({index})"
        body = inside(folder, f"{name}.md")
        if current and body.exists() and body.samefile(current):
            return current
        if not (body.exists() or body.with_suffix(".json").exists()):
            return body


def capture(root, source, *, local_pdf=None, source_url=None, zotero=None):
    folder = inside(root, "wiki/Sources")
    body = None
    for record in folder.glob("*.json"):
        meta = load(record)
        if meta["source"] == source:
            if zotero is not None and (meta.get("zotero") != zotero or meta.get("source_url") != source_url):
                raise ValueError("Saved capture refers to a different Zotero bundle")
            body = inside(folder, record.with_suffix(".md").name)
            if body.exists() or meta.get("paper"):
                if fingerprint(body) != meta["sha256"]:
                    raise ValueError("Saved source differs from its provenance record")
                return body
            break

    if local_pdf is None:
        name = Path(unquote(urlsplit(source).path)).name
        local = inside(root, Path("inbox") / name)
        if local.suffix.lower() == ".pdf" and local.is_file():
            local_pdf = local
            source_url = source
        fallback_title = Path(name).stem
    else:
        fallback_title = zotero["title"]
    if local_pdf is None:
        result = convert(source)
    else:
        result = convert(local_pdf, source_url=source_url)

    markdown = result.markdown
    if not markdown.strip() or re.match(
        r"^\s*(?:#+\s*|Title:\s*)?(?:access denied|403 forbidden|404 not found|sign in to continue)\b",
        markdown, re.I
    ):
        raise ValueError("Conversion returned empty text or an access/error page")
    data = markdown.encode()
    if body is None:
        body = titled_path(folder, result.title or fallback_title or "Untitled paper")
    provenance = {
        "source": source, "local_copy": local_pdf.relative_to(root).as_posix() if local_pdf else None,
        "converter": result.converter, "acquired_via": result.acquired_via,
        "fetched_from": result.fetched_from, "sha256": digest(data),
    }
    if zotero is not None:
        provenance.update(zotero=zotero, source_url=source_url)
    save(body.with_suffix(".json"), provenance)
    atomic(body, data)
    return body
