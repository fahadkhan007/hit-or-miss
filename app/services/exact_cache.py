import hashlib

_store: dict[str, str] = {}


def _key(prompt: str) -> str:
    return hashlib.sha256(prompt.strip().lower().encode()).hexdigest()


def get(prompt: str) -> str | None:
    return _store.get(_key(prompt),None)


def put(prompt: str, answer: str) -> None:
    _store[_key(prompt)] = answer
    
    
def clear()->None:
    _store.clear()