import json
import re
from http.client import HTTPConnection, HTTPException
from pathlib import Path
from urllib.parse import unquote, urlsplit


LIBRARY = "/api/users/0"
COLLECTION_NAME = "AI Wiki"
LOCAL_ACCESS = "Enable local access in Zotero Settings > Advanced."
KEY = re.compile(r"[A-Z0-9]{8}")
VENUE_FIELDS = ("publicationTitle", "proceedingsTitle", "repository", "bookTitle",
                "institution", "university")


def zotero_key(value):
    if not isinstance(value, str) or not KEY.fullmatch(value):
        raise ValueError("Invalid Zotero key")
    return value


class Zotero:
    def request(self, path, expected=200):
        connection = HTTPConnection("localhost", 23119, timeout=10)
        try:
            connection.request("GET", LIBRARY + path, headers={"Zotero-API-Version": "3"})
            response = connection.getresponse()
            if response.status == 403:
                raise ValueError(f"Zotero denied local API access. {LOCAL_ACCESS}")
            if response.status != expected:
                raise ValueError(f"Zotero returned HTTP {response.status} for {path}")
            if expected == 302:
                return response.getheader("Location", "")
            return json.loads(response.read())
        except (OSError, HTTPException) as error:
            raise ValueError(f"Could not reach the Zotero local API. Open Zotero Desktop. {LOCAL_ACCESS}") from error
        finally:
            connection.close()

    def collection(self, key):
        if key:
            return self.request(f"/collections/{zotero_key(key)}")
        matches = [entry for entry in self.request("/collections")
                   if entry["data"]["name"] == COLLECTION_NAME]
        if not matches:
            raise ValueError(f'No Zotero collection named "{COLLECTION_NAME}"')
        if len(matches) > 1:
            keys = ", ".join(entry["key"] for entry in matches)
            raise ValueError(f'Multiple Zotero collections named "{COLLECTION_NAME}". '
                             f"Choose --collection-key from {keys}")
        return matches[0]

    def attachment(self, item_key):
        children = self.request(f"/items/{item_key}/children")
        pdfs = [entry["data"] for entry in children
                if entry["data"].get("itemType") == "attachment"
                and entry["data"].get("contentType", "").lower() == "application/pdf"]
        if not pdfs:
            raise ValueError("No PDF attachment")
        if len(pdfs) > 1:
            names = ", ".join(f"{pdf.get('title') or pdf.get('filename') or 'PDF'} ({pdf['key']})"
                              for pdf in pdfs)
            raise ValueError(f"Multiple PDF attachments: {names}")
        key = zotero_key(pdfs[0]["key"])
        uri = urlsplit(self.request(f"/items/{key}/file", expected=302))
        if uri.scheme != "file" or uri.netloc not in {"", "localhost"}:
            raise ValueError("Zotero did not return a local attachment path")
        path = Path(unquote(uri.path))
        try:
            if not path.is_absolute() or not path.is_file():
                raise ValueError("PDF attachment is missing from disk")
            with path.open("rb") as stream:
                if b"%PDF-" not in stream.read(1024):
                    raise ValueError("Attachment is not a PDF")
        except OSError:
            raise ValueError("PDF attachment is unreadable") from None
        return key, path

    def papers(self, key=None):
        collection = self.collection(key)
        collection_key = zotero_key(collection["key"])
        items = self.request(f"/collections/{collection_key}/items/top")
        for item in items:
            data = item["data"]
            if data.get("itemType") in {"attachment", "note", "annotation"}:
                continue
            item_key = zotero_key(item["key"])
            title = " ".join(data.get("title", "").split())
            if not title:
                yield {"item_key": item_key, "title": item_key}, None, "Missing paper title"
                continue
            library = item.get("library", collection.get("library", {}))
            authors = [" ".join(filter(None, (person.get("firstName"), person.get("lastName"))))
                       or person.get("name", "") for person in data.get("creators", [])
                       if person.get("creatorType") == "author"]
            year = re.search(r"\b[0-9]{4}\b", data.get("date", ""))
            metadata = {
                "library": str(library.get("id") or "local"), "collection_key": collection_key,
                "item_key": item_key, "title": title, "authors": list(filter(None, authors)),
                "year": int(year[0]) if year else None, "doi": data.get("DOI"),
                "venue": next((data[field] for field in VENUE_FIELDS if data.get(field)), None),
                "source_url": data.get("url"),
            }
            try:
                metadata["attachment_key"], path = self.attachment(item_key)
                yield metadata, path, None
            except ValueError as error:
                yield metadata, None, str(error)
