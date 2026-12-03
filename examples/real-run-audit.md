# Sample run for `ga4-audit`

Codex ran skill version 1.1.0 on December 1, 2026 using the included CSVs.

> Can I trust my GA4 reports? This shop counts purchases as sales. Stripe and PayPal handle checkout.

**Inputs.** [`traffic-acquisition-daily-8w.csv`](data/traffic-acquisition-daily-8w.csv), [`source-medium-weekly-8w.csv`](data/source-medium-weekly-8w.csv), [`landing-pages-28d-vs-prev.csv`](data/landing-pages-28d-vs-prev.csv), [`events-28d.csv`](data/events-28d.csv)

Of the €46,998.51 reported from October 26 to November 22, GA4 credited €5,860.93 (12.5%) to Stripe and PayPal referrals. It also recorded zero key events on two days when sessions held steady. Fix payment attribution and check the tags first. Then fix the newsletter links and review what counts as a key event.

| Finding | Evidence | What to fix |
|---|---|---|
| Payment referrals | Stripe logged 160 sessions and €4,230.58. PayPal logged 56 sessions and €1,630.35. The thank-you page also appears as a landing page for 216 sessions. | In the web stream's tag settings, check **List unwanted referrals** for both domains. The exports do not identify which channels originally brought those customers. Count the affected revenue once. |
| Possible tracking break | November 12 recorded 1,287 sessions vs a prior 7-day median of 1,258. November 13 recorded 1,238 vs 1,259. Both recorded 0 key events vs a median of 85. | Check tag and consent changes and run a test purchase with DebugView. The gap to comparable weekdays was about €3,780 in reported revenue. |
| Newsletter in Unassigned | Unassigned rose from 319 of 38,803 sessions (0.8%) to 1,435 of 35,696 (4.0%). `klaviyo / newsletter` accounts for 1,114 sessions, first seen the week of November 2. | Use `utm_medium=email` in the email tool. The current share is below the 5% rule of thumb, and the increase has a clear source. |
| Key events include more than purchases | 2,453 key events / 698 `purchase` events = 3.51. The report also shows 245 `Purchase` events. | Use `ga4-key-events-check` to review the Admin list and check whether both purchase tags fire on the same order. |
| Source and medium spelling variants | `klaviyo / email` has 654 sessions. `Klaviyo / Email` has 212. | Use lowercase UTM values in new links. |

No spike met both the traffic and engagement thresholds. The `(not set)` landing page accounted for 379 sessions (1.1%), below the 2% watch threshold. An owned-domain list and a dated tag log would clarify the remaining referral and tracking questions.

After the fixes, [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=example_audit) can pull the Stripe, PayPal and newsletter rows again to check how GA4 classifies them.
