# Industrial cybersecurity risk and assurance

A fictional maintenance provider is changing contractors. Can it sign off on outgoing access and still dispatch the next shift if its systems go down?

| Decision brief | What the evidence shows | Recommendation |
| --- | --- | --- |
| [Contractor access](output/pdf/handover-decision.pdf) | Eight closed tickets covered **seven of eight** assignments. One removal event was 42 minutes late. | Hold sign-off. [Check effective permissions](examples/handover/README.md) separately. |
| [Dispatch recovery](output/pdf/dispatch-decision.pdf) | A shared specialist pushed modeled recovery to **4 h 30 min** against a four-hour target. | Rehearse a one-hour staffing overlap. [The model](examples/recovery/README.md) estimates 3 h 30 min. |

## My role in the supplier dispute

[Read the one-page addendum](output/pdf/transfer-addendum.pdf) or [follow the evidence](examples/transfer/decision.md). I withdrew the concern about order 812 when the supplier’s explanation was confirmed. I kept sign-off on hold because receipt of order 817 was still unconfirmed. I also declined the shared-access request and put the crew call ahead of the report.

## Reproduce the work

Run `python -B tools/verify.py` from the project root with Python 3.10+. The checks work offline. [Trace the eight assignments](examples/handover/results.md) or [replay a local file-integrity check](examples/restore/README.md).

[Scope and contributions](docs/SCOPE.md) · [Assessment method](docs/METHOD.md) · [Reference limits](docs/RESEARCH.md) · [Milestones](https://github.com/Yaser-Me/cybersecurity-risk-assurance-platform/milestones)

Independent case study using synthetic service records and an actual local file rehearsal. Independent human review is pending.
