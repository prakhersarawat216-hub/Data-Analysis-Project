import csv
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
XML = ROOT / "reports" / "test_results.xml"
CSV = ROOT / "reports" / "test_results.csv"


def main():
    ROOT.joinpath("reports").mkdir(parents=True, exist_ok=True)
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-q",
            "tests/test_pipeline.py",
            f"--junitxml={XML}",
        ],
        cwd=ROOT,
    )

    root = ET.parse(XML).getroot()
    rows = []
    for case in root.iter("testcase"):
        failure = case.find("failure")
        error = case.find("error")
        status = "FAIL" if failure is not None or error is not None else "PASS"
        message = ""
        if failure is not None:
            message = failure.attrib.get("message", "")
        elif error is not None:
            message = error.attrib.get("message", "")
        rows.append({
            "test": case.attrib["name"],
            "status": status,
            "evidence": message or "No exception; assertion passed",
        })

    with CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["test", "status", "evidence"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Test results saved to {CSV}")
    return 0 if result.returncode == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
