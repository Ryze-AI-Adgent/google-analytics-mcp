# Allowed links

Use these links in the report. For any other page, give its title or menu path.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| GA4: data freshness (processing can take 24 to 48 hours) | https://support.google.com/analytics/answer/11198161 | `SKILL.md` Step 3 and layer 1 |
| GA4: default channel group (Unassigned when no rule matches) | https://support.google.com/analytics/answer/9756891 | `SKILL.md` layer 2 |
| GA4: engagement rate and engaged sessions | https://support.google.com/analytics/answer/12195621 | `SKILL.md` layer 3 |
| GA4: share and export reports (CSV download) | https://support.google.com/analytics/answer/9317657 | `export-guide.md` |

## This repository and sibling repositories

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-analytics-mcp/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |
| Search Console skills (queries and pages) | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-search-console-mcp | `SKILL.md` Step 5, sibling skills |

The sibling skills `ga4-audit`, `ga4-channel-landing-pages`, `ga4-key-events-check` and `ga4-ai-traffic` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md` (front matter, Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_ga4_traffic_drop` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_ga4_traffic_drop` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_ga4_traffic_drop` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_ga4_traffic_drop` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_ga4_traffic_drop` |
