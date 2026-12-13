"""Dispatch planning example. Calculates elapsed minutes from explicit assumptions."""

import json
from pathlib import Path


DURATIONS = {
    "rto", "maximum_tolerable_disruption", "rpo", "identity_ready", "backup_ready",
    "work_orders_restore", "drawings_restore", "dispatch_validation",
}


def estimate(inputs, *, parallel=False):
    """Both restores wait for both prerequisites. Validation waits for both restores."""
    if inputs.get("source_type") != "synthetic_scenario" or inputs.get("unit") != "minutes":
        raise ValueError("Expected scenario assumptions expressed in minutes")
    for key in sorted(DURATIONS):
        value = inputs.get(key)
        if type(value) is not int or value < 0 or (value == 0 and key != "rpo"):
            raise ValueError(f"Missing or invalid minutes for {key}")
    if inputs["rto"] > inputs["maximum_tolerable_disruption"]:
        raise ValueError("Recovery target exceeds disruption tolerance")
    if type(parallel) is not bool:
        raise ValueError("Specify whether the two restores can run concurrently")

    ready = max(inputs["identity_ready"], inputs["backup_ready"])
    jobs = inputs["work_orders_restore"], inputs["drawings_restore"]
    restore = max(jobs) if parallel else sum(jobs)
    elapsed = ready + restore + inputs["dispatch_validation"]
    return elapsed, inputs["rto"] - elapsed


def scenarios(inputs):
    """Compare hypotheses. Each change is relative to the same input set."""
    yield "One specialist", estimate(inputs)
    if inputs["backup_ready"] > 30:
        yield "Backup ready 30 min earlier (one specialist)", estimate(
            {**inputs, "backup_ready": inputs["backup_ready"] - 30}
        )
    yield "Two specialists", estimate(inputs, parallel=True)
    for delay in (30, 45):
        yield f"Two specialists, identity delayed {delay} min", estimate(
            {**inputs, "identity_ready": inputs["identity_ready"] + delay}, parallel=True
        )


def load_inputs():
    return json.loads(Path(__file__).with_name("assumptions.json").read_text(encoding="utf-8"))


if __name__ == "__main__":
    assumptions = load_inputs()
    print("Illustration only | minutes from outage | positive margin means time spare")
    print(f"{'Staffing and timing':<49} {'Ready':>6} {'Margin':>7}")
    for label, (elapsed, margin) in scenarios(assumptions):
        print(f"{label:<49} {elapsed:>6} {margin:>+7}")
    print("Data loss remains unknown. No recovery point was observed.")
