# How to assess and report a claim

**Case study method · Independent review pending.** The thresholds and scoring rules below are internal design choices. Use the [scope](SCOPE.md) and [sources](RESEARCH.md) to determine what is applicable.

## How this works in practice

Start with the [contractor handover](../examples/handover/README.md). The **ticket** answers how much administrative work was marked complete. The **assignment** answers which obligation had to end. The **service confirmation** records when the direct assignment was removed. Only a separate permissions check can show what the worker could still access at a given time. Evidence received tomorrow may change what can be concluded tomorrow. Preserve today's review as it was. For the [dispatch decision](../examples/recovery/README.md), distinguish response to the request, the first usable transaction and clearance of the accumulated backlog.

## 1. Define the population before the test

1. Record the decision the owner needs, service, period, qualifying population, exclusions, evidence source, exact criterion, authority for each threshold and the intended conclusion. Freeze a version before examining outcomes.
2. Match the population total to a separate roster or source summary. Record extraction date, timezone, scope, duplicates and exclusions. Check the source is sufficiently complete for this question. A list of successful jobs alone omits missed jobs.
3. Use the full bounded population for the pilot where possible. For manual samples, document why a census is impractical, group by service or priority, include all material exceptions and specify the remaining selection before testing. Retain IDs, method, sample size and any seed. Report deliberate exception samples separately. Never extrapolate their rate.
4. Examine documents or records, interview a clearly identified simulation role or test an authorized offline artifact. An interview alone cannot prove operation. Compare each required attribute separately. Record conflicting evidence and request clarification.
5. Decide in advance which dimensions the question needs. For each, record the proposition, dated evidence, contradiction, remaining uncertainty and review status. An unobserved dimension stays unobserved.

| Dimension | Contractor example | Limit |
| --- | --- | --- |
| Design | Would the proposed exit procedure cover authorized scope, indirect rights and missed records? | A draft cannot establish adoption. |
| Implementation | R3 records the removal of one direct assignment. | One completed step cannot establish the resulting rights. |
| Operating effectiveness | At 18:50, R4 conflicts with the permitted scope in R2. R5 is consistent with R1. | This tests two read decisions for one person. Sustained performance and actual use remain unobserved. |

**Independent check** · Use the [dated scope and permission records](../examples/handover/rights.csv) to pair the same subject, work package, resource and action. Reconstruct the view available at the original cutoff before adding later submissions. A current permissions export alone cannot establish a past state.

| Status | Rule |
| --- | --- |
| `not_applicable` | An approved exclusion explains why the objective does not apply. Keep it visible outside the denominator. |
| `not_tested` | A required input is missing, stale, unreliable or out of scope and no sufficient conclusion is possible. Record the evidence request. |
| `fail` | Reliable evidence contradicts a mandatory condition. A verified exception to an all-items requirement is enough. Preserve other unknowns. |
| `partial` | A predefined multi-part rubric permits partial credit, some requirements are met and others demonstrably unmet. No mandatory failure or unresolved required part. |
| `pass` | All required attributes are supported for the stated population or sample. State the scope and period. |

Apply exclusion first. A demonstrated mandatory failure takes precedence over other unknowns. Otherwise unresolved required evidence blocks a conclusion. A missing file from an incomplete export is inconclusive. Absence from a reconciled authoritative population can be evidence of a missing required record. Record how completeness was established.

**Findings** · Every partial or failed assessment needs a finding that links criterion, observed condition, evidence, supported cause or “cause unknown”, business effect, risk and recommendation. A missing input normally creates an evidence request. Test the failure to retain a required record separately if justified. Do not invent a second finding to reach a count.

## 2. Decide what matters

Write each risk as an event affecting an asset, a service and an outcome. Give comparable scenarios a common planning horizon of 12 months. Treat these as ordinal judgments under stated assumptions. No empirical probabilities or currency estimates follow from the score.

