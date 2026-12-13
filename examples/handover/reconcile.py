"""Reconcile three fictional administrative registers. No external systems are queried."""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMAS = {
    "assignments": "assignment_id worker_id package record_set end_at extension_id approved_at new_end_at",
    "tickets": "ticket_id assignment_id closed_at",
    "confirmations": "event_id assignment_id removed_at received_at",
}


def timestamp(value):
    if not isinstance(value, str) or "T" not in value:
        raise ValueError("Expected a dated event with time")
    result = datetime.fromisoformat(value[:-1] + "+00:00" if value.endswith("Z") else value)
    if result.utcoffset() is None:
        raise ValueError("An explicit time offset is required")
    return result


def load_case():
    scope = json.loads((HERE / "scope.json").read_text(encoding="utf-8"))
    tables = {}
    for name in SCHEMAS:
        with (HERE / f"{name}.csv").open(encoding="utf-8", newline="") as source:
            rows = csv.DictReader(source, strict=True)
            if rows.fieldnames != SCHEMAS[name].split() + ["source_type"]:
                raise ValueError(f"Unexpected columns in {name}")
            tables[name] = list(rows)
    return scope, tables


def validate(scope, tables):
    if scope["case_id"] != "DEMO-HANDOVER" or scope["source_type"] != "synthetic_scenario":
        raise ValueError("This example requires the synthetic handover case")
    if scope["package"] != "West":
        raise ValueError("Unexpected package for this frozen exercise")
    if len(tables["assignments"]) != scope["roster_rows"] or not tables["assignments"]:
        raise ValueError("Reconcile the assignment roster to its source total")
    for name, fields in SCHEMAS.items():
        keys = set()
        key = fields.split()[0]
        for row in tables[name]:
            if row["source_type"] != scope["source_type"] or None in row or None in row.values():
                raise ValueError(f"Invalid {name} record or evidence type")
            if row[key] in keys or not row[key].strip():
                raise ValueError(f"Missing or duplicate {key}")
            if any(not row[f].strip() for f in fields.split()
                   if f not in {"extension_id", "approved_at", "new_end_at", "closed_at"}):
                raise ValueError(f"Missing required {name} field")
            keys.add(row[key])
    for row in tables["assignments"]:
        if row["package"] not in {"West", "East"} or row["record_set"] not in {"Jobs", "Drawings"}:
            raise ValueError("Resolve unknown package or record set before excluding assignments")
    roster = {r["assignment_id"] for r in tables["assignments"]}
    for row in tables["tickets"] + tables["confirmations"]:
        if row["assignment_id"] not in roster:
            raise ValueError("Unmatched assignment reference")
    extensions = [r["extension_id"] for r in tables["assignments"] if r["extension_id"]]
    if len(extensions) != len(set(extensions)):
        raise ValueError("Duplicate extension reference")


def reconcile(scope, tables, review):
    validate(scope, tables)
    cutoff, as_of = timestamp(scope["handover_at"]), timestamp(review)
    if as_of < cutoff:
        raise ValueError("Review predates handover")
    due, excluded = {}, {}
    for row in tables["assignments"]:
        ref = row["assignment_id"]
        end = timestamp(row["end_at"])
        ext = row["extension_id"], row["approved_at"], row["new_end_at"]
        if any(ext):
            if not all(ext) or timestamp(ext[2]) <= end:
                raise ValueError(f"Unusable extension for {ref}")
            if timestamp(ext[1]) <= end and timestamp(ext[1]) <= cutoff:
                end = timestamp(ext[2])
        if row["package"] != scope["package"]:
            excluded[ref] = "Other package"
        elif end > cutoff:
            excluded[ref] = "Later end"
        else:
            due[ref] = end
    if not due:
        raise ValueError("No due assignments in scope. Confirm the population.")

    tickets = defaultdict(list)
    closed = total = 0
    for row in tables["tickets"]:
        ref = row["assignment_id"]
        if ref not in due:
            raise ValueError(f"Ticket outside the frozen population for {ref}")
        total += 1
        if row["closed_at"] and timestamp(row["closed_at"]) <= as_of:
            closed += 1
            tickets[ref].append(row["ticket_id"])

    observed = {}
    for row in tables["confirmations"]:
        ref = row["assignment_id"]
        received, removed = timestamp(row["received_at"]), timestamp(row["removed_at"])
        if received < removed:
            raise ValueError(f"Receipt predates removal for {ref}")
        if received > as_of:
            continue
        if ref not in due or ref in observed:
            raise ValueError(f"Out-of-scope or ambiguous confirmation for {ref}")
        observed[ref] = row["event_id"], removed

    rows = []
    for ref, deadline in sorted(due.items()):
        event, when = observed.get(ref, (None, None))
        result = "Unknown" if when is None else "On time" if when <= deadline else "Late"
        rows.append({"id": ref, "tickets": sorted(tickets[ref]), "event": event,
                     "at": when.astimezone(cutoff.tzinfo).isoformat() if when else None,
                     "result": result})
    return {"review": review, "due": len(due), "excluded": excluded, "tickets": total,
            "closed": closed, "covered": sum(bool(r["tickets"]) for r in rows),
            "counts": Counter(r["result"] for r in rows), "rows": rows}


def report(scope, tables):
    sections = ["# Handover reconciliation", "",
                "Synthetic records · Removal timing only · Effective permissions reviewed separately", "",
                f"Package **{scope['package']}**. Handover at {scope['handover_at']}. "
                "Times below use the offset of the handover.", "",
                "[Read the decision and limitations](README.md)."]
    reviews = scope["reviews"]
    if len(reviews) != 2 or timestamp(reviews[0]) >= timestamp(reviews[1]):
        raise ValueError("Two increasing review times are required")
    for review in reviews:
        r = reconcile(scope, tables, review)
        counts = r["counts"]
        sections += ["", f"## Evidence received by {review}", "",
                     f"{r['closed']} of {r['tickets']} tickets closed. Closed tickets cover "
                     f"{r['covered']} of {r['due']} due assignments.", "",
                     f"**{counts['On time']} on time · {counts['Late']} late · "
                     f"{counts['Unknown']} unknown**", "",
                     "| Assignment | Closed tickets | Confirmation | Removal time | Result |",
                     "| --- | --- | --- | --- | --- |"]
        for item in r["rows"]:
            sections.append(f"| {item['id']} | {', '.join(item['tickets']) or 'None'} | "
                            f"{item['event'] or 'Missing'} | {item['at'] or 'Unknown'} | {item['result']} |")
        sections += ["", "Excluded assignments", ""]
        sections.extend(f"- {ref} · {reason}" for ref, reason in sorted(r["excluded"].items()))
    return "\n".join(sections) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare with the published working paper")
    args = parser.parse_args()
    result = report(*load_case())
    if args.check:
        if result != (HERE / "results.md").read_text(encoding="utf-8"):
            raise SystemExit("Published results differ. Review the changes before updating the report.")
        print("Both synthetic handover snapshots match results.md.")
    else:
        print(result, end="")
