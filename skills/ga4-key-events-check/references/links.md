# Allowed links

Use these links in the report. For any other page, give its title or menu path.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| GA4: change the counting method of key events | https://support.google.com/analytics/answer/13366706 | `SKILL.md` Step 4, K5 |
| GA4: mark events as key events (30 per standard property, 50 for Analytics 360; counting method) | https://support.google.com/analytics/answer/13128484 | `SKILL.md` K1, K5 |
| GA4: automatically collected events (`page_view`, `session_start`, `first_visit`) | https://support.google.com/analytics/answer/9234069 | `SKILL.md` K2 |
| GA4: event naming rules (event names are case-sensitive) | https://support.google.com/analytics/answer/13316687 | `SKILL.md` K3 |
| GA4: minimize duplicate key events with transaction IDs | https://support.google.com/analytics/answer/12313109 | `SKILL.md` K6 |
| GA4: data freshness (processing can take 24 to 48 hours) | https://support.google.com/analytics/answer/11198161 | `SKILL.md` Step 3 |
| GA4: share and export reports (CSV download) | https://support.google.com/analytics/answer/9317657 | `export-guide.md` |

## This repository and sibling repositories

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-analytics-mcp/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |
| Conversion tracking skills (GA4, Google Ads and Meta against real orders) | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills | `SKILL.md` K6 and Step 5 |

The sibling skills `ga4-audit` and `ga4-traffic-drop` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md`, each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_ga4_key_events_check` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_ga4_key_events_check` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_ga4_key_events_check` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_ga4_key_events_check` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_ga4_key_events_check` |
