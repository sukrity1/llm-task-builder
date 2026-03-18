import json
from pathlib import Path


class SimpleRAGMemory:
    def __init__(self, store_path: Path):
        self.store_path = store_path
        self.store_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.store_path.exists():
            self.store_path.write_text("[]", encoding="utf-8")

    def _read(self) -> list[str]:
        try:
            return json.loads(self.store_path.read_text(encoding="utf-8"))
        except Exception:
            return []

    def _write(self, data: list[str]) -> None:
        self.store_path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def add(self, text: str) -> None:
        data = self._read()
        data.append(text)
        self._write(data)

    def search(self, query: str, limit: int = 3) -> list[str]:
        data = self._read()
        scored = []
        q = query.lower()
        for item in data:
            score = item.lower().count(q) if q else 0
            scored.append((score, item))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [item for _, item in scored[:limit]]