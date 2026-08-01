"""Pretty-printing and formatting utilities for Coach."""

from typing import Any


def format_vulnerability_list(vulnerabilities: list[dict[str, Any]]) -> str:
    """Format list of vulnerabilities for display."""
    if not vulnerabilities:
        return "No vulnerabilities found."

    # Group by severity
    severity_order = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}
    sorted_vulns = sorted(
        vulnerabilities,
        key=lambda v: (severity_order.get(v.get("severity", "").lower(), 999), v.get("title", "")),
    )

    lines = []
    for i, vuln in enumerate(sorted_vulns, 1):
        title = vuln.get("title", "Unknown")
        severity = vuln.get("severity", "unknown").upper()
        severity_icon = {
            "CRITICAL": "🔴",
            "HIGH": "🟠",
            "MEDIUM": "🟡",
            "LOW": "🔵",
            "INFO": "⚪",
        }.get(severity, "❓")

        lines.append(f"  [{i:2d}] {severity_icon} {title:<50} [{severity}]")

    header = f"\n📋 Vulnerabilities ({len(vulnerabilities)} found):\n"
    return header + "\n".join(lines)


def format_single_vulnerability(vuln: dict[str, Any], index: int) -> str:
    """Format detailed view of a single vulnerability."""
    lines = [
        f"\n{'='*70}",
        f"Vulnerability #{index}",
        f"{'='*70}\n",
        f"Title:    {vuln.get('title', 'N/A')}",
        f"Severity: {vuln.get('severity', 'N/A').upper()}",
        f"ID:       {vuln.get('id', 'N/A')}",
    ]

    if vuln.get("cvss"):
        lines.append(f"CVSS:     {vuln['cvss']}")
    if vuln.get("cwe"):
        lines.append(f"CWE:      {vuln['cwe']}")
    if vuln.get("cve"):
        lines.append(f"CVE:      {vuln['cve']}")

    lines.append(f"\nDescription:\n{vuln.get('description', 'N/A')}")

    if vuln.get("impact"):
        lines.append(f"\nImpact:\n{vuln.get('impact')}")

    if vuln.get("code_locations"):
        lines.append("\nAffected Code:")
        for loc in vuln["code_locations"]:
            lines.append(f"  📄 {loc.get('file', 'N/A')} (lines {loc.get('start_line', '?')}-{loc.get('end_line', '?')})")

    lines.append(f"\n{'='*70}\n")
    return "\n".join(lines)


def format_coach_response(response: str) -> str:
    """Format coach response for display."""
    return f"\n🧑‍🏫 Coach:\n{response}\n"


def format_thinking(message: str) -> str:
    """Format coach thinking/processing message."""
    return f"\n💭 {message}"
