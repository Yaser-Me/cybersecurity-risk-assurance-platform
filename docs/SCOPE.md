# Service boundaries and evidence

**Fictional industrial and facilities maintenance provider · Independent study**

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
- Keep originals and identifying information outside the public tree. Release only reviewed derivatives and source locators. Avoid publishing licensed documents. No outside contact, publication, or representation of a certification engagement is part of this plan.

## Scope of the published work

| Question | Scope | Evidence ceiling |
| --- | --- | --- |
| C17 · Did ending assignments have timely removal records? | Eight due assignments on West, two review times. The later rights comparison covers two permissions for W06 only. | A recorded event and an effective permission are different observations. No activity is inferred. |
| H08 · Can the contract manager accept the open-order transfer? | Two six-row lists, a subsequent change history and a disputed receipt. | The lead's instruction is a simulation. No executed transfer or crew outcome is claimed. |
| C55 · Can the proposed dispatch sequence fit four hours? | One recovery path under two staffing assumptions. | Planning feasibility only. No observed service recovery. |
| C51 · Was a restored file set identical to the source? | One real local archive of two project briefs and their renderer, isolated from all enterprise systems. | A preliminary file-level exercise. No operating-effectiveness or lab assessment credit. |

## Attribution

Yaser provided the initial transfer judgment, the response to the supplier challenge and the final resource decision. Codex prepared the fictional evidence, asked the follow-up questions, edited the work sample and implemented the supporting calculations and tests. This attribution describes the available contributions. Independent human review and formal assessment of standards applicability remain outstanding. This portfolio makes no certification claim.
