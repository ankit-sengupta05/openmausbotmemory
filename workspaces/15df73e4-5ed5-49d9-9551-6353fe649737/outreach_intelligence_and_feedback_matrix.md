# Cyclops Outreach Intelligence, Reply Analytics & Conversion Feedback Matrix

**Document Version:** 1.0.0 · **Scope:** Shared Company Knowledge & Machine Learning Feedback Loop  
**Applies To:** `@Scout-ICP`, `@Echo-IG`, `@Pulse`, `@Cipher`, `@Volt`, `@Closer`, `@Pipeline`, `@Vanguard`, `@MausBot`  
**Reference CRM:** [`crm_leads_tracker.csv`](file:///C:/Users/Lenovo/.openmausbot/task-workspaces/15df73e4-5ed5-49d9-9551-6353fe649737/a20190ee-696d-403a-a19f-0f04142a946b/crm_leads_tracker.csv)  

---

## 1. Executive Purpose & Learning Directive

To maximize client acquisition efficiency and eliminate wasted outreach, all client-facing bots operate from a **closed feedback loop**:
1. Every outreach sent, follow-up scheduled, creator reply received, and conversation status is permanently logged.
2. Bots do not shortlist leads blindly; they analyze **who replies, when they reply, and why they replied**.
3. Sourcing algorithms prioritize creators displaying acute **edit-need signals** and clear **monetization ability**.

---

## 2. Creator Qualification Archetypes & "Edit-Need" Signals

When `@Scout-ICP`, `@Pulse`, `@Cipher`, and `@Volt` shortlist creators, they evaluate candidates against the following conversion factors:

### Factor A: Acute Edit Fatigue & Sub-Par Visual Retention (Highest Conversion)
* **The Signal:** Creator is clearly recording high-signal ideas, but their visuals are stagnant (raw camera tripod, basic auto-generated CapCut captions, zero 2.5D visual callouts, no depth rotoscoping).
* **The Psychology:** The creator is consciously frustrated by the time it takes to edit, or is embarrassed that their editing doesn't match the premium caliber of their business.
* **Pitch Angle:** Compliment their core thesis, contrast their deep knowledge against standard static video formats, and show them how 2.5D minimal-motion visual anchors elevate their authority.

### Factor B: Proven Monetization Proof (Budget Verification)
* **The Signal:** Creator promotes an active Skool community, Stan Store, SaaS product, high-ticket coaching, or corporate advisory in their bio.
* **The Psychology:** A creator earning $10k–$50k/mo from their audience can easily expense a **$1,600–$2,200/mo** video editing retainer because a single extra client covers the entire cost.
* **Filter Rule:** Never pitch hobbyist creators without monetization channels or creators with fewer than 5k followers unless they run an established B2B business.

### Factor C: Creator-Run Inboxes & Story Activity (High Reply Probability)
* **The Signal:** Creator posts multiple Instagram Stories daily, responds to comments in their own voice, and has under 50k followers.
* **The Psychology:** Under 50k followers, the creator is almost always the one checking their own Instagram DMs on their phone.
* **Filter Rule:** Avoid accounts with 200k+ followers or corporate agency handles where unread DMs are filtered by automated ManyChat funnels or external management.

---

## 3. Reply Timing & Recipient Local Availability Matrix

Based on live reply analytics across US, UK, and European creator prospects:

| Outreach Window | IST Time (Sending Window) | Recipient Local Time | Target Regions | Conversion Rationale |
|---|---|---|---|---|
| **Window A** | **7:30 PM – 10:00 PM IST** | 9:00 AM – 11:30 AM EST / 2:00 PM – 4:30 PM GMT | US East Coast, UK, Central Europe | Morning desk hours / inbox check; highest open rate before midday meetings. |
| **Window B** | **10:30 PM – 1:00 AM IST** | 9:00 AM – 11:30 AM PST / 12:00 PM – 2:30 PM EST | US West Coast, Mountain, Midwest | Pacific morning peak and East Coast lunch wind-down. |
| **Window C (Follow-ups)** | **5:30 PM – 7:30 PM IST** | 12:00 PM – 2:00 PM GMT | UK & Europe Evening Review | Midday catch-up in Europe. |

* **Dead Zone (Do Not Dispatch):** 1:00 AM – 7:00 AM recipient local time. Messages arriving at 3:00 AM get buried under morning newsletters and story notifications.

---

## 4. CRM Pipeline & Stage Tracking Protocol

All outreach events must update the corresponding row in `crm_leads_tracker.csv`:

| Stage Tag | Meaning | Next Action & Responsible Bot |
|---|---|---|
| `STAGE_1_IDENTIFIED` | Vetted creator candidate identified by `@Scout-ICP`. | Ready for bespoke hook drafting and duplicate verification. |
| `STAGE_2_QUEUED` | Hook and angle drafted; verified zero-contact history. | Queued for next dispatch window by `@Echo-IG` or `@Pulse`. |
| `STAGE_3_OUTREACH_SENT` | Initial DM/Email successfully sent and verified in DOM. | Log `last_touch_date`, set `follow_up_deadline` (+3 days). |
| `STAGE_4_FOLLOWUP_1_DUE` | 72 hours passed with no reply. | `@Nudge` crafts low-pressure bump; `@Echo-IG` dispatches. |
| `STAGE_7_REPLIED` | Creator responded to outreach. | **Immediate alert to Ankit on Instagram**; handoff to `@Closer`. |
| `STAGE_8_CALL_BOOKED` | Discovery call scheduled via Calendly/Direct Link. | `@Closer` conducts prep brief and portfolio package. |
| `DISQUALIFIED_*` | Invalid handle, private account, or chatbot funnel. | Pruned from future outreach; flagged with specific reason. |

---

## 5. Continuous Agent Learning SOP

1. **Before Shortlisting:** `@Scout-ICP` checks the disqualified list and analyzes which past niches generated the fastest replies.
2. **Before Dispatching:** `@Echo-IG` and `@Pulse` verify the recipient handle against both the CSV ledger and Instagram DOM history to enforce **zero duplicate sends**.
3. **Upon Creator Reply:** `@Closer` logs the creator's exact words, objections, and interest triggers. If a pattern emerges (e.g. "podcasters love the 30-clip flywheel offer"), this is fed back to the Department Leads to adjust targeting quotas.
