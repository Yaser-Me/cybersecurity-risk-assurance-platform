# Research and source decisions

**Desk research on 12 December 2026 · Applicability and technical references revisited on 14 December · Human review pending**

The examples below informed the fictional setting. Each mapping describes the part of a question a reference can support. There is no claim of certification or verified organizational compliance.

## Why a maintenance handover?

| Public example | What the source supports | How it informed this project |
| --- | --- | --- |
| [Ashghal · Roads O&M framework, tender 325525](https://www.ashghal.gov.qa/en/Tenders/Pages/ViewTenderBreif.aspx?Status=Open&TenderId=325525) · project brief items 1–7 | Multiple contractors, work zones, performance-dependent extensions and the transfer of outsourced maintenance scope as contracts end. | Give a contractor two separately approved assignments. Reconcile the expiring package without disrupting work that continues under another authorization. |
| [Qatar University · Facilities and Maintenance Services SLA, SLA-FGS-01](https://www.qu.edu.qa/static_file/qu/offices%20and%20departments/Facilities%20and%20General%20Services/documents/SLAs/SLA-FGS-01%20Facilities%20and%20Maintenance%20Services.pdf#page=9) · stakeholders and service support | Outsourced delivery can occur and response expectations depend on priority. | Separate acknowledgement of a work request, restoration of dispatch and clearance of the maintenance backlog. A response time cannot be substituted for a recovery objective. |
| [QNB · Third Party Supplier Code of Conduct](https://www.qnb.com/sites/qnb/qnbqatar/document/en/enTPSCC#page=7) · sections 12, 16 and 17 | Supplier oversight can involve records, downstream providers, information handling and continuity. | Ask the supplier for source records and test what their summary can support. The bank's terms have no assumed authority over this firm. |

The pattern is transferable to outsourced operations. **Every identifier, work package, timing threshold and exception in the examples is invented.** None describes an event at a cited organization. Neither the frequency of such failures nor any legal deadline can be inferred from these sources.

## Primary reference register

| Key | Edition and location | Use and constraint |
| --- | --- | --- |
| N53 | [NIST SP 800-53 Rev. 5, updated record](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) · [PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) | The [September 2020 record](https://csrc.nist.gov/pubs/sp/800/53/r5/final) points to its December 2020 replacement. The updated record notes [Release 5.2.0](https://csrc.nist.gov/news/2025/nist-releases-revision-to-sp-800-53-controls). Pin the exact catalog used and retain control part IDs. |
| N53A | [SP 800-53A Rev. 5, January 2022](https://csrc.nist.gov/pubs/sp/800/53/a/r5/final) · [PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf) | Assessment objectives and methods. The release notice also identifies 5.2.0. The locators below were inspected in the base PDFs. Confirm the selected records against the pinned release before approval. |
| CSF | [CSF 2.0 Core, Appendix A](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) and [SP 1301](https://csrc.nist.gov/pubs/sp/1301/final) | Select relevant outcomes across Govern, Identify, Protect, Detect, Respond and Recover. Describe current evidence, desired state, priority, gap and owner. Avoid converting a control pass rate into a CSF rating. |
| ISO1 | [ISO/IEC 27001:2022, edition 3](https://www.iso.org/standard/27001) and [Amd 1:2024](https://www.iso.org/standard/88435.html) | Public metadata covers ISMS requirements and the climate-related amendment. Check applicability and the relevant requirements and Annex A references using an authorized copy. |
| ISO2 | [ISO/IEC 27002:2022, edition 3, corrected March 2022](https://www.iso.org/standard/75652.html) | Implementation guidance. Public metadata only. Both ISO sources remain blocked for clause verification. Do not distribute licensed text, infer equivalence or present selected rationales as a full Statement of Applicability. |
| QA1 | [Qatar NIA Standard V2.1, May 2023](https://ncsa.gov.qa/sites/default/files/2024-01/NCSA_CSGA_%20National_Information_Assurance_Standard_En_V2.1.pdf#page=17) · printed pp. 3, 11 and 35 | Review classification prerequisites, section 9.2 on continuity and section 6.3 on deviations. The [certification application](https://ncsa.gov.qa/en/pages/certification-nia-application) concerns a separate formal process. |
| QA2 | [National Data Classification Policy V3.0, IAP-NAT-DCLS](https://ncsa.gov.qa/sites/default/files/2024-01/NCSA_CSGA_%20National_Data_Classification_Policy_EN_V3.0.pdf#page=4) | Check entity scope, information types and confidentiality, integrity and availability attributes before selecting NIA controls. Record applicability as unresolved until reviewed. The three internal handling labels have no automatic conversion. |
| QA3 | [NIA Audit Work Program SOP V1.0](https://assurance.ncsa.gov.qa/sites/default/files/publications/2024/NCSA-NISCF-ACCR-AUD-NIA-SOP-AWP-V1.0%20%28NIA%20Audit%20Work%20Program%20Standard%20Operating%20Procedure%20-%20C0%20-%20Public%29_0.pdf#page=14) · SOP-AWP-BLD-03, pp. 14–15 | A useful quality test for the workpaper is whether a competent second person can tell which attributes to inspect, when and to what extent. This is guidance for accredited providers. Its use here is illustrative. |

Some NCSA links redirect to a dynamic portal. The relevant document passages were accessible in indexed official copies. If a deep link redirects, use [NCSA publications](https://www.ncsa.gov.qa/en/publications/general-publications) and search by the document title and version. Reconfirm applicability and edition before formal assessment. No external exception application or certification work is planned.

## Applicability decision · Contractor services

**Decision owner** · The fictional contract manager can set the handover terms. Compliance and the relevant authority would need to confirm any regulatory basis. The exercise does not establish that the provider falls within a particular regulated sector.

1. Check the legal entity and supervisory remit against [National Data Classification Policy V3.0, §2.2](https://assurance.ncsa.gov.qa/sites/default/files/publications/policy/2023/NCSA_CSGA_National_Data_Classification_Policy_EN_V3.0.pdf#page=9). Establish which sector regulator is involved. The customer’s location alone cannot settle this.
2. Obtain the actual contract, subcontracts, information inventory and approved classifications. Check [NIA V2.1, use of the standard and §6.3](https://assurance.ncsa.gov.qa/sites/default/files/publications/policy/2023/NCSA_CSGA_%20National_Information_Assurance_Standard_En_V2.1_1.pdf). A local handling label is insufficient to select a national baseline.
3. Evaluate three bases separately. The exercise can test the stated internal deadline now. Contractual obligations would require the actual schedules. Regulatory applicability and any formal deviation route remain unresolved. A duty manager's approval in the exercise would authorize only an internal exception within delegated powers.

**Consequence** · Report the verified scope of each simulated discrepancy. Do not describe a late event as a regulatory breach or a point-in-time check as full alignment. If new scope evidence arrives, record the source version, reviewer, decision date and which conclusions need reassessment.

## Mapping decisions to challenge

These are **candidates**, all without human sign-off. The strengths below describe limited alignment. The internal timing threshold is a scenario assumption.

| Objective | Candidate reference and role | Rationale and limit |
| --- | --- | --- |
| C17 / C18 | [N53 AC-2(l)](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf#page=46) and [N53A AC-02l.[01]–[02]](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf#page=53). | Partial. The roster joins test whether ending or changing a responsibility is reflected in the service record. The assignment cutoff comes from the fictional agreement. The evidence cannot establish the full personnel process. |
| W06 rights supplement | [N53 AC-3, Access Enforcement](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf#page=50). | Related. Compare two effective permissions with documented authority. This is a separate question from removal timing. It leaves other permissions, other users and the rest of the period untested. |
| C17 / C23 | [QA1 PS 12](https://assurance.ncsa.gov.qa/sites/default/files/publications/policy/2023/NCSA_CSGA_%20National_Information_Assurance_Standard_En_V2.1_1.pdf#page=16), personnel security. | Related. Contractor changes raise questions about initiation, assets and physical and logical access. The example covers only the logical assignment. It cannot establish HR initiation, equipment return or physical access status. |
| C57 / C58 | [QA1 TM 3–5](https://assurance.ncsa.gov.qa/sites/default/files/publications/policy/2023/NCSA_CSGA_%20National_Information_Assurance_Standard_En_V2.1_1.pdf#page=13) and [CSF GV.SC-10](https://csrc.nist.gov/projects/cybersecurity-framework/filters). | Related. Consider subcontractor obligations, reporting, oversight and exit planning separately. One supplier report cannot establish an entire monitoring cycle. |
| C18 | N53 PS-7(d) and N53A PS-07d, external personnel. | Partial. Inspect whom a supplier must notify and by when. A ticket close date alone proves neither the contract term nor delivery of a notice. |
| C55 | N53 CP-2 a(2), primary candidate. N53A CP-02a.02[01]–[03], procedure basis. | Partial. Compare the recovery objective, sequence and measure with the plan. The resource calculation is an extra project test. This does not cover all of CP-2. |
| C52 / C55 | QA1 BC 2, related. CSF RC.RP-02, related outcome. | Partial. Process recovery objectives inform the schedule. A plan can describe priorities without proving action during a recovery. A discussion cannot establish full BC 2 or RC.RP-02. |
| C50 | N53 CP-9 a and N53A CP-09a, limited to user-level information. | Partial. A recent copy at cutoff is useful but cannot establish that every scheduled interval ran. Check the period separately before making a frequency claim. |
| C51 | N53 CP-9(1) and [N53A CP-09(01)[02]](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53Ar5.pdf#page=246). | Partial. A sample integrity comparison leaves the testing frequency and media reliability outside the conclusion. |
| C54 | QA1 BC 8, potential primary subject to applicability. | Compare schedule and change triggers. Actual exercises need separate records. A calendar alone is insufficient. |
| C04 | QA1 section 6.3, contextual only. | A simulated internal exception has no standing as a formal NIA deviation. Do not use it as the verified primary reference. Keep this exception outside reviewed totals until a suitable basis is established. |

For a profile example, use RC.RP-02 with the current state “recovery execution unobserved” and the target “ordered recovery demonstrated within an approved dispatch window”. Link the exercise request and acceptance decision. Add ID.IM-02 only when a recorded exercise has actually informed improvement.

## Official templates and adaptations

| Source | Where to look | Adaptation |
| --- | --- | --- |
| [NIST IR 8286 Rev. 1](https://csrc.nist.gov/pubs/ir/8286/r1/final) | Supplemental risk register and risk detail schemas in XLSX/JSON. See [Figure 4, Table 1 and Appendix D](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8286r1.pdf). | Keep the register short. Put assumptions, alternatives, response burden and changed judgments in a linked detail record. |
| [NIST IR 8286D, updated](https://csrc.nist.gov/pubs/ir/8286/d/upd1/final) and [SP 800-34 Rev. 1](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final) | Business impact analysis guidance and supplemental BIA template (DOCX). | Start from the business process, link dependencies and record when disruption becomes unacceptable. Add shared staffing and a business acceptance step. |
| [NIST CSF profiles](https://www.nist.gov/cyberframework/profiles) | Organizational Profile workbook and [NIST example, slide 10](https://csrc.nist.gov/csrc/media/presentations/2025/developing-csf-2-0-organizational-profiles/3-developing_csf_2.0_org_profiles-eliot_quinn.pdf#page=10). | Show current and target side by side with priority and owner. Distinguish a proposed improvement from observed progress. |

The supplemental Office downloads returned HTTP 403 during direct retrieval. The links point to official landing pages. The working forms use published examples and project-specific decisions. The original Office files were neither inspected nor redistributed.
