---
name: instagram-dm-outreach
description: Automated rate-limited Instagram DM outreach procedure for shortlisted creator prospects.
---

# Instagram DM Outreach Protocol

### Purpose
To execute personalized, professional, and rate-safe Instagram Direct Message outreach to verified shortlisted creators using the active Instagram session.

### Execution Standards & Rate Limits
1. **Pacing:** Maximum 10-15 DMs per calendar day to protect account reputation.
2. **Intervals:** 60 to 120 seconds randomized delay between each message.
3. **Deduplication:** Always inspect the thread history before typing. If an active thread or prior pitch exists, abort and log status.
4. **Content Quality:**
   - Address creator by first name.
   - Reference their specific niche and exact recent video/framework.
   - Offer the zero-friction, free 30-45s sample edit upfront.
   - Include clear portfolio link (editorcyclops.vercel.app).
5. **Tracking:** Immediately log handle, timestamp, and status to `outreach_execution_tracker.json`.
