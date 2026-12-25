# Dec 4, 2026 YouTube sprint — read-only dedup and Sent audit

**Audit date:** Dec 4, 2026 (IST)  
**Outcome:** 67 current candidate rows reviewed; no CRM data changed and no messages sent.

## Counts

- Four candidate files contain **67 rows** and **64 distinct normalized handles**. Three creator identities are listed in two lanes each (6 rows affected).
- Master CRM: **196 rows**. Authorized dedupe reference: **144 rows**.
- Exact identifier matches in the master CRM: **10 candidates / 10 lead IDs**. The reference matches **9** candidate rows; **Rob Berger** is a master-only match.
- Source rows marked QUALIFIED: **9 with no exact identifier match in the master CRM** (Cipher 3, Volt 2, Forge 4).
- Captured public email keys: **13 candidate rows / 13 unique addresses**; exact Gmail Sent recipient searches: **0 results**.
- Gmail handle searches: **64 distinct exact handles**; **1 possible handle-correlated Sent record** (Graham Stephan), **63 with no handle-query result**.
- Gmail Sent listing returned **79 messages over 2 pages**; its first-page result estimate was **201** and the second page returned no continuation token. Treat total listing coverage as uncertain.

## Source status and exact CRM match counts

| Source lane | Candidate rows | Status counts from source | Master CRM matches | Reference matches |
|---|---:|---|---:|---:|
| Scout business education | 20 | EXCLUDED 16; INCOMPLETE 4 | 0 | 0 |
| Cipher finance-realestate | 20 | QUALIFIED 3; INCOMPLETE 5; EXCLUDED 2; DUPLICATE 10 | 10 | 9 |
| Volt AI-SaaS-tech | 22 | QUALIFIED 2; INCOMPLETE 19; EXCLUDED 1 | 0 | 0 |
| Forge coaches-entrepreneurs | 5 | QUALIFIED 4; INCOMPLETE 1 | 0 | 0 |

Matches use exact handle, channel ID, channel URL, or extracted email values found in any CRM field. Candidate names were never used as unique identifiers.

## Exact CRM matches

| Handle key | Candidate | Master CRM evidence | Dedupe reference evidence |
|---|---|---|---|
| @kenmcelroyofficial | Ken McElroy | LEAD-CIPHER-143: email=info@kenmcelroy.com [email_address]; handle=@kenmcelroyofficial [email_body]; handle=@kenmcelroyofficial [email_subject]; handle=@kenmcelroyofficial [handle] | LEAD-CIPHER-143: email=info@kenmcelroy.com [email_address]; handle=@kenmcelroyofficial [email_body]; handle=@kenmcelroyofficial [email_subject]; handle=@kenmcelroyofficial [handle] |
| @enesyilmazerla | Enes Yilmazer | LEAD-CIPHER-120: email=enes@enesyilmazer.com [email_address]; handle=@enesyilmazerla [email_body]; handle=@enesyilmazerla [email_subject]; handle=@enesyilmazerla [handle] | LEAD-CIPHER-120: email=enes@enesyilmazer.com [email_address]; handle=@enesyilmazerla [email_body]; handle=@enesyilmazerla [email_subject]; handle=@enesyilmazerla [handle] |
| @commercialpropertyadvisors | Commercial Property Advisors | LEAD-CIPHER-141: email=info@commercialpropertyadvisors.com [email_address]; handle=@commercialpropertyadvisors [email_body]; handle=@commercialpropertyadvisors [email_subject]; handle=@commercialpropertyadvisors [handle] | LEAD-CIPHER-141: email=info@commercialpropertyadvisors.com [email_address]; handle=@commercialpropertyadvisors [email_body]; handle=@commercialpropertyadvisors [email_subject]; handle=@commercialpropertyadvisors [handle] |
| @ryanserhant | Ryan Serhant | LEAD-2026-032: handle=@ryanserhant [handle] | LEAD-2026-032: handle=@ryanserhant [handle] |
| @theluxuryhomeshow | The Luxury Home Show | LEAD-CIPHER-125: email=hello@theluxuryhomeshow.com [email_address]; handle=@theluxuryhomeshow [email_body]; handle=@theluxuryhomeshow [email_subject]; handle=@theluxuryhomeshow [handle] | LEAD-CIPHER-125: email=hello@theluxuryhomeshow.com [email_address]; handle=@theluxuryhomeshow [email_subject]; handle=@theluxuryhomeshow [handle] |
| @pacemorby | Pace Morby | LEAD-CIPHER-144: email=deals@pacemorby.com [email_address]; handle=@pacemorby [email_subject]; handle=@pacemorby [handle] | LEAD-CIPHER-144: email=deals@pacemorby.com [email_address]; handle=@pacemorby [email_body]; handle=@pacemorby [email_subject]; handle=@pacemorby [handle] |
| @tylercauble | Tyler Cauble | LEAD-CIPHER-117: handle=@tylercauble [email_body]; handle=@tylercauble [email_subject]; handle=@tylercauble [handle] | LEAD-CIPHER-117: handle=@tylercauble [email_body]; handle=@tylercauble [email_subject]; handle=@tylercauble [handle] |
| @jademillsestates | Jade Mills Estates | LEAD-CIPHER-131: email=homes@jademills.com [email_address]; handle=@jademillsestates [email_body]; handle=@jademillsestates [email_subject]; handle=@jademillsestates [handle] | LEAD-CIPHER-131: email=homes@jademills.com [email_address]; handle=@jademillsestates [email_body]; handle=@jademillsestates [email_subject]; handle=@jademillsestates [handle] |
| @robberger_invest | Rob Berger | LEAD-SCOUT-092: handle=@robberger_invest [handle] | — |
| @sweatystartup | Sweaty Startup | LEAD-PULSE-112: email=nick@sweatystartup.com [email_address]; handle=@sweatystartup [email_body]; handle=@sweatystartup [email_subject]; handle=@sweatystartup [handle] | LEAD-PULSE-112: email=nick@sweatystartup.com [email_address]; handle=@sweatystartup [email_body]; handle=@sweatystartup [email_subject]; handle=@sweatystartup [handle] |

