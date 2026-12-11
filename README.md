# VAULT

### Vulnerability Assessment and Unified Lab Toolkit

**Final Project — Cybersecurity**

| | |
|---|---|
| **Submitted By** | Laraib Huma |
| **Roll Number** | AF202602933 |
| **Course** | Cybersecurity |
| **Trainer** | Muhammad Awais |

---

## Project Deliverables

- [Project Report PDF](https://github.com/Laraib-code23/vault/blob/main/VAULT_Project_Report.pdf)
- [Loom Video Walkthrough](https://www.loom.com/share/9e7fb43ebaa24bf2ab079d923a6071cb)

---

## Overview

VAULT is a Flask-based vulnerability assessment dashboard designed for
authorized laboratory environments. It performs OWASP ZAP baseline scans,
normalizes the results, assigns risk-based priority scores, and presents
the findings through a clean web interface and printable report.

The project was built to help students understand the complete security
assessment workflow: authorization, scanning, validation, prioritization,
and reporting.

---

## Problem Statement

Beginners often run security scanners without understanding what the results
mean. A single scan can produce many alerts with duplicate URLs, different
severity labels, and technical descriptions. Without normalization and
prioritization, it becomes difficult to decide which issues matter most.

VAULT solves this problem by converting raw scanner output into a structured
finding record with severity, confidence, affected URL, OWASP category,
evidence, remediation advice, and review status.

---

## Features

- Authorized lab target allowlist
- Written authorization confirmation before scanning
- OWASP ZAP baseline scan through Docker or local installation
- Automatic normalization and deduplication of findings
- Risk-based priority scoring
- OWASP Top 10 mapping
- Dashboard with severity and status filters
- Printable HTML report
- Safe, passive, non-exploitative scanning

---

## How It Works

```text
User Input
    ↓
Flask Dashboard
    ↓
Scope Guard and Allowlist Check
    ↓
OWASP ZAP Baseline Scan
    ↓
Parser and Finding Normalization
    ↓
Risk and Priority Scoring
    ↓
Dashboard Results
    ↓
Printable Report
```

1. The tester enters an approved target URL and confirms authorization.
2. Flask validates the request and sends it to the scope guard.
3. The scope guard checks the hostname against the allowlist.
4. The scanner runs OWASP ZAP inside a Docker container.
5. The parser removes duplicates and standardizes the findings.
6. The risk engine calculates a priority score.
7. Results are displayed on the dashboard.
8. A printable report is generated for review.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11+ | Backend programming language |
| Flask | Web framework and API routes |
| Jinja2 | Dashboard and report templates |
| HTML, CSS, JavaScript | User interface |
| OWASP ZAP | Baseline vulnerability scanning |
| Docker | Consistent ZAP execution |
| JSON | Scan result processing |
| pathlib | File and report path handling |
| urllib.parse | Target URL validation |
| SQLite | Optional scan history storage |

---

## Project Structure

```text
vault/
├── app.py
├── config.py
├── scope_guard.py
├── scanner.py
├── parser.py
├── risk.py
├── report.py
├── requirements.txt
├── pyproject.toml
├── templates/
│   ├── index.html
│   └── report.html
├── static/
│   ├── style.css
│   └── app.js
├── docs/
│   └── VAULT_Project_Report.pdf
├── reports/
└── README.md
```

---

## Requirements

- Python 3.11 or newer
- Docker Desktop
- OWASP ZAP Docker image
- A local authorized lab target, such as OWASP Juice Shop

---

## Installation

Clone the repository:

```bash
git clone [https://github.com/Laraib-code23/vault.git](https://github.com/Laraib-code23/vault.git)
cd vault
```

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
uv sync
```

If you are not using `uv`, install the packages listed in `requirements.txt`.

---

## Running the Project

### 1. Start the lab target

```bash
docker run --rm -p 3000:3000 bkimminich/juice-shop
```

### 2. Start VAULT

Open a second terminal:

```bash
uv run python app.py
```

### 3. Open the dashboard

```text
http://127.0.0.1:5000
```

Enter the target URL:

```text
http://localhost:3000
```

Provide the tester name, confirm authorization, and run the scan.

---

## Example Scan Result

A baseline scan of OWASP Juice Shop may report findings such as:

- Content Security Policy header not set
- Cross-domain misconfiguration
- Missing Cross-Origin-Embedder-Policy header
- Missing Cross-Origin-Opener-Policy header
- Dangerous JavaScript functions
- Cache-related informational findings

These findings are common in lab applications and should be reviewed
manually before being treated as confirmed vulnerabilities.

---

## Safety and Ethical Use

VAULT is intended only for:

- Local laboratory applications
- Systems owned by the tester
- Systems for which written permission has been granted

The tool does not perform exploitation, credential attacks, or destructive
testing. Public websites must not be scanned without explicit authorization.

---

## Limitations

- Baseline scanning is passive and does not prove exploitability.
- Authenticated areas are not tested by default.
- Business logic and access control issues require manual review.
- Scanner results may contain false positives.
- The tool is not a replacement for professional penetration testing.

---

## Future Work

- Authenticated scanning support
- PDF and executive report generation
- Historical scan comparison
- Manual finding validation workflow
- CI/CD integration
- Role-based access control
- CVSS scoring
- Additional scanner integrations
- Dashboard analytics and trends

---

## Disclaimer

This project was developed for educational purposes as part of a cybersecurity
final project. It must only be used against authorized lab targets. The author
is not responsible for misuse or unauthorized scanning.

---

## Author

**Laraib Huma**  
Roll No. AF202602933  
Cybersecurity — Final Project  
Trainer: Muhammad Awais
