import json
from pathlib import Path

MEMORY_FILE = Path("memory_store.json")


def _load_store() -> dict:
    if MEMORY_FILE.exists():
        return json.loads(MEMORY_FILE.read_text())
    return {}


def _save_store(store: dict):
    MEMORY_FILE.write_text(json.dumps(store, indent=2))


def get_memory(customer_id: str) -> list:
    """Return past interaction summaries for a customer."""
    return _load_store().get(customer_id, [])


def save_memory(customer_id: str, summary: str):
    """Append a new interaction summary for a customer."""
    store = _load_store()
    store.setdefault(customer_id, []).append(summary)
    # Keep last 10 interactions
    store[customer_id] = store[customer_id][-10:]
    _save_store(store)
