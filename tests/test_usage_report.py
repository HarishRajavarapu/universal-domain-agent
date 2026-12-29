from metrics.usage_report import UsageReport


def test_usage_report_generation():
    cost_data = {
        "input_tokens": 1000,
        "output_tokens": 500,
        "total_tokens": 1500,
        "cost": 0.00035
    }

    report = UsageReport().generate(cost_data)

    assert report["report_name"] == "AI Agent Usage Report"
    assert report["usage"]["input_tokens"] == 1000
    assert report["usage"]["output_tokens"] == 500
    assert report["usage"]["total_tokens"] == 1500

    print("Usage report test passed successfully.")


if __name__ == "__main__":
    test_usage_report_generation()