# app.py
import subprocess

from flask import Flask, jsonify, render_template, request

from scope_guard import validate_target
from scanner import run_baseline_scan
from parser import normalize_findings
from risk import priority_score


app = Flask(__name__)
app.config.from_pyfile("config.py")


@app.get("/")
def home():
    """Render the main dashboard."""
    return render_template("index.html")


@app.get("/health")
def health():
    """Simple health check for the Flask application."""
    return jsonify({"status": "ok"})


@app.post("/api/scan")
def start_scan():
    """Validate the target, run a baseline scan, and return findings."""

    # 1. Validate JSON body
    if not request.is_json:
        return jsonify({"error": "Request body must be JSON."}), 400

    data = request.get_json(silent=True) or {}

    target_input = str(data.get("target", "")).strip()
    tester = str(data.get("tester", "")).strip()
    authorized = data.get("authorized") is True

    if not target_input:
        return jsonify({"error": "Target URL is required."}), 400

    if not tester:
        return jsonify({"error": "Tester name is required."}), 400

    # 2. Enforce authorization
    if not authorized:
        return jsonify({
            "error": "Written authorization is required before scanning."
        }), 403

    # 3. Enforce allowlist
    try:
        target = validate_target(target_input)
    except (ValueError, PermissionError) as error:
        return jsonify({"error": str(error)}), 400

    # 4. Run scan with error handling
    try:
        zap_result = run_baseline_scan(target)
        findings = normalize_findings(zap_result)

    except FileNotFoundError:
        app.logger.exception("ZAP executable was not found.")
        return jsonify({
            "error": (
                "OWASP ZAP is not installed or zap-baseline.py is not "
                "available in PATH."
            )
        }), 500

    except subprocess.TimeoutExpired:
        app.logger.exception("ZAP scan timed out.")
        return jsonify({
            "error": "The scan timed out. Try a smaller target or increase the timeout."
        }), 504

    except RuntimeError as error:
        app.logger.exception("ZAP scan failed.")
        return jsonify({
            "error": f"Scan failed: {str(error)}"
        }), 500

    except Exception:
        app.logger.exception("Unexpected error during scan.")
        return jsonify({
            "error": "An unexpected error occurred. Check the server logs."
        }), 500

    # 5. Calculate priority and severity summary
    severity_counts = {
        "Critical": 0,
        "High": 0,
        "Medium": 0,
        "Low": 0,
        "Informational": 0,
    }

    for finding in findings:
        finding["priority"] = priority_score(finding)

        severity = finding.get("severity", "Informational")
        if severity in severity_counts:
            severity_counts[severity] += 1

    findings.sort(key=lambda item: item["priority"], reverse=True)

    # 6. Return normalized response
    return jsonify({
        "target": target,
        "tester": tester,
        "total_findings": len(findings),
        "severity_counts": severity_counts,
        "findings": findings,
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)