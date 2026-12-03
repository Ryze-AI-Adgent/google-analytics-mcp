<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-google-analytics-mcp&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Google Analytics MCP and Google Analytics skill pack for Claude</h1>

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a>'s Claude skills help you review GA4 reports, investigate traffic drops and check key events.<br /> For live data, use <b><a href="https://www.get-ryze.ai/">Ryze AI</a></b> with the <a href="https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=readme_intro">Google Analytics MCP connector</a>. You can also upload GA4 exports.<br /> Works with Claude Code, Claude.ai and Claude Desktop. MIT license.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#try-the-included-csv">Try the included CSV</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-google-analytics-mcp&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Google Analytics MCP and Google Analytics skill pack for Claude workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Compare traffic channels and landing pages from GA4 exports | ✅ | ✅ |
| Review key events and traffic drops with supplied evidence | ✅ | ✅ |
| Pull date-specific GA4 channel and landing-page reports into Claude | ❌ | ✅ |
| Retrieve available reports on AI-assistant traffic from the connected property | ❌ | ✅ |

These skills analyze Google Analytics exports without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time pulling reports from a connected Google Analytics property.

## Install

**Unpacked source on Claude Code.** In your terminal, replace the example path with the full path to the unpacked repository:

```text
claude plugin marketplace add "/path/to/unpacked-repository"
claude plugin install google-analytics@google-analytics-mcp
```

Restart Claude Code or enter `/reload-plugins` at the Claude Code prompt. The skills plugin works with exports. Install the hosted MCP connector separately to use live data.

**GitHub marketplace.** When you have access to the GitHub release, enter these commands at the Claude Code prompt.

```bash
/plugin marketplace add Ryze-AI-Adgent/ryze-ai-agent-google-analytics-mcp
/plugin install google-analytics@google-analytics-mcp
```

**Skill ZIP for Claude.ai or Claude Desktop.** If your Claude client supports skill uploads, use one ZIP per skill. Each ZIP contains `SKILL.md`, `LICENSE` and `NOTICE`. The ZIP installs the skill only.

1. Choose the individual release ZIP or build it with `python .github/scripts/pack_skills.py path/to/output` from the unpacked source.
2. In Claude, open **Plugins** (or **Customize**), choose **Skills**, then **Create skill > Upload a skill**. Select the ZIP.
3. Repeat for the other skills you want.

**Your first check.** Start a new chat and ask:

```
My GA4 traffic dropped. What should I export?
```

Claude tells you where to export the GA4 reports. Upload the reports so it can investigate the drop.

<details>
<summary><b>Prefer your system terminal?</b></summary>
<br />

This command installs the same skills for Claude Code. Run it in PowerShell, Terminal or any shell, not inside Claude Code:

```bash
npx skills add Ryze-AI-Adgent/ryze-ai-agent-google-analytics-mcp -a claude-code
```

</details>

<details>
<summary><b>Updating</b></summary>
<br />

1. In Claude Code, enter `/plugin marketplace update google-analytics-mcp`
2. In a terminal, run `claude plugin update google-analytics@google-analytics-mcp`
3. Back in Claude Code, enter `/reload-plugins`

Or turn on auto-update in `/plugin` (Marketplaces tab). With `npx skills`, run `npx skills update`. See the [changelog](.github/CHANGELOG.md).

</details>

## Try the included CSV

Python 3.9+ is sufficient for this example. Run the command from the root of the unpacked repository:

```text
python skills/ga4-channel-landing-pages/first_run.py skills/ga4-channel-landing-pages/sample.csv
```

For Organic Search traffic to /guides, sessions fell from 80 to 60 and key events rose from 8 to 12. These figures come from GA4. Use Search Console for search impressions.



[Sample output](examples/offline-first-run.md). Use the same property and time zone, and compare periods of equal length. Supply one row per period, channel and landing page. Use zero only when GA4 reported zero.

## The five skills

