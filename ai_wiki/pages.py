import re
from pathlib import Path

import yaml

from .doi import normalize_doi
from .storage import inside

SCHEMAS = {
    "Papers": "Paper", "People": "Person", "Organizations": "Organization",
    "Conferences": "Conference", "Journals": "Journal", "Concepts": "Concept",
}
LINK = re.compile(r"\[\[([^\]\n]+)\]\]")


def metadata(text):
    parts = text.split("---\n", 2)
    if len(parts) != 3 or parts[0]:
        raise ValueError("Missing YAML frontmatter")
    try:
        fields = yaml.safe_load(parts[1])
    except yaml.YAMLError as error:
        raise ValueError(f"Invalid YAML: {error}") from error
    if not isinstance(fields, dict):
        raise ValueError("Expected a YAML mapping")
    return fields


def normalized(value):
    return " ".join(str(value).casefold().split())


def candidates(wiki, kind, name, doi=None, url=None, author=None, year=None):
    """Return all candidates at the best evidence level, without merging pages."""
    doi = normalize_doi(doi)
    matches = []
    for page in sorted((wiki / kind).glob("*.md")):
        fields = metadata(page.read_text())
        names = [page.stem, fields.get("title", ""), *fields.get("aliases", [])]
        page_doi = normalize_doi(fields.get("doi")) or normalize_doi(fields.get("source_url"))
        if doi and page_doi and doi != page_doi:
            continue
        if doi and doi == page_doi:
            rank, basis = 0, "DOI"
        elif url and fields.get("source_url") == url:
            rank, basis = 1, "source URL"
        elif normalized(name) in map(normalized, names):
            rank, basis = 3, "name or alias; check contextual evidence"
            if author and year and str(fields.get("year")) == year:
                if normalized(author) in map(normalized, fields.get("authors", [])):
                    rank, basis = 2, "title, author and year"
        else:
            continue
        matches.append((rank, {"path": page.relative_to(wiki).as_posix(), "basis": basis}))
    best = min((rank for rank, _ in matches), default=None)
    return [item for rank, item in matches if rank == best]


def validate(wiki, pages, paper, capture, url, *, zotero_item=None, doi=None):
    if paper not in pages or Path(paper).parent != Path("Papers"):
        raise ValueError("Stage the captured paper under Papers/")
    for name, text in pages.items():
        path = inside(wiki, name)
        kind = SCHEMAS.get(Path(name).parent.as_posix())
        if not kind or path.suffix != ".md":
            raise ValueError(f"Unexpected entity page {name}")
        fields = metadata(text)
        schemas = fields.get("entities")
        if not isinstance(schemas, list) or f"[[Meta/Entities/{kind}]]" not in schemas:
            raise ValueError(f"Missing {kind} schema on {name}")
        for schema in schemas:
            if not isinstance(schema, str) or not re.fullmatch(r"\[\[Meta/Entities/[^/#|\]]+\]\]", schema):
                raise ValueError(f"Invalid schema on {name}")
        for link in LINK.findall(text):
            target = link.split("|", 1)[0].split("#", 1)[0]
            if not target:
                continue
            relative = target + ".md"
            resolved = inside(wiki, relative)
            if relative not in pages and not resolved.is_file():
                raise ValueError(f"{name} has a missing link to {target}")
        if name == paper:
            source_link = "[[" + Path(capture).with_suffix("").as_posix() + "]]"
            if source_link not in text:
                raise ValueError("Paper requires its exact capture link")
            if fields.get("source_url") != url:
                raise ValueError("Paper source_url must match the ingestion ticket")
            if zotero_item and fields.get("zotero_item") != zotero_item:
                raise ValueError("Paper zotero_item must match the ingestion ticket")
            if doi and fields.get("doi") != doi:
                raise ValueError("Paper doi must match the normalized DOI on the ingestion ticket")
