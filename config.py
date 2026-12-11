# config.py
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

ALLOWED_HOSTS = {
    "localhost",
    "127.0.0.1",
    "juice-shop.local",
    "dvwa.local",
}

REPORT_DIR = BASE_DIR / "reports"
DATABASE_PATH = BASE_DIR / "vault.db"

SECRET_KEY = "change-this-in-production"
SCAN_TIMEOUT = 600
MAX_SCAN_MINUTES = 5