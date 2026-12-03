# Test runs

## 2026-12-01, Codex (GPT-6, session model), version 1.1.0

Codex followed all five skills in export mode. It read the CSVs, calculated the results with Python, and wrote the five [sample reports](../examples/README.md). A separate run of `tests/expected.py` matched the figures below. The reference method and earlier results were available during QA.

| Skill | Comparison with the reference |
|---|---|
| `ga4-audit` | Matched 12.5% of revenue attributed to payment referrals, both possible break dates, the 1,114 newsletter sessions, the spelling counts and the 3.51 key events per purchase. |
| `ga4-traffic-drop` | Matched the November 5 start, the 35.7% Organic Search drop, the 1,450 sessions per week gap and about €1,600 per week at stake. The report treats missing redirects as a lead and names the HTTP check that would confirm it. |
| `ga4-channel-landing-pages` | Matched the Paid Search and Paid Social verdicts and the €2,720.55 gap for the Paid Social landing page. |
| `ga4-ai-traffic` | Matched 771 sessions, 61.6% growth and 452 sessions on the two flagged URLs. The regenerated fixture uses the current AI Assistant channel. |
| `ga4-key-events-check` | Matched 2,453 key events, 698 purchases, 15 missing IDs and 11 repeated IDs. The report separates case-variant events from confirmed duplicates. |

This was a direct run of the instructions. Live connector calls, Claude host behavior and the trigger and mention evals were outside this run.

## 2026-12-01, Claude Code, build session, export mode, all five skills

- **Model:** the Claude model that wrote the skills; the exact model name is kept out of this repository.
- **Skill version:** 1.1.0, before the first commit.
- **What was run:** one expected-result run per skill on `examples/data/`, following each SKILL.md step by step, Python for arithmetic only.
- **Not independent:** the model wrote the sample data and knew which problems were planted.
- **Answers:** Earlier sample reports. The current files show the Codex rerun above.

| Skill | Planted problems it should find | Found |
|---|---|---|
| `ga4-audit` | payment referrals, tracking break, newsletter in Unassigned, key events inflated, case split | 5 of 5 |
| `ga4-traffic-drop` | blog moved without redirects (lead cause), tracking break, newsletter label move | 3 of 3 |
| `ga4-channel-landing-pages` | Paid Social to `/products/linen-dress`, payment referrals, newsletter in Unassigned, tracking break | 4 of 4 |
| `ga4-ai-traffic` | AI growth by assistant, AI visits landing on broken `/blog/` URLs | 2 of 2 |
| `ga4-key-events-check` | `begin_checkout` marked, `Purchase` duplicate, `generate_lead` dead, missing and duplicate transaction IDs, tracking break | 6 of 6 |

- Not run: trigger tests, product-mention tests, any run in Cursor, Gemini CLI or Codex in that build session, any run with Ryze tools connected.
- One run per skill, so there is no spread between repeats.

- 2026-12-02: local Python 3.11 offline fixture and counterexample. See the [terminal transcript](../examples/offline-first-run.md) for stdout, rejection and exit status.
