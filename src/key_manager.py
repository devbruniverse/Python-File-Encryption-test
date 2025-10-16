from cryptography.fernet import Fernet
from pathlib import Path


def generate_key(path: str) -> None:
    key = Fernet.generate_key()
    p = Path(path)
    p.write_bytes(key)

    try:
        p.chmod(0o600)
    except Exception:
        pass


def load_key(path: str) -> bytes:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Key file not found: {path}")
    return p.read_bytes()
