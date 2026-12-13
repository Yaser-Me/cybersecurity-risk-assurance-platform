# Scope and contributions

**Independent study of a fictional industrial maintenance provider**

Yaser made the [work-order handover recommendation](../examples/transfer/decision.md). He challenged the matching totals, revised his view when the supplier produced new evidence and changed the reporting deadline when the same supervisor had two urgent tasks. Codex created the scenario and challenges, edited the briefs and implemented the calculations and tests. Independent human review is pending.

## Business context

The firm runs maintenance services under a multi-year framework. One subcontractor is handing the West work package to another. A technician may continue work on East, so the contract owner needs evidence at assignment level. Dispatch still needs valid work orders and the current drawings throughout the change.

The [first decision](../examples/handover/README.md) concerns the outgoing contractor’s access report. The [second decision](../examples/recovery/README.md) concerns staffing if dispatch is disrupted. An access finding does not establish the cause of an outage. The cases share a service context. The [open-order dispute](../examples/transfer/decision.md) is a separate shift exercise with its own dates, records and decision owner.

The setting draws on [public contracting and service examples in Qatar](RESEARCH.md). All entities, package names and deadlines are fictional. Service response times, contract obligations and internal recovery objectives require separate approvals.

## Service map

Arrows indicate what must be available for the next step **in this disruption scenario**. Recovery order differs from normal service consumption. S5 can prepare a backup set independently of S1 under the scenario assumptions. S4 is a simulated reporting service with its own fallback. No industrial process is controlled or observed.

```mermaid
flowchart LR
    I["S1 · Identity"] --> W["S2 · Work orders"]
    I --> D["S3 · Drawing control"]
    B["S5 · Backup and recovery"] --> W
    B --> D
    W --> X["Dispatch accepted"]
    D --> X
    I --> M["S4 · Monitoring reports"]
    B --> M
```

| ID | Service and accountable role | Minimum business outcome | What to challenge in the BIA |
| --- | --- | --- | --- |
| S1 | Identity · Identity lead | Authorized personnel can use the required applications. | Can both recovery teams start without waiting on the same person? |
| S2 | Work orders · Dispatch lead | A coordinator assigns a job and retrieves it. | Which shift cutoff matters and how fast can a backlog clear? |
| S3 | Drawing control · Engineering lead | The approved revision for that job can be retrieved. | How would a revision conflict be recognized before release? |
| S4 | Monitoring reports · Operations lead | Simulated status summaries reach the duty coordinator. | When does the manual reporting fallback cease to be usable? |
| S5 | Backup and recovery · Continuity lead | A consistent recovery set is available to the restore team. | Is the set usable, how old is it, and can two jobs use it together? |

The [20-asset inventory](../planning/assets.csv) is a draft scenario. Each asset has one primary service for counting. Record additional dependencies separately. Critical means loss stops the minimum business outcome without a demonstrated fallback. High means a time-limited alternative exists. Moderate means work can wait through the scenario shift. Internal, confidential and restricted are fictional handling labels in increasing order of sensitivity. They carry no national classification determination.

## Evidence boundary

- The enterprise, people in business roles, policies and operating records are fictional. Mark them `synthetic_scenario`. A simulated interview can explain a process. It cannot establish how a real organization operates.
- Only sanitized, already collected records from an authorized isolated lab qualify as `lab_observation`. Document permission, scope, period and exclusions separately. A lab can illustrate a mechanism. Its results do not transfer to the fictional business or any external environment.
- S4 uses scenario documents and discussion only. No discovery, production access, active testing of external systems, handling of credentials or interaction with industrial equipment is in scope.
- The public files include fictional records, a bounded file comparison and its reproduction steps. Private working files and licensed text are excluded. No client engagement, supplier contact, regulatory finding or certification is claimed.

## Scope of the published work

| Question | Scope | What the evidence supports |
| --- | --- | --- |
| C17 · Did ending assignments have timely removal records? | Eight due assignments on West, two review times. The later rights comparison covers two permissions for W06 only. | A recorded event and an effective permission are different observations. No activity is inferred. |
| H08 · Can the contract manager accept the open-order transfer? | Two six-row lists, a subsequent change history and a disputed receipt. | The lead's instruction is a simulation. No executed transfer or crew outcome is claimed. |
| C55 · Can the proposed dispatch sequence fit four hours? | One recovery path under two staffing assumptions. | Planning feasibility only. No observed service recovery. |
| C51 · Was a restored file set identical to the source? | One real local archive of two project briefs and their renderer, isolated from all enterprise systems. | One file-level observation. Sustained operation and recovery of a business service remain untested. |

The [source notes](RESEARCH.md) distinguish possible control references from requirements that actually apply. Applicability remains subject to human review.
