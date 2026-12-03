# Allowed links

Use these links in the report. For any other page, give its title or menu path.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| GA4: default channel group (Unassigned when no rule matches) | https://support.google.com/analytics/answer/9756891 | `SKILL.md` check A |
| GA4: identify unwanted referrals (payment processors) | https://support.google.com/analytics/answer/10327750 | `SKILL.md` check C |
| GA4: event naming rules (event names are case-sensitive) | https://support.google.com/analytics/answer/13316687 | `SKILL.md` check G |
| GA4: engagement rate and engaged sessions | https://support.google.com/analytics/answer/12195621 | `SKILL.md` check E |
| GA4: data freshness (processing can take 24 to 48 hours) | https://support.google.com/analytics/answer/11198161 | `SKILL.md` Step 3 |
| GA4: share and export reports (CSV download) | https://support.google.com/analytics/answer/9317657 | `export-guide.md` |

## This repository and sibling repositories

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-analytics-mcp/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |
| Conversion tracking skills (GA4, Google Ads and Meta against real orders) | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills | `SKILL.md` Step 5, sibling skills |

The sibling skills `ga4-traffic-drop`, `ga4-channel-landing-pages`, `ga4-key-events-check` and `ga4-ai-traffic` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md`, each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_ga4_audit` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_ga4_audit` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_ga4_audit` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_ga4_audit` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_ga4_audit` |
