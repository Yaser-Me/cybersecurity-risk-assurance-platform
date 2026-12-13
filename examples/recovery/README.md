# Can dispatch recover within four hours?

**The current plan misses the target by 30 minutes.** Reserve a second qualified specialist for the one-hour drawing restore during a timed rehearsal. Test whether both restores can run together before committing to a permanent staffing change.

[One-page decision brief](../../output/pdf/dispatch-decision.pdf) · [Model inputs](assumptions.json) · [Calculation](model.py)

The maintenance coordinator needs to issue a valid work order against the current drawing. Starting the application is an intermediate step. The clock stops when the coordinator can confirm the correct revision, assign the job and retrieve the saved assignment.

The following times are planning estimates for a fictional service. The operations director still needs a timed rehearsal.

## What the next shift needs

| Assumption | Business reason | What would change it |
| --- | --- | --- |
| Four-hour recovery time objective (RTO) from disruption | Beyond four hours the next crew is expected to lose its planned dispatch slot. | The dispatch lead confirms a different cutoff or a workable alternate process. |
| Eight-hour maximum tolerable period of disruption (MTPD) | One lost shift is the assumed threshold for an unacceptable backlog. | A shorter critical commitment or a proven way to clear outstanding work. |
| Thirty-minute recovery point objective (RPO) | The coordinator can reconstruct at most one half-hour batch of assignments. | A reconciliation exercise demonstrates a different tolerance. |
| Both services require identity and a usable backup set | Both restores start after the slower prerequisite. A shared specialist serializes them. | A verified different dependency, a second qualified person, or a shared storage limit. |

The four hours between the recovery target and the assumed limit allow for clearing the backlog. Missing the recovery target alone does not establish an intolerable outage.

### Impact of a dispatch outage

The dispatch lead can record incoming requests on a temporary list. The list cannot establish the approved drawing revision. Work requiring that confirmation stays on hold. The following assumptions require challenge by the service owner.

| Elapsed disruption | Likely operational effect in this scenario | Decision point |
| --- | --- | --- |
| 4 hours | The next crew can lose its slot. The coordinator must reconcile the temporary list before releasing work. | Reassign the crew to already cleared work if available. |
| 8 hours | A full shift of requests could cross into the next shift. The dispatch lead considers that backlog unacceptable. | Escalate before the handover and allocate reconciliation capacity. |
| 24 hours | Multiple handovers increase the chance of duplicate assignments. Priority jobs could miss promised dates. | Reconfirm priorities and check the affected commitments before any notification. |
| 72 hours | Unscheduled work competes with planned maintenance. A restored application alone cannot clear the queue. | Agree a staged restart and obtain an owner for each deferred job. |

The estimate includes one validated transaction. It excludes time to clear the backlog. No contractual penalty, incident or safety impact has been established.

## Where the time goes

The [input file](assumptions.json) and [model](model.py) use elapsed minutes from disruption. Identity and backup preparation start together. Each duration includes its own handoff. The second specialist is assumed available at minute 90 without resource contention.

| Step | One specialist | Two specialists |
| --- | ---: | ---: |
| Identity ready / backup set ready | 90 / 60 | 90 / 60 |
| Work orders restored | 90–180 | 90–180 |
| Drawings restored | 180–240 | 90–150 |
| Coordinator validates dispatch | 240–270 | 180–210 |
| **Finish against minute 240** | **30 late** | **30 spare** |

One specialist needs `max(90, 60) + 90 + 60 + 30 = 270`. Parallel work needs `max(90, 60) + max(90, 60) + 30 = 210`. Changing restore order alone leaves the sequential total unchanged. Earlier backup readiness has no effect while identity takes longer.

**Staffing trade-off.** Both arrangements require 150 specialist-minutes of restore work. The second option needs two people at the same time for one hour. Ask what work that overlap would displace and whether the drawing specialist is already committed elsewhere. If the overlap is unavailable, test a lower-cost alternative first. Can a verified preparation step move earlier without depending on identity? The sequential plan must recover at least 30 minutes to meet the target.

**Decision threshold.** If both prerequisites are ready by minute 120, the parallel schedule can fit. A 45-minute identity delay moves readiness to minute 135 and dispatch to 255. A shared resource that adds more than 30 minutes also defeats the proposal. The director should first ask whether the specialist and independent capacity are actually available. No staffing price or financial saving has been assumed.

## What a rehearsal needs to prove

| Question | What this example supports | Still needed |
| --- | --- | --- |
| Does the plan fit the stated window? | Under one-person staffing the planned sequence exceeds it by 30 minutes. | Owner-confirmed assumptions, schedule and dependencies. |
| Did dispatch recover in time? | Unknown. The figures are modeled. | Timed start, prerequisite handoffs, both restores and business acceptance, all on the same clock. |
| Would data loss be tolerable? | Unknown even if dispatch returns at minute 210. | Compare disruption time with the latest consistent recovered records for orders and drawings. Reconcile intervening changes and verify revision alignment. |

## Next decision for the operations director

**Scope** · [C55](../../docs/SCOPE.md) covers plan feasibility. The [mapping note](../../docs/RESEARCH.md) explains its limited relationship to published requirements. The scope is one dispatch path through [S1, S2, S3 and S5](../../docs/SCOPE.md). Simulated monitoring S4 is independent here. If live telemetry is needed for dispatch, reopen scope and recalculate.

**Risk hypothesis** · When recovery tasks compete for the same specialist, dispatch can miss a crew slot even though each application has an individually acceptable estimate. Both schedules require 150 minutes of specialist work. The cost to investigate is what the second specialist would have to postpone during the hour of overlap. Neither likelihood nor cost has been established.

**Proposed action** · Within five working days of a simulated decision, the continuity lead should obtain a staffing commitment and schedule the rehearsal. The dispatch owner should define the acceptable final transaction and reconcile data age. An independent reviewer should compare each timestamp with the agreed start and end points. The assignment remains proposed.

**Decision after rehearsal** · If elapsed time is at most 240 minutes, the records are consistent and loss is at most 30 minutes, report what that run demonstrated. If any condition is unknown, request the missing record. If capacity or timings break the model, compare a revised schedule with a documented temporary exception. A tabletop can challenge the assumptions. Only an observed exercise can supply actual timings. Neither proves sustained performance.

Run `python examples/recovery/model.py` from the repository root to compare all five schedules. A modeled difference of one hour is a staffing hypothesis. No recovery time or saving has been measured.
