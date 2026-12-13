# The supplier corrected its report. Can we close?

**What-if exercise · No change to the [09:00 decision](README.md)**

This branch starts at 09:00 and addresses A08. It runs independently of the W06 permission supplement. Imagine two further submissions on 1 November 2026. The supplier supplies a corrected ticket link at 11:00. A service-owner confirmation arrives at 13:00. The intervention deadline is noon. All records are fictional. Times use UTC+03.

## Decision log

| Time | Information available | Analyst response |
| --- | --- | --- |
| 09:00 | Seven of eight due assignments have closed tickets. A06 is late and A08 has no confirmation. | Withhold sign-off on the claim that every assignment ended on time. Request the underlying records. |
| 11:00 | The supplier changes T08 from A03 to A08. The revised report now covers all eight assignments. | Retain both versions and request the source of the correction. A08 still lacks service confirmation. |
| 12:00 | The escalation time agreed for DEMO-A01 has arrived. The service confirmation remains outstanding. | Escalate A08 to the service owner. Ask for a bounded decision on the unresolved entitlement and the next check time. Do not report that continued access has been established. |
| 13:00 | Hypothetical E08 records removal at 17:59 on 31 October. Assuming acceptance of the record, seven removals were timely and A06 was late. | Update the owner. Resolve the missing-evidence question for A08 subject to review. Retain the noon escalation and the A06 exception. |

## What I would send at 13:00

> The revised report covers all eight West assignments. The service record received at 13:00 places A08 within the deadline. A06 remains 42 minutes late. Please amend the handover statement to record that exception and confirm who will investigate its cause by noon tomorrow. I recommend keeping the corrective action open until we can test the revised process.

## Which records can close?

| Record | Proposed disposition | What the reviewer still needs |
| --- | --- | --- |
| A08 evidence request | Ready for review | Evidence origin, assignment match, timestamp and authority of the custodian. |
| DEMO-A01 supplier reconciliation | Awaiting explanation | Original and revised reports, reason for T08's changed link, evidence review and escalation record. |
| DEMO-A02 timing review | Open | Reason for A06, response owner, agreed change and date. |
| DEMO-F01 underlying finding | Keep open | Implementation record and a separate, comparable post-change test. Preserve the original exception even after a successful future review. |

A decision approving continued maintenance under a documented exception would require its own delegated authority, conditions, owner and expiry. It would leave the historical timing fact unchanged. At noon the evidence was incomplete. A later submission cannot make that escalation unnecessary in hindsight.

## Reproduce and challenge

Run `python examples/handover/follow_up.py`. The [calculation](follow_up.py) applies the [hypothetical submissions](challenge.json) to in-memory copies. The revised ticket is assumed usable for arithmetic. Authenticity and release decisions remain human judgments.

Before opening the [tests](test_follow_up.py), predict the outcome if the A08 removal happened at 18:01 instead of 17:59. Explain separately what would change in the supplier report, the service result and the escalation log. The original [working rows](results.md) must stay intact.
