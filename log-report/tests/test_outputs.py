import json
import re
from collections import Counter
from pathlib import Path

LOG = Path("/app/access.log")
REPORT = Path("/app/report.json")


def _expected_from_log():
    paths, ips, total = Counter(), set(), 0
    with LOG.open() as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            match = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if match:
                paths[match.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_report_exists_and_valid_json():
    """Success criterion 1: /app/report.json exists and contains valid JSON with required keys."""
    assert REPORT.exists(), "report.json not found"
    data = json.loads(REPORT.read_text())
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Success criterion 2: total_requests equals the number of non-empty log lines."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == _expected_from_log()["total_requests"]


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IP addresses."""
    data = json.loads(REPORT.read_text())
    assert data["unique_ips"] == _expected_from_log()["unique_ips"]


def test_top_path():
    """Success criterion 4: top_path equals the most frequently requested path."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] == _expected_from_log()["top_path"]
