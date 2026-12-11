# scanner.py
import json
import shutil
import subprocess
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

from config import REPORT_DIR, SCAN_TIMEOUT

REPORT_DIR.mkdir(parents=True, exist_ok=True)


def _docker_target(target: str) -> str:
    """Convert localhost to Docker Desktop's host alias."""
    parsed = urlparse(target)

    if parsed.hostname in {"localhost", "127.0.0.1"}:
        netloc = parsed.netloc.replace(
            parsed.hostname, "host.docker.internal", 1
        )
        return parsed._replace(netloc=netloc).geturl()

    return target


def run_baseline_scan(target: str) -> dict:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_report = REPORT_DIR / f"zap_{timestamp}.json"

    if shutil.which("zap-baseline.py"):
        command = [
            "zap-baseline.py",
            "-t", target,
            "-J", str(json_report),
            "-m", "2",
            "-T", "5",
        ]

    elif shutil.which("docker"):
        scan_target = _docker_target(target)
        mount_path = f"{REPORT_DIR.resolve()}:/zap/wrk/:rw"

        command = [
            "docker", "run", "--rm",
            "-v", mount_path,
            "-t", "ghcr.io/zaproxy/zaproxy:stable",
            "zap-baseline.py",
            "-t", scan_target,
            "-J", json_report.name,
            "-m", "2",
            "-T", "5",
        ]

    else:
        raise RuntimeError(
            "Neither zap-baseline.py nor Docker is available. "
            "Install Docker Desktop and try again."
        )

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        timeout=SCAN_TIMEOUT,
    )

    if not json_report.exists():
        error_output = (result.stderr or result.stdout or "").strip()
        raise RuntimeError(
            "ZAP did not produce a JSON report. "
            f"Scanner output: {error_output[-500:]}"
        )

    with open(json_report, "r", encoding="utf-8") as file:
        return json.load(file)