| Skill | Ask Claude | What you get |
|---|---|---|
| [`ga4-audit`](skills/ga4-audit/SKILL.md) | "Can I trust my GA4 reports?" | Tracking and attribution issues ranked by affected revenue and sessions |
| [`ga4-traffic-drop`](skills/ga4-traffic-drop/SKILL.md) | "Why did my traffic drop?" | Start date, channels and pages affected, likely cause, and how to verify it |
| [`ga4-channel-landing-pages`](skills/ga4-channel-landing-pages/SKILL.md) | "Which channels and pages bring sales?" | Channel performance, pages to fix first, and the gap to your site's average |
| [`ga4-ai-traffic`](skills/ga4-ai-traffic/SKILL.md) | "How much traffic comes from ChatGPT?" | Weekly visits by assistant, engagement and landing pages |
| [`ga4-key-events-check`](skills/ga4-key-events-check/SKILL.md) | "Why are there more key events than sales?" | Which events to keep, unmark or fix, plus duplicate and missing transaction IDs |

## What to export

Each skill asks for the reports it needs and gives you the export paths. Use CSV and matching dates.

| Export | Where in GA4 | Used by |
|---|---|---|
| Sessions, engaged sessions, key events and revenue by day and channel, 8 weeks | Explore > Free form | audit, traffic drop, key events (channels also accepts it) |
| The same by source / medium, by week | Explore > Free form, or Traffic acquisition | audit, traffic drop, channels, AI traffic |
| Landing pages, two date ranges | Reports > Engagement > Landing page | audit, traffic drop, channels, AI traffic |
| Events report, 28 days | Reports > Engagement > Events | audit, key events |
| Key events list (a screenshot) and purchases by transaction ID | Admin > Data display > Events > Key events. Explore > Free form | key events |

Remove customer details from URLs and any other fields before sharing an export.

## On your own or with [Ryze AI](https://www.get-ryze.ai/)

