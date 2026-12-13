# Contractor access at handover

**Hold sign-off on the supplier’s access report.** Eight closed tickets covered seven assignments. One removal was 42 minutes late and one was unconfirmed. A later check found that one worker still had permission to read West drawings. Investigate that permission without disrupting separately approved work on East.

[Decision brief](../../output/pdf/handover-decision.pdf) · [Reconciliation by assignment](results.md) · [Reproduce the calculation](reconcile.py)

The records are fictional. The 09:00 brief covers removal timing. The 09:30 update compares two permissions for one worker. No record shows that the worker opened a drawing.

## What the supplier reported

The outgoing supplier closed all eight exit tickets. Procurement needs to know whether every West assignment ended on time. A technician can work on both West and East, with different permissions and end dates.

**[Draft procedure HR-01](procedure.md)** · For each West assignment due on 31 October 2026 at 18:00 UTC+03, compare the removal event with the approved deadline. A previously approved extension changes when that assignment is due.

| Record | Role in the test | Reliability limit |
| --- | --- | --- |
| [Scope](scope.json) | Fixes the package, population total, cutoff and two review times. | The total is a simulated control total. A real review needs independent confirmation. |
| [Contract assignment roster](assignments.csv) | Establishes what should end. Exclude A09 with approved extension EX01 and A10 on East. | The approval is assumed valid. In a real review inspect delegation and original approval. |
| [Supplier tickets](tickets.csv) | Compare closed tickets with distinct assignment IDs. | T03 and T08 both refer to A03. No ticket refers to A08. |
| [Service-owner confirmations](confirmations.csv) | Compare removal time with the deadline. Use only records received by each review. | The supplied history says nothing about unrecorded events or later reinstatement. |

**Population** · Review all 10 roster rows. Eight West assignments are due. Assignments are the unit of analysis because W06 has different responsibilities under A06 and A10. A person-level join would conflate them. Convert the UTC record to local time before comparing it with the deadline.

## What changed between reviews

| Decision time, UTC+03 | On time | Late | Unknown | Management implication |
| --- | ---: | ---: | ---: | --- |
| 31 Oct, 20:00 | 5 | 1 | 2 | Request confirmations for A07 and A08. Challenge T06. |
| 1 Nov, 09:00 | 6 | 1 | 1 | E07 arrived at 20:34 and shows removal at 17:57. Retain A06 and A08 for follow-up. |

A05 meets the deadline exactly. A06 was marked closed at 17:58, but E06 records removal at 18:42. The delay is 42 minutes. A08 remains **unknown**. A missing record cannot establish continued access. The late arrival of E07 corrects the available evidence. It does not represent remediation.

## The supplier disputes continued access

**1 November, 09:30 UTC+03.** The supplier provided a record of direct role removal at 18:42 and disputed any exposure after that time. The service owner provided a snapshot of effective permissions at 18:50. The [five additional records](rights.csv) arrived after the [09:00 report](results.md).

| Question | Evidence and comparison | Bounded conclusion |
| --- | --- | --- |
| Was there authority to read West drawings? | R2 ends that authority at 18:00. R1 covers East job records only. | No West extension is shown in the supplied authority schedule. |
| Was the direct assignment removed? | R3 agrees with E06 at 18:42. | Accept this part of the supplier's response. The timing exception remains. |
| What could the subject read at 18:50? | R4 shows West drawing read allowed. R5 shows East job read allowed. Match subject, package, resource and permission separately. | One of the two permissions conflicts with authority. The other is supported. |
| Why, for how long, and was it used? | No complete historical permissions timeline or usage evidence. | Unresolved. The return cannot identify the cause, continuous exposure, actual use or today's state. |

**Response to the supplier** · We accept the direct removal record. At 18:50 the service still reported West drawing read for W06. Please reconcile that specific permission with the approved scope and provide any contrary service record for the same instant. East work has separate authority.

**Action for the identity and drawing owners** · Obtain a current service-owner return immediately. Escalate the unsupported permission for a scoped decision while preserving separately authorized work. Verify both rights after any change and review the next comparable transfer. Retain A08 as an unrelated open request. A successful current check cannot rewrite the earlier exception.

