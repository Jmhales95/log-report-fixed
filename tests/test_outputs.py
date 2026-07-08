import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}


def load_report():
    assert REPORT_PATH.exists(), "Expected /app/report.json to exist"
    try:
        data = json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json must contain valid JSON") from exc
    assert isinstance(data, dict), "/app/report.json must contain a JSON object"
    return data


def test_report_schema_and_path():
    """Success criterion 1: report is valid JSON at /app/report.json with exactly the required keys."""
    data = load_report()
    assert set(data) == REQUIRED_KEYS


def test_total_requests_value():
    """Success criterion 2: total_requests equals the number of non-empty access-log lines."""
    data = load_report()
    assert data["total_requests"] == 6


def test_unique_ips_value():
    """Success criterion 3: unique_ips equals the number of distinct client IP addresses."""
    data = load_report()
    assert data["unique_ips"] == 3


def test_top_path_value():
    """Success criterion 4: top_path equals the most frequently requested path."""
    data = load_report()
    assert data["top_path"] == "/index.html"
