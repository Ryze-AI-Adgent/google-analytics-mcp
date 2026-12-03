# Sample GA4 exports and real runs

## Sample data

These exports cover a fictional shop from September 28 to November 22, 2026. Revenue is in EUR. The sample data generator lists the issues included in the exports. [Sample data generator](../tests/make_sample_data.py)

| File | What it is | Used by |
|---|---|---|
| [data/traffic-acquisition-daily-8w.csv](data/traffic-acquisition-daily-8w.csv) | Sessions, engaged sessions, key events and revenue by day and default channel group | ga4-audit, ga4-traffic-drop, ga4-key-events-check (ga4-channel-landing-pages also accepts it) |
| [data/source-medium-weekly-8w.csv](data/source-medium-weekly-8w.csv) | The same metrics by source / medium, by week | audit, traffic drop, channels, AI traffic |
| [data/landing-pages-28d-vs-prev.csv](data/landing-pages-28d-vs-prev.csv) | Landing pages, last 28 days and the 28 before | audit, channels, AI traffic |
| [data/landing-pages-since-change.csv](data/landing-pages-since-change.csv) | Landing pages, the 18 days since 5 Nov and the 18 days before | traffic drop |
| [data/landing-page-by-channel-28d.csv](data/landing-page-by-channel-28d.csv) | Landing page by channel, last 28 days | channels |
| [data/ai-sources-landing-pages-28d.csv](data/ai-sources-landing-pages-28d.csv) | AI assistants by landing page, last 28 days | AI traffic |
| [data/events-28d.csv](data/events-28d.csv) | Events report, last 28 days | audit, key events |
| [data/key-events-admin.csv](data/key-events-admin.csv) | The key events list as typed from GA4 Admin | key events |
| [data/purchases-by-transaction-28d.csv](data/purchases-by-transaction-28d.csv) | Purchases and revenue by transaction ID, last 28 days | key events |

To try a skill, attach the files from its row and ask the question from the top of its real run. Compare your answer with the run.

## Real runs

Codex ran each skill on these exports on December 1, 2026. The reports below come from that run. See the [run log](../tests/runs.md) and [expected results script](../tests/expected.py).

| Skill | Real run | What it found |
|---|---|---|
| `ga4-audit` | [real-run-audit.md](real-run-audit.md) | Payment referrals account for 12.5% of recorded revenue. Two days have zero key events. A newsletter landed in Unassigned. |
| `ga4-traffic-drop` | [real-run-traffic-drop.md](real-run-traffic-drop.md) | Organic Search fell 35.7% from November 5. Four old blog URLs lost traffic. Missing redirects are the leading explanation. |
| `ga4-channel-landing-pages` | [real-run-channel-landing-pages.md](real-run-channel-landing-pages.md) | Paid Search was strong and Paid Social was weak. A product page from Paid Social earned about €2,700 below the site average. |
| `ga4-ai-traffic` | [real-run-ai-traffic.md](real-run-ai-traffic.md) | AI sessions grew 61.6%. Two older guide URLs account for 58.6% of AI visits and need a page check. |
| `ga4-key-events-check` | [real-run-key-events.md](real-run-key-events.md) | `begin_checkout` is 61.6% of key events. `Purchase` is a possible duplicate. Fifteen purchases have no ID and 11 IDs appear twice. |
