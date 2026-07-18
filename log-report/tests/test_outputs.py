import json
from pathlib import Path

REPORT = Path("/app/report.json")


def load_report():
    assert REPORT.exists(), "report.json was not created"
    with REPORT.open() as f:
        return json.load(f)


def test_report_exists():
    """Success criterion 1: Create the output file /app/report.json."""
    assert REPORT.exists(), "report.json was not created"


def test_total_requests():
    """Success criterion 2: Set total_requests to the total number of requests."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3: Set unique_ips to the number of unique client IP addresses."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 4: Set top_path to the most frequently requested request path."""
    report = load_report()
    assert report["top_path"] == "/index.html"