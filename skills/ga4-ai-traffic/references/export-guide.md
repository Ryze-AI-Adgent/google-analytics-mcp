# What to export from GA4 for the AI traffic report

For help downloading reports, see "Share & export reports" in `links.md`.

Use full days in the property's time zone. Leave out the two newest dates: GA4 can take 24 to 48 hours to process data.

## File 1. Source / medium by week, all sources, 8 full weeks (needed)

1. GA4 > Explore > Free form (blank). Date range: the last 8 full weeks.
2. Dimensions: **ISO year and ISO week** (or **Date** and group Monday to Sunday), **Session source / medium** and **Session default channel group**, all in Rows.
3. Metrics: **Sessions**, **Engaged sessions**, **Key events**, **Total revenue**, in Values. Show 500 rows or more.
4. No filter: the report needs all sources for the totals.
5. Download > CSV.

Expected columns: `Week start` (or `Date`), `Session source / medium`, `Session default channel group`, `Sessions`, `Engaged sessions`, `Key events`, `Total revenue`.

## File 2. AI sources by landing page, last 28 days (needed)

1. Open a new Free form exploration. Use the last four weeks of File 1.
2. Rows: **Session source** and **Landing page + query string**. Values: the same four metrics.
3. Add **Session default channel group** as a row to pick up the AI Assistant channel. For older data or custom groups, use an additional source filter or segment. Match **Session source** with this regex and exclude any rows already counted in AI Assistant:

   ```
   (?i)^([a-z0-9-]+\.)*(chatgpt\.com|openai\.com|perplexity\.ai|gemini\.google\.com|bard\.google\.com|copilot\.microsoft\.com|claude\.ai|you\.com|deepseek\.com|meta\.ai|grok\.com|mistral\.ai)$
   ```

4. Download > CSV.

Expected columns: `Session source`, `Landing page + query string`, `Sessions`, `Engaged sessions`, `Key events`, `Total revenue`.

## File 3. Landing pages, all traffic, last 28 days (recommended)

GA4 > Reports > Engagement > Landing page, the same 28 days, download CSV.

## Privacy

Remove personal details from URLs, custom fields and screenshots before sharing them.
