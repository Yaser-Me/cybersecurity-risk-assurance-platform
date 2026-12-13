"""Reproduce the examples. Add --plan in the owner workspace for the delivery checks."""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_inputs():
    folder = ROOT / "examples"
    expected = ["handover/scope.json", "handover/assignments.csv", "handover/tickets.csv",
                "handover/confirmations.csv", "handover/challenge.json", "recovery/assumptions.json",
                "handover/rights.csv"]
    fields = "input_id case_id path source_type purpose role_in_decision limitation sha256"
    with (folder / "input-index.csv").open(encoding="utf-8", newline="") as source:
        table = csv.DictReader(source, strict=True)
        require(table.fieldnames == fields.split(), "Input index headers changed")
        rows = list(table)
    require(len(rows) == len(expected), "Unexpected input count")
    for row in rows:
        require(None not in row and all(value and value.strip() for value in row.values()),
                "Missing or invalid input metadata")
    require(len({row["path"] for row in rows}) == len(rows), "Duplicate input path")
    for i, path in enumerate(expected, 1):
        row = next((r for r in rows if r["path"] == path), None)
        require(row and row["input_id"] == f"IN{i:02}", f"Check input ID for {path}")
        case = "DEMO-HANDOVER" if path.startswith("handover/") else "DEMO-DISPATCH"
        require(row["case_id"] == case and row["purpose"] == "demonstration" and
                row["source_type"] == "synthetic_scenario", f"Check scope of {path}")
        require(sha256((folder / path).read_bytes()).hexdigest() == row["sha256"],
                f"Input bytes changed for {path}. Review source, purpose and dependent results.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", action="store_true", help="Check the private delivery plan too")
    args = parser.parse_args()
    if args.plan:
        if not (ROOT / "tools/check_plan.py").is_file():
            parser.error("--plan needs the owner pack. Omit it to reproduce the public cases.")
        from check_plan import check_plan
        check_plan()
    check_inputs()
    print("Seven synthetic input hashes match.", flush=True)
    for example in ("handover", "recovery", "restore"):
        print(f"Testing {example}", flush=True)
        folder = ROOT / "examples" / example
        require(any(folder.glob("test_*.py")), f"Missing tests for {example}")
        subprocess.run([sys.executable, "-B", "-m", "unittest", "discover",
                        "-s", str(folder)], cwd=ROOT, check=True)
    for job in (["examples/handover/reconcile.py", "--check"], ["examples/restore/compare.py"]):
        subprocess.run([sys.executable, "-B", *job], cwd=ROOT, check=True)
    print("These checks reproduce the examples. Control effectiveness still requires separate evidence and review.")


if __name__ == "__main__":
    main()