**Reperform by hand** · Start with the two permissions R1–R2, then compare R4–R5. Check the receipt cutoffs before looking at R3. If either grant schedule or effective return is incomplete, leave the affected permission unknown. The report assumes both sources are authoritative for these two read decisions only. No result is extrapolated to the other workers.

## From observation to action

| Reference | Working conclusion |
| --- | --- |
| DEMO-C17 | A06 missed the deadline. The draft procedure describes the design. R3 confirms the direct removal. R4 shows that permission remained at 18:50. A [formal assessment](../../docs/SCOPE.md) would require separate, authorized evidence. |
| DEMO-F01 | Two tickets referred to the same assignment. A08 had no ticket. The cause of the A06 delay is unknown. |
| DEMO-R01 | A drawing entitlement outlasting the assignment could expose client records or create uncertainty over who may handle revisions. An illustrative rating of 3 × 4 = 12 assumes recurring handovers and material client impact. No misuse or loss was observed. |
| DEMO-D01 | Propose mitigation. Keep inherent and residual scores at 12 pending reliable evidence of a reduction. If the transfer is exceptional, likelihood 2 gives 8. The unresolved handover still needs a decision. |
| DEMO-A01 | Contract administrator to reconcile A03 and A08 with the supplier by 1 Nov at noon. Obtain the missing record or escalate the uncertainty to the service owner at the deadline. |
| DEMO-A02 | Identity owner to explain A06 and propose a roster-based exception review before the next transition. Confirm the treatment owner and due date by 2 Nov at noon. |

Dates and roles are scenario inputs. All proposed actions are open. No action has been implemented, accepted or independently verified.

### Options for the contract owner

| Response | Resource demand and trade-off | When to choose it |
| --- | --- | --- |
| Reconcile the full roster before each transfer and track exceptions through the deadline. | Review every due assignment and compare it with two sources. For this handover the minimum is 8 × 2 = 16 source comparisons, plus investigation. This uses time otherwise spent preparing the incoming package. | Preferred for this small population. A check before expiry gives the owner time to act. Check again at the deadline. |
| Require a supplier exception file and have the service owner reconcile it to the roster and confirmations independently. | Set up a standard return format, resolve mismatches and keep the full independent comparison. Reduces repetitive supplier correspondence only if the file is reliable. | Consider for frequent transfers after a parallel trial shows the same exceptions and a manageable review burden. |

For either option, retain the deadline check. An exception file alone could omit A08. The illustrative 12-month rating uses [the project scale](../../docs/METHOD.md). If a future test supports lowering likelihood from 3 to 2, the proposed target would be 8 at impact 4. The potential effect on restricted drawings remains the same. No reduction is booked today.

**Challenge from procurement** · “The vendor met its ticket target. Why hold the report?” The count is accurate for tickets. It cannot answer the different question of whether each ending assignment has a timely confirmation. Accept the ticket figure for its stated scope and return the unsupported assertion to the supplier.

**Verification plan** · For the next comparable handover, obtain the frozen roster, approved changes, ticket export, dated confirmations and complete scoped effective-rights history. A second reviewer repeats the join and timestamps without the first conclusion. Require evidence for every due assignment and explanations for repeated ticket links. If an event is late, keep the exception visible and require a treatment decision. Where evidence is missing, keep verification pending. A new result never erases A06.

**If the supplier corrects the report** · The [follow-up exercise](follow-up.md) introduces two hypothetical submissions after the second review. Decide which item could close and which still needs a retest.

## Reperform the analysis

From the project root, run `python examples/handover/reconcile.py --check`. Remove the flag to print the two snapshots. For manual review, match the assignment IDs first, then compare time offsets, then read the [published rows](results.md). An extended assignment must have a later follow-up outside this frozen population.

The calculation assumes one frozen roster, one initial ticket submission and at most one authoritative confirmation per assignment. It rejects conflicting confirmations, unknown links and inconsistent scope. Later evidence changes the conclusion available at that review only. The [research notes](../../docs/RESEARCH.md) explain the related control references.
