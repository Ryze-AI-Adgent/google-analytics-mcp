# Sample run for `ga4-key-events-check`

Codex ran skill version 1.1.0 on December 1, 2026 using the included CSVs.

> GA4 shows far more conversions than sales. We sell online. Are our key events set up right?

**Inputs.** [`key-events-admin.csv`](data/key-events-admin.csv), [`events-28d.csv`](data/events-28d.csv), [`purchases-by-transaction-28d.csv`](data/purchases-by-transaction-28d.csv), [`traffic-acquisition-daily-8w.csv`](data/traffic-acquisition-daily-8w.csv)

GA4 recorded **2,453 key events and 698 purchase events** from October 26 to November 22. The largest contributor was `begin_checkout` (1,510, or 61.6%). GA4 also recorded 245 `Purchase` events, a likely duplicate to check. The transaction report shows 15 purchases without an ID and 11 repeated IDs.

| Key event | Counting method | Events | Share of key events | Verdict |
|---|---|---:|---:|---|
| `purchase` | Once per event | 698 | 28.5% | Keep. Review missing and repeated IDs. |
| `Purchase` | Once per event | 245 | 10.0% | Test for a duplicate and unmark it if confirmed. |
| `begin_checkout` | Once per event | 1,510 | 61.6% | Unmark if the KPI is completed purchases. |
| `generate_lead` | Once per session | No row | 0.0% | Check whether the form now sends `sign_up` (412 events). |

Four events are marked, below the standard property limit of 30. Once per event is appropriate for purchases. The 245 capitalized events are 35.1% of the lowercase purchase count. That ratio sizes the possible overlap. A test purchase should show whether the same order fires both events.

The transaction report contains 698 purchases and €46,998.65 in purchase revenue. The 15 missing IDs account for 2.1% of purchases and €1,083.99. The 11 repeated IDs add 11 purchases (1.6%) and about €733, assuming equal event values within each ID. Check whether each repeated ID represents one order. If all 11 are duplicates, a purchase-only scenario gives 698 − 11 = roughly 687 key events. A separate lead count needs confirmation that `sign_up` is the right event. There was no store order total to check against.

November 12 and 13 both recorded zero key events against a prior median of 85 while sessions held at 1,287 and 1,238. Check for a tracking change on those dates with DebugView. In **Admin > Data display > Events > Key events**, review the checkout step and duplicate candidate. In the tag setup, use a unique transaction ID for every order and check what the form emits.

After the changes, [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=example_key_events) can pull event counts and purchases by transaction ID again.
