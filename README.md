# Industrial cybersecurity assurance

**Independent case study by Yaser** · A fictional maintenance firm needs to transfer priority jobs and end contractor access without interrupting dispatch.

## My handover decision

**Hold sign-off and call the crew first.** Both suppliers listed six jobs. I withdrew my concern about order 812 when the job history showed that 851 replaced it. A seventh job reopened a minute after the incoming team acknowledged the list. I found no receipt for that change.

I recommended declining a four-hour access request that allowed edits across both work packages. With a crew reportedly following the old list, I withdrew the 06:42 report deadline so the supervisor could call them first.

[One-page brief](output/pdf/transfer-addendum.pdf) · [What changed and why](examples/transfer/decision.md)

## Two case studies

**[Contractor access](output/pdf/handover-decision.pdf)** · Eight closed tickets covered **seven of eight** assignments. One role was removed 42 minutes late. Eight minutes later, a [permissions check](examples/handover/README.md) showed the worker could still read drawings. Investigate that access while preserving separately approved work.

**[Dispatch recovery](output/pdf/dispatch-decision.pdf)** · One specialist would miss the four-hour target by **30 minutes**. A second specialist for one hour brings [modeled recovery](examples/recovery/README.md) to 3 h 30 min. Test that overlap before committing to permanent staffing.

## Reproduce the results

Run `python -B tools/verify.py` from the repository root with Python 3.10+. It runs 39 tests offline, reproduces the [assignment results](examples/handover/results.md) and checks the [restore evidence](examples/restore/README.md).

Three real project files matched after a local restore. The business records and recovery times are simulated. Independent human review is pending.

[Scope and contributions](docs/SCOPE.md) · [Method](docs/METHOD.md) · [Sources](docs/RESEARCH.md) · [Milestones](https://github.com/Yaser-Me/cybersecurity-risk-assurance-platform/milestones)
