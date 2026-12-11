# parser.py
OWASP_MAP = {
    "Missing Anti-clickjacking Header": "A05:2021",
    "Content Security Policy Header Not Set": "A05:2021",
    "X-Content-Type-Options Header Missing": "A05:2021",
    "Server Leaks Version Information": "A05:2021",
    "Cookie Without Secure Flag": "A02:2021",
    "Cookie No HttpOnly Flag": "A02:2021",
    "Cross-Domain JavaScript Source File Inclusion": "A08:2021",
    "Vulnerable JavaScript Dependency": "A06:2021",
}

def normalize_findings(zap_json: dict) -> list[dict]:
    findings = []
    seen = set()

    for site in zap_json.get("site", []):
        for alert in site.get("alerts", []):
            title = alert.get("alert", "Unknown finding")
            url = alert.get("url", site.get("@name", ""))
            key = (title, url)

            if key in seen:
                continue
            seen.add(key)

            findings.append({
                "title": title,
                "severity": alert.get("riskdesc", "Informational").split(" ")[0],
                "confidence": alert.get("confidence", "Medium"),
                "url": url,
                "description": alert.get("desc", ""),
                "evidence": alert.get("evidence", ""),
                "solution": alert.get("solution", ""),
                "owasp_top10": OWASP_MAP.get(title, "Unmapped"),
                "status": "Needs Review",
            })

    return findings