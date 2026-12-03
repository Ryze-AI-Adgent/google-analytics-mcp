# Sample run for `ga4-channel-landing-pages`

Codex ran skill version 1.1.0 on December 1, 2026 using the included CSVs.

> Which channels and landing pages bring sales? Compare the last 28 days with the 28 before.

**Inputs.** [`traffic-acquisition-daily-8w.csv`](data/traffic-acquisition-daily-8w.csv), [`landing-pages-28d-vs-prev.csv`](data/landing-pages-28d-vs-prev.csv), [`landing-page-by-channel-28d.csv`](data/landing-page-by-channel-28d.csv), [`source-medium-weekly-8w.csv`](data/source-medium-weekly-8w.csv)

**Paid Search was strong and Paid Social was weak** from October 26 to November 22. Start with Paid Social visits to `/products/linen-dress`. That page and channel combination earned €0.163 per session, about 12% of the site average. The gap to the average is about €2,700 over 28 days.

The site averaged €1.317 per session (€46,998.51 / 35,696) and 56.3% engagement (20,103 / 35,696). Use revenue because GA4's key events include checkout steps.

| Channel | Sessions (share) | Change | Engagement | Revenue | Revenue per session (× site) | Verdict |
|---|---:|---:|---:|---:|---:|---|
| Organic Search | 12,649 (35.4%) | −22.9% | 58.6% | €11,943.02 | €0.944 (0.72×) | Average |
| Direct | 8,017 (22.5%) | +1.6% | 55.4% | €11,475.32 | €1.431 (1.09×) | Average |
| Paid Search | 5,601 (15.7%) | +1.2% | 65.1% | €9,360.27 | €1.671 (1.27×) | Strong |
| Paid Social | 4,283 (12.0%) | +1.5% | 37.7% | €2,048.42 | €0.478 (0.36×) | Weak |
| Organic Social | 1,465 (4.1%) | −0.2% | 52.0% | €771.40 | €0.527 (0.40×) | Average |
| Unassigned | 1,435 (4.0%) | +349.8% | 64.6% | €2,425.08 | €1.690 (1.28×) | Average |
| Email | 866 (2.4%) | −54.0% | 70.9% | €1,933.48 | €2.233 (1.70×) | Average |
| AI Assistant | 771 (2.2%) | +61.6% | 44.5% | €869.08 | €1.127 (0.86×) | Average |
| Referral | 609 (1.7%) | −0.8% | 56.5% | €6,172.44 | €10.135 (7.70×) | Average, attribution issue |

Strong and weak both require at least 5% of site sessions. Removing the Stripe and PayPal rows from Referral leaves 393 sessions and €311.51 (€0.793 per session). Unassigned includes 1,114 sessions from `klaviyo / newsletter`. Confirm that tag before reassigning anything. The zero key events on November 12 and 13 with sessions near their medians point to a possible tracking break.

| Landing page | Sessions | Engagement | Revenue per session | Verdict |
|---|---:|---:|---:|---|
| `/products/linen-dress` from Paid Social | 2,359 | 31.2% (0.55×) | €0.163 (0.12×) | Fix first |
| `/products/linen-dress` across all channels | 5,407 | 48.5% (0.86×) | €0.801 (0.61×) | Average |

The gap is 2,359 sessions × the site's unrounded revenue per session − €385.39 = €2,720.55. This is a comparison with the site average. No other eligible page or page and channel combination met the fix-first rule. The checkout thank-you page was excluded.

Compare the Paid Social ad and offer with what visitors see on the product page. Then check the payment referrals and newsletter labels with `ga4-audit`. Use `ga4-traffic-drop` for the Organic Search decline. Ad spend and page speed were unavailable.

If the ad account is connected, [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=example_channel_landing_pages) can pull Paid Social spend for the same dates.
