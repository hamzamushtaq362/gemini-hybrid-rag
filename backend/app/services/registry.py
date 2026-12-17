import json
import threading
from pathlib import Path
from app.core.config import settings

_lock = threading.Lock()


def _path() -> Path:
    p = Path(settings.registry_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def load() -> dict:
    p = _path()
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def _save(data: dict) -> None:
    _path().write_text(json.dumps(data, indent=2), encoding="utf-8")


def add(doc: dict) -> None:
    with _lock:
        data = load()
        data[doc["id"]] = doc
        _save(data)


def remove(doc_id: str) -> dict | None:
    with _lock:
        data = load()
        doc = data.pop(doc_id, None)
        _save(data)
        return doc