| Level | Likelihood anchor for the scenario | Impact anchor, using the most material supported dimension |
| ---: | --- | --- |
| 1 | Exceptional combination with no routine exposure | Negligible rework within normal operations |
| 2 | Credible under an unusual change or dependency loss | Local delay absorbed by normal fallback |
| 3 | Plausible during an ordinary disruption or busy period | Missed internal target or material team rework within tolerance |
| 4 | Expected under recurring operating conditions | Missed external commitment, significant information impact or exhausted fallback |
| 5 | Persistent condition makes repeated occurrence expected | Intolerable disruption, severe information loss or credible severe safety consequence |

Assess confidentiality, integrity, availability, operational and safety consequences. Explain the governing impact and any uncertainty. Avoid adding correlated effects together. If the evidence cannot support a rating, record it as unrated and flag it for review. Escalate a severe consequence for owner review regardless of score.

**Prioritization** · Likelihood × impact gives 1–4 low, 5–9 moderate, 10–16 high, 17–25 critical. The attainable critical scores on this grid are 20 and 25. Use the bands for ordering only. For boundary cases, disclose what would move the rating by one level and whether the decision changes.

- **Inherent** assumes the relevant protections are absent. **Residual** considers only existing measures supported within the same evidence scope. Explain each change in likelihood or impact. A planned action belongs only in **target** risk.
- Compare at least two viable responses for material risks. Record effort, expected benefit, displaced work, uncertainty and the alternative if the preferred option is unavailable. Distinguish avoid, mitigate, transfer and accept. Identify remaining exposure after transfer.
- Every residual score of 10 or higher and every high-priority finding needs an action or a documented decision with an owner. Proposed review deadlines from triage are 7, 30, 60 and 90 calendar days for critical through low. These are fictional planning windows. Use the earlier business deadline where justified.
- An acceptance needs rationale, authority, interim measures, review date and expiry. Reopen expired decisions. Acceptance leaves residual risk visible. It is never a verified fix.

## 3. Verify a change

Freeze the original criterion, population and evidence. Link the corrective action to its implementation record. Require a new dated observation, comparable scope and an independently reviewed retest against the unchanged criterion. A changed criterion starts a new assessment version and requires an explained comparison. Keep failed attempts open. Reopen if later evidence contradicts closure. Count each verified original lab gap once.

For an independent recheck, have a reviewer select a blind set before sharing conclusions. Include lab and scenario work, critical findings where feasible, and a spread of positive, adverse and inconclusive cases. Where critical cases alone exceed ten, expand the sample or disclose exceptions. A second person sees the criterion and original evidence first. Record both initial decisions before comparison, the disagreement reason, adjudicator and final position. Routine sign-off is separate from reperformance.

## 4. Test business impact

For each service record the business outcome, owner, dependencies, minimum service level, operational, contractual, information and safety consequences at 4, 24 and 72 hours, and the earliest unacceptable threshold. Explain the assumptions behind MTPD (maximum tolerable disruption), RTO (time to restore the required outcome) and RPO (tolerable data loss expressed in time). An RPO exclusion needs justification.

Check RTO ≤ MTPD. If they are equal, challenge the absence of catch-up margin. Budget upstream waits and business validation inside the end-to-end target. Compare the critical path with shared staff and supplier capacity. A meeting can validate reasoning and identify actions. It cannot establish measured recovery.

## 5. Explain a change in judgment

Preserve the first position, source versions and cutoff. Quote the strongest contrary fact fairly. Acknowledge any correction, identify which decisions still stand, name the owner of the next action and explain what would permit closure. Show the difference between when an event happened and when the reviewer learned about it.

The [handover addendum](../examples/transfer/decision.md) applies this sequence to a supplier dispute. The [restore rehearsal](../examples/restore/README.md) separates a recorded technical observation from an assessment of business recovery. Both examples still require separate evidence and human review before any formal control conclusion.
