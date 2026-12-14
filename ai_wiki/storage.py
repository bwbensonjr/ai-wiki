import hashlib
import json
import os
import tempfile
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def file_digest(path):
    checksum = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            checksum.update(chunk)
    return checksum.hexdigest()


def fingerprint(path):
    try:
        return file_digest(path)
    except FileNotFoundError:
        return None


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
            stream.close()
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)


def save(path, obj):
    atomic(path, (json.dumps(obj, indent=2) + "\n").encode())


def load(path):
    return json.loads(path.read_bytes())


def inside(root, relative):
    target = root / relative
    if target.resolve() != target or not target.is_relative_to(root):
        raise ValueError(f"Unsafe wiki path {relative}")
    return target
