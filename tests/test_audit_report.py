import json

from reports.audit_report import generate_audit_report


def test_audit_report_generation():
    report = generate_audit_report()

    assert report["report_name"] == (
        "Universal AI Agent Audit Report"
    )

    assert "generated_at" in report
    assert "summary" in report
    assert "events" in report

    assert report["summary"]["total_events"] >= 0

    assert isinstance(report["events"], list)

    print("Audit report test passed successfully.")


if __name__ == "__main__":
    test_audit_report_generation()