| | On your own | With authorized [Ryze](https://www.get-ryze.ai/) tools |
|---|---|---|
| GA4 reports | Export and upload the reports | Request available reports from the connected GA4 property |
| Follow-up | Export the next date range or breakdown | Ask Claude to pull the next report |
| Search Console | Export clicks and impressions separately | Request both sources when both integrations expose the needed tools |
| AI traffic | Export source and landing-page data | Request available source and landing-page breakdowns |
| Weekly check | Export new data each week | Schedule a read-only check in [Ryze](https://www.get-ryze.ai/) or in Claude where the connector is available |
| Key events settings | Share a screenshot or typed list from GA4 Admin | Share the same list and request the Events report if available |

### Connect [Ryze AI](https://www.get-ryze.ai/)

The optional [Ryze](https://www.get-ryze.ai/) MCP is hosted separately. The local check covered the Claude Code skills plugin and the sample CSV. It did not cover skill uploads to Claude.ai or Claude Desktop, connector authorization, live reads or account actions. The tools you can use depend on the accounts you connect and your workspace permissions. [Ryze](https://www.get-ryze.ai/) documents an active plan or trial for using account tools. [Trial and billing terms](https://www.get-ryze.ai/refund-policy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=readme_trial_terms)

- **Claude.ai or Claude Desktop.** In **Customize > Connectors**, add a custom web connector for `https://connector.get-ryze.ai/mcp`. Connect and authorize your [Ryze](https://www.get-ryze.ai/) workspace, then add the relevant account. The [connector guide](connector/README.md) links to the provider's instructions.
- **Claude Code.** Run `claude mcp add --transport http ryze https://connector.get-ryze.ai/mcp` in your terminal, or use the [connector plugin](connector/README.md).

Connect Google Analytics inside [Ryze](https://www.get-ryze.ai/), then start a new Claude chat.

## Trust

**No change on its own.** The skills and [Ryze](https://www.get-ryze.ai/)'s GA4 tools are read-only. You make any fixes. If you use exports, you upload them to Claude. The skills contain instructions in plain text.

## Limits

- Use daily rows to date a traffic drop. If the connector cannot read counting methods or inactive key events, share the GA4 Admin list.
- AI traffic measures recorded visits. Mentions in AI answers and visits without an identifiable source are outside the report.
- All five checks ran on sample exports. See the [test runs](tests/runs.md) for what matched.

## FAQ

<a name="what-is-the-google-analytics-mcp-connector-for-claude"></a>

<details>
<summary>What is the Google Analytics MCP connector for Claude?</summary>

It lets Claude request reports from your connected GA4 property. [Ryze AI](https://www.get-ryze.ai/) hosts the connector. The five skills tell Claude what to check and work on the same reports you export yourself.

</details>

<a name="which-google-analytics-skill-checks-tracking-problems"></a>

<details>
<summary>Which Google Analytics skill checks tracking problems?</summary>

Start with [`ga4-audit`](skills/ga4-audit/SKILL.md) for Unassigned traffic, payment referrals and tracking breaks. Use [`ga4-key-events-check`](skills/ga4-key-events-check/SKILL.md) for inflated key events and duplicate purchases.

</details>

<a name="where-do-chatgpt-visits-appear-in-ga4"></a>

<details>
<summary>Where do ChatGPT visits appear in GA4?</summary>

Open **Reports > Acquisition > Traffic acquisition** and look for the **AI Assistant** channel. Use **Session source / medium** for the assistant, such as `chatgpt.com / ai-assistant`. The [AI traffic skill](skills/ga4-ai-traffic/SKILL.md) also checks older referral rows and shows which pages get those visits. [Google's channel definitions](https://support.google.com/analytics/answer/9756891?hl=en)

</details>

<a name="does-ryze-see-my-ga4-data"></a>

<details>
<summary>Does <a href="https://www.get-ryze.ai/">Ryze</a> see my GA4 data?</summary>

[Ryze](https://www.get-ryze.ai/) reads GA4 reports through the connector when you connect a property and use it in Claude. With exports, you upload the files to Claude yourself. [Ryze privacy policy](https://www.get-ryze.ai/privacy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=readme_privacy)

</details>

<a name="what-if-a-skill-gets-something-wrong"></a>

<details>
<summary>What if a skill gets something wrong?</summary>

File a ["Wrong result" issue](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-analytics-mcp/issues/new?template=wrong-result.yml) with the skill name and what you expected. Remove account details from the example. If a menu has moved, use the [platform change form](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-analytics-mcp/issues/new?template=platform-changed.yml).

</details>

## Sponsor [Ryze AI](https://www.get-ryze.ai/)

[Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=readme_sponsor_section) maintains these skills.

- [Connect Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=readme_sponsor_connect) and run the checks on your GA4 property.
- Star the repository so others can find it.
- Share it with your team or report a wrong result.

[Ryze help](https://help.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=readme_docs) · [LinkedIn](https://www.linkedin.com/company/get-ryze-ai)

## Contributing

Found a bug? Open an issue with a sample export, personal data removed. See [CONTRIBUTING.md](.github/CONTRIBUTING.md) and issues labeled [`good first issue`](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-analytics-mcp/labels/good%20first%20issue).

**Integration guides**  
[Google Analytics](https://help.get-ryze.ai/integrations/google-analytics)

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - Google Search Console MCP and Claude Skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-search-console-mcp): Claude skills to review Search Console traffic, queries and indexing, with an offline CSV path.
- [Ryze AI - Conversion Tracking Claude Skills for Google Ads, Meta Ads, and GA4](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills): Claude skills to audit conversion counts, reconcile order IDs and gate checkout tracking changes from exports.
- [Ryze AI - SEO Claude Skills for Google Search Console](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-seo-skills): Claude skills for Google Search Console audits, traffic drops, indexing, and keyword research, with optional [Ryze AI](https://www.get-ryze.ai/) access.

## License

[MIT](LICENSE)

Built and maintained by [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=readme_footer). Some skill methods adapt ideas from MIT and Apache-2.0 projects, listed in [NOTICE](NOTICE).

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
