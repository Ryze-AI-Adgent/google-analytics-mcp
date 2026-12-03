# Sample run for `ga4-traffic-drop`

Codex ran skill version 1.1.0 on December 1, 2026 using the included CSVs.

> Our sessions and revenue are down this month. Find the cause using these exports.

**Inputs.** [`traffic-acquisition-daily-8w.csv`](data/traffic-acquisition-daily-8w.csv), [`landing-pages-since-change.csv`](data/landing-pages-since-change.csv), [`source-medium-weekly-8w.csv`](data/source-medium-weekly-8w.csv)

Organic Search ran **35.7% below its weekday baseline starting November 5**. The all-channel landing page report shows four old blog URLs losing most of their traffic while matching URLs appear under `/journal/`. A blog move with missing or wrong redirects is the strongest lead. Check each old URL's HTTP response and destination to confirm it.

From October 26 to November 22, sessions fell from 38,803 to 35,696 (8.0%) and recorded revenue fell from €55,390.03 to €46,998.51 (15.1%). The exports were complete through November 22. November 12 and 13 recorded zero key events and revenue even though sessions held near their prior medians, a possible tracking break. The revenue gap to comparable weekdays was about €3,780. The figures above are the reported comparison.

| Channel | Previous 28 days | Last 28 days | Change | Share of gross session losses | Start |
|---|---:|---:|---:|---:|---|
| Organic Search | 16,403 | 12,649 | −22.9% | 79% | Nov 5 |
| Email | 1,882 | 866 | −54.0% | 21% | Nov 2 |
| Referral | 614 | 609 | −0.8% | <1% | Unclear |
| Organic Social | 1,468 | 1,465 | −0.2% | <1% | Unclear |

Email lost 1,016 sessions while Unassigned gained 1,116. The weekly export first shows `klaviyo / newsletter` in the week of November 2, with 1,114 sessions over the period. That points to reclassification. Ask whoever sends the newsletter to verify the UTM change.

| Landing page, all channels | Oct 18-Nov 4 | Nov 5-22 | Engagement before → after |
|---|---:|---:|---:|
| `/blog/how-to-wash-linen` | 1,837 | 432 | 60.6% → 4.2% |
| `/blog/linen-vs-cotton` | 1,530 | 400 | 63.4% → 4.8% |
| `/blog/capsule-wardrobe-guide` | 1,108 | 220 | 61.1% → 5.9% |
| `/blog/summer-packing-list` | 632 | 85 | 61.1% → 0.0% |

These pages account for 3,970 of 3,979 gross page losses (99.8%). The new URLs received 221 sessions. The windows are both 18 days and have different weekday mixes. Use an Organic Search landing page export to isolate organic losses.

The affected channel averaged 373.9 sessions per day against 581.1 on comparable weekdays. The gap is about 1,450 sessions a week. At the channel's earlier revenue per session (€1.118), that's about €1,600 a week at stake.

Check the old URLs first. If redirects are missing or wrong, have the site owner redirect each old page to its matching new URL. Test the tags separately, then watch Organic Search sessions by weekday and Search Console clicks to the replacement URLs. Search Console, last year's data and HTTP responses were unavailable.

If Search Console is connected, [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=example_traffic_drop) can pull clicks to the old and new URLs alongside the GA4 reports.
