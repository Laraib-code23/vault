// static/app.js
const form = document.getElementById("scan-form");
const scanButton = document.getElementById("scan-btn");
const statusBox = document.getElementById("status");
const resultsCard = document.getElementById("results-card");
const findingsBody = document.getElementById("findings-body");
const summary = document.getElementById("summary");

function setStatus(message, type = "") {
    statusBox.textContent = message;
    statusBox.className = `status ${type}`.trim();
}

function renderFindings(findings) {
    findingsBody.innerHTML = "";

    if (!findings || findings.length === 0) {
        const row = document.createElement("tr");
        const cell = document.createElement("td");
        cell.colSpan = 5;
        cell.textContent = "No findings returned.";
        row.appendChild(cell);
        findingsBody.appendChild(row);
        return;
    }

    findings.forEach((finding) => {
        const row = document.createElement("tr");

        const severityCell = document.createElement("td");
        const badge = document.createElement("span");
        badge.className = `severity ${String(finding.severity).toLowerCase()}`;
        badge.textContent = finding.severity || "Informational";
        severityCell.appendChild(badge);

        const titleCell = document.createElement("td");
        titleCell.textContent = finding.title || "Unknown finding";

        const owaspCell = document.createElement("td");
        owaspCell.textContent = finding.owasp_top10 || "Unmapped";

        const priorityCell = document.createElement("td");
        priorityCell.textContent = finding.priority ?? "-";

        const statusCell = document.createElement("td");
        statusCell.textContent = finding.status || "Needs Review";

        row.append(
            severityCell,
            titleCell,
            owaspCell,
            priorityCell,
            statusCell
        );

        findingsBody.appendChild(row);
    });
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const target = document.getElementById("target").value.trim();
    const tester = document.getElementById("tester").value.trim();
    const authorized = document.getElementById("authorized").checked;

    if (!target || !tester) {
        setStatus("Target URL and tester name are required.", "error");
        return;
    }

    if (!authorized) {
        setStatus("Authorization confirmation is required.", "error");
        return;
    }

    scanButton.disabled = true;
    setStatus("Scan running. Please wait...");
    resultsCard.classList.add("hidden");

    try {
        const response = await fetch("/api/scan", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                target: target,
                tester: tester,
                authorized: authorized
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Scan failed.");
        }

        summary.textContent =
            `${data.total_findings} findings found for ${data.target}.`;

        renderFindings(data.findings);
        resultsCard.classList.remove("hidden");
        setStatus("Scan completed successfully.", "success");
    } catch (error) {
        setStatus(error.message, "error");
    } finally {
        scanButton.disabled = false;
    }
});