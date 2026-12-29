import json
from datetime import datetime, timezone
from pathlib import Path


class UsageReport:
    """Generate usage and cost reports for the AI agent."""

    def __init__(self):
        self.report_dir = (
            Path(__file__).resolve().parent.parent / "reports"
        )
        self.report_dir.mkdir(parents=True, exist_ok=True)

    def generate(self, cost_data: dict) -> dict:
        """Create and save a usage report."""

        report = {
            "report_name": "AI Agent Usage Report",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "usage": cost_data
        }

        report_path = self.report_dir / "latest_usage_report.json"

        with open(report_path, "w", encoding="utf-8") as file:
            json.dump(report, file, indent=4)

        return report