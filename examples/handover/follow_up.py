"""What-if exercise only. Preserve both frozen handover reviews and every input file."""
import json
from copy import deepcopy

from reconcile import HERE, load_case, reconcile, timestamp


def load_packet():
    return json.loads((HERE / "challenge.json").read_text(encoding="utf-8"))


def review(scope, inputs, packet, as_of):
    if packet["source_type"] != "synthetic_scenario":
        raise ValueError("Use only the hypothetical packet")
    snapshot_time = timestamp(as_of)
    reference_time = timestamp(scope["reviews"][-1])
    revision, event = packet["ticket_revision"], packet["extra_confirmation"]
    received = timestamp(revision["received_at"])
    if min(received, timestamp(event["received_at"])) <= reference_time or snapshot_time < reference_time:
        raise ValueError("The exercise must follow the original review")
    if revision["revised_assignment"] != event["assignment_id"]:
        raise ValueError("The two proposed records refer to different assignments")
    tables = deepcopy(inputs)
    if received <= snapshot_time:
        matches = [t for t in tables["tickets"] if t["ticket_id"] == revision["ticket_id"]]
        if len(matches) != 1 or matches[0]["assignment_id"] != revision["previous_assignment"]:
            raise ValueError("Revision does not match the original ticket")
        matches[0]["assignment_id"] = revision["revised_assignment"]
    if timestamp(event["received_at"]) <= snapshot_time:
        tables["confirmations"].append(event)
    return reconcile(scope, tables, as_of)


def summarize(scope, inputs, packet):
    points = [scope["reviews"][-1], packet["ticket_revision"]["received_at"],
              packet["escalate_by"], packet["extra_confirmation"]["received_at"]]
    if any(timestamp(a) >= timestamp(b) for a, b in zip(points, points[1:])):
        raise ValueError("The sequence must separate the correction, deadline and service record")
    for moment in points:
        result = review(scope, inputs, packet, moment)
        counts = result["counts"]
        yield (f"{moment} | {result['covered']}/{result['due']} linked | "
               f"{counts['On time']} timely | {counts['Late']} late | {counts['Unknown']} unknown")


if __name__ == "__main__":
    print("What-if exercise only. No original record changed.")
    for line in summarize(*load_case(), load_packet()):
        print(line)
