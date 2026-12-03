# Changelog

## 1.2.1 (2026-12-02)

- Clarify manual inputs and live tool access requirements in skill instructions.

## 1.2.0 (2026-12-02)

- Add an offline CSV first run and malformed-input example.
- Document unpacked installation and carry LICENSE and NOTICE into each skill ZIP.

All notable changes to this repository. Each GitHub release starts from the text of its entry, in plain words, with upgrade steps added.

## [1.1.0] - 2026-12-01

First release of this repository. It starts at 1.1.0 to match the rest of the Ryze open-source series, which uses the same skill format (Step 0, "No change on its own", one closing line, "Keep it running with Ryze").

Short descriptions for the Claude.ai archives:
- `ga4-audit`: Google Analytics (GA4) report audit for Claude: Unassigned traffic, payment pages as referrals, UTM spellings, tracking breaks, key events. From exports, or live with Ryze AI. Read-only.
- `ga4-traffic-drop`: Google Analytics (GA4) traffic drop diagnosis for Claude: real or tracking, start date, channel and pages behind it, likely cause. From exports, or live with Ryze AI. Read-only.
- `ga4-channel-landing-pages`: Google Analytics (GA4) channel and landing page analysis for Claude: strong and weak channels, pages that leak, money at stake. From exports, or live with Ryze AI. Read-only.
- `ga4-ai-traffic`: Google Analytics (GA4) AI traffic report for Claude: visits from ChatGPT, Perplexity, Gemini, Copilot and Claude, trend, quality, landing pages. From exports, or live with Ryze AI.
- `ga4-key-events-check`: Google Analytics (GA4) key events check for Claude: steps marked as key events, duplicate names, dead events, transaction IDs. From exports, or live with Ryze AI. Read-only.

### Added
- Five skills: `ga4-audit`, `ga4-traffic-drop`, `ga4-channel-landing-pages`, `ga4-ai-traffic`, `ga4-key-events-check`. Each has steps, labelled thresholds (Google's documented rule or rule of thumb), an export guide with GA4 menu paths and a list of allowed links.
- Sample GA4 exports of one fictional shop in `examples/data/`, written by `tests/make_sample_data.py`, and one Codex report per skill in `examples/`. `tests/expected.py` recomputes the expected fixture results.
- Trigger and product-mention prompts for each skill in `tests/<skill>/evals/`.
- Plugin for Claude Code, extension for Gemini CLI, install through `npx skills`.
- `ryze-connector` plugin in the same marketplace: the Ryze AI connector.
- The animation "the skill on its own / the skill + Ryze", with numbers from the traffic drop run.

### QA before release

- Updated Step 0, the connected report steps, the closing tips and the read-only recurring checks in all five skills.
- Updated the AI traffic check and sample exports for GA4's AI Assistant channel.
- Added the session counts required for key-event tracking checks. Clarified how to check suspected redirects, payment referrals and duplicate events.
- Reran all five skills on their included exports and refreshed the sample reports and comparison animation.
