"""Load Strix vulnerability findings from JSON output."""

import json
from pathlib import Path
from typing import Any, Optional


def load_strix_run(run_dir: Optional[str] = None) -> dict[str, Any]:
    """
    Load Strix run findings from vulnerabilities.json.

    Args:
        run_dir: Path to strix run directory (e.g., "strix_runs/run-20250731-abc").
                 If None, uses latest run in ./strix_runs/

    Returns:
        Dictionary with 'vulnerabilities' list and 'run_info' dict.

    Raises:
        FileNotFoundError: If run directory or vulnerabilities.json not found.
        json.JSONDecodeError: If JSON is malformed.
    """
    if run_dir is None:
        run_dir = find_latest_run()

    run_path = Path(run_dir)
    if not run_path.exists():
        raise FileNotFoundError(f"Run directory not found: {run_dir}")

    vuln_file = run_path / "vulnerabilities.json"
    if not vuln_file.exists():
        raise FileNotFoundError(f"No vulnerabilities.json found in {run_dir}")

    with open(vuln_file) as f:
        vulnerabilities = json.load(f)

    # Load run metadata if available
    run_info = {}
    run_file = run_path / "run.json"
    if run_file.exists():
        with open(run_file) as f:
            run_data = json.load(f)
            run_info = {
                "run_id": run_data.get("run_id"),
                "run_name": run_data.get("run_name"),
                "status": run_data.get("status"),
                "targets": run_data.get("targets_info", []),
            }

    return {
        "vulnerabilities": vulnerabilities,
        "run_info": run_info,
        "run_dir": str(run_path),
    }


def find_latest_run() -> str:
    """Find the latest Strix run in ./strix_runs/ directory."""
    runs_dir = Path("strix_runs")
    if not runs_dir.exists():
        raise FileNotFoundError("No strix_runs/ directory found. Run strix scan first.")

    runs = sorted(runs_dir.iterdir(), key=lambda p: p.stat().st_mtime, reverse=True)
    if not runs:
        raise FileNotFoundError("No runs found in strix_runs/")

    return str(runs[0])


def get_vulnerability_summary(vuln: dict[str, Any]) -> str:
    """Get a one-line summary of a vulnerability."""
    title = vuln.get("title", "Unknown")
    severity = vuln.get("severity", "unknown").upper()
    return f"{title} ({severity})"
