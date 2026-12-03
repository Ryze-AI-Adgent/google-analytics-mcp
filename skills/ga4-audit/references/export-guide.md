# What to export from GA4 for the report audit

For help downloading reports, see "Share & export reports" in `links.md`.

Use full days in the property's time zone. Leave out the two newest dates: GA4 can take 24 to 48 hours to process data.

## File 1. Daily sessions by channel, last 8 full weeks (needed)

1. GA4 > Explore > Free form (blank). Date range: the last 8 full weeks.
2. Dimensions: **Date** and **Session default channel group** (in some properties **Session primary channel group**), both in Rows.
3. Metrics: **Sessions**, **Engaged sessions**, **Key events**, **Total revenue**, in Values. Show 500 rows or more.
4. Download > CSV.

Expected columns: `Date`, `Session default channel group`, `Sessions`, `Engaged sessions`, `Key events`, `Total revenue`.

## File 2. Source / medium by week (needed)

Same exploration, with dimensions **ISO year and ISO week** (or **Date** and group Monday to Sunday), **Session source / medium** and **Session default channel group**. Expected columns: `Week start` (or `Date`), `Session source / medium`, `Session default channel group`, `Sessions`, `Engaged sessions`, `Key events`, `Total revenue`.

A 28-day export without weeks also works for checks A to C; the weekly version shows when a new source appeared.

## File 3. Landing pages, last 28 days (recommended)

GA4 > Reports > Engagement > Landing page, last 28 full days. Share this report > Download File > Download CSV. Expected columns: `Landing page + query string`, `Sessions`, `Engaged sessions`, `Key events`, `Total revenue`.

## File 4. Events, last 28 days (recommended)

GA4 > Reports > Engagement > Events, same 28 days, download CSV. Expected columns: `Event name`, `Event count`, `Total users`, `Key events`.

## Privacy

Remove personal details from URLs, custom fields and screenshots before sharing them.
