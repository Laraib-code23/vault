# scope_guard.py
from urllib.parse import urlparse

ALLOWED_HOSTS = {
    "localhost",
    "127.0.0.1",
    "juice-shop.local",
    "dvwa.local",
}

def validate_target(url: str) -> str:
    parsed = urlparse(url)

    if parsed.scheme not in {"http", "https"}:
        raise ValueError("Only HTTP and HTTPS targets are allowed.")

    if not parsed.hostname:
        raise ValueError("Target must include a valid hostname.")

    if parsed.hostname not in ALLOWED_HOSTS:
        raise PermissionError(
            f"Target '{parsed.hostname}' is not in the approved lab allowlist."
        )

    return url.rstrip("/")