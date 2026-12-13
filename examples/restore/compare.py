"""Compare two local manifests, independently of any archive or restoration tool."""
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
SOURCES = ("output/pdf/handover-decision.pdf", "output/pdf/dispatch-decision.pdf",
           "tools/render_brief.py")
EXPECTED = {Path(p).name for p in SOURCES}


def digest(value):
    return isinstance(value, str) and re.fullmatch("[a-f0-9]{64}", value) is not None


def moment(value):
    # PowerShell's round-trip format has seven decimals. Python 3.10 accepts six.
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{7}\+00:00", value):
        raise ValueError("Expected round-trip UTC timestamp")
    return datetime.fromisoformat(value[:26] + "+00:00"), int(value[26])


def index(rows):
    result = {}
    for item in rows:
        key, size, code = item["name"], item["bytes"], item["sha256"]
        if (key in result or key not in EXPECTED or not digest(code)
                or type(size) is not int or size < 0):
            raise ValueError("Invalid row or unexpected scope")
        result[key] = (size, code)
    return result


def compare(record):
    try:
        before, after = record["before"], record["after"]
        if (record["purpose"] != "local_rehearsal" or record["procedure"] != "R1"
                or not digest(record["archive_sha256"])
                or not re.fullmatch("[a-f0-9]{32}", before["run"])
                or before["run"] != after["run"]
                or not moment(before["at"]) < moment(record["archived_at"]) < moment(after["at"])):
            return "unresolved", "scope, run or timing"
        base, result = index(before["items"]), index(after["items"])
    except (KeyError, ValueError, TypeError):
        return "unresolved", "invalid manifest"
    if base.keys() != EXPECTED or any(size == 0 for size, _ in base.values()):
        return "unresolved", "invalid baseline"
    changed = sorted(k for k in result if result[k] != base[k])
    missing = sorted(EXPECTED - result.keys())
    details = []
    if changed:
        details.append("different " + ", ".join(changed))
    if missing:
        details.append("unconfirmed " + ", ".join(missing))
    if details:
        return ("mismatch" if changed else "unresolved"), " | ".join(details)
    return "match", f"{len(result)} of {len(base)} files"


def verify_sources(record, root):
    """Separately bind the captured baseline to the three supplied source artifacts."""
    frozen = index(record["before"]["items"])
    for source in SOURCES:
        path = root / source
        data = path.read_bytes()
        if frozen.get(path.name) != (len(data), sha256(data).hexdigest()):
            raise ValueError(f"Source differs from frozen rehearsal: {source}")


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "observation.json"
    record = json.loads(path.read_text(encoding="utf-8-sig"))
    status, reason = compare(record)
    print(f"Recorded file integrity | {status} | {reason}")
    if status != "match":
        sys.exit(1)
    verify_sources(record, HERE.parents[1])
    print("The three included sources match the recorded baseline. No new restore was run.")