Exact evidence includes CRM lead ID, matching key, and field(s). The reference omits the master CRM match for @robberger_invest (LEAD-SCOUT-092); refresh the reference before relying on it as a complete duplicate gate.

## Cross-lane overlaps

| Candidate | Exact shared handle | Source rows | Shared channel ID |
|---|---|---|---|
| Modern MBA | @ModernMBA | Scout business education (EXCLUDED); Volt AI-SaaS-tech (INCOMPLETE) | UCbzVRTkX3bzNZuBd9In4XyA |
| ColdFusion | @ColdFusion | Scout business education (EXCLUDED); Volt AI-SaaS-tech (INCOMPLETE) | UC4QZ_LsYcvcq7qOsOhpAX4A |
| Ali Abdaal | @AliAbdaal | Volt AI-SaaS-tech (INCOMPLETE); Forge coaches-entrepreneurs (INCOMPLETE) | UCoOae5nYA7VqaXzerajD0lg |

## Gmail Sent findings

One potential prior outreach was returned for the exact query **in:sent "@GrahamStephan"** and confirmed with the full sent-message record:

- **Recipient:** graham@grahamstephan.com
- **Subject:** Quick video teardown for Graham (+ free sample edit)
- **Date:** 2026-11-19 12:48:59 UTC (**2026-11-19 18:18:59 IST**)
- **Thread ID:** 1a1f3da66f399fd5
- **Message ID:** 1a1f3da66f399fd5
- **Match basis:** the literal handle token `grahamstephan` appears in the recipient domain, and the email body addresses “Graham” about finance content. The candidate source file did not list this address; treat the linkage as likely, not independently verified. Hold this candidate from new outreach pending identity confirmation.

All 13 captured public email addresses were searched as exact Gmail Sent recipients and returned no messages. The other 63 distinct handles returned no Gmail Sent handle-query matches.

## Proposed sync plan only — not applied

1. Keep the **10 exact master CRM matches** attached to their existing lead IDs; do not create new records for them. Reconcile @robberger_invest against the newer master CRM because the reference snapshot does not include its lead.
2. Resolve the **3 cross-lane overlaps** before staging: propose Modern MBA → Scout business education, ColdFusion → Volt AI-SaaS-tech, and Ali Abdaal → Forge coaches-entrepreneurs. Each is currently excluded or incomplete in the source lists, so hold until eligibility is re-established.
3. Stage the **9 source-qualified, master-CRM-unmatched rows** for review under their originating lane owner: Cipher 3, Volt 2, Forge 4. Track B is a tentative mapping inferred from this YouTube long-form sprint; confirm service track during review.
4. Mark the Graham Stephan row for sent-history reconciliation before any outreach because of the possible existing email record.

## Coverage and limits

- Inputs: `scout_business_education.csv` (20 rows), `cipher_finance_realestate.csv` (20), `volt_ai_saas_tech.csv` (22), `forge_coaches_entrepreneurs.csv` (5), `crm_leads_tracker.csv` (196), and `crm_leads_tracker_dedupe_reference.csv` (144).
- The master CRM file was last modified Nov 26, 2026; the reference was last modified Nov 22, 2026. They are snapshots from different dates, and the reference has 52 fewer rows.
- CRM scan covered all columns and exact identifier values only; no name-only match was accepted. Source handles, channel IDs/URLs, and emails were normalized only for casing/trailing slash where applicable.
- Gmail was checked in the connected personal account. Exact searches covered all 64 source handles and 13 captured email addresses. The Sent list returned 79 message records, despite a first-page estimate of 201; no continuation token was returned after page 2. For candidates without a captured email, absence of a handle hit cannot rule out mail sent to an unlisted address or a different alias.
- The 79-message listing exposed previews, not every full body. The one potential Graham Stephan hit was opened in full. No other matching message was surfaced by the exact handle or public-email searches.
- Source qualification labels and public contact fields were read as supplied; they were not re-verified on the web.

## Candidate-level evidence

See the companion CSV for all 67 candidates, source status, handle/channel/email keys, exact CRM evidence by ledger, lane overlap, Gmail Sent status, and any recipient/subject/date/thread/message identifiers.
