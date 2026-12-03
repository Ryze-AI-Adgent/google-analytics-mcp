# What to export from GA4 for the channel and landing page analysis

For help downloading reports, see "Share & export reports" in `links.md`.

Use full days in the property's time zone. Leave out the two newest dates: GA4 can take 24 to 48 hours to process data.

## File 1. Channels, last 28 days and the 28 before (needed)

1. GA4 > Reports > Acquisition > Traffic acquisition.
2. Date range: the last 28 full days; turn on **Compare** with the 28 days before.
3. Primary dimension: **Session default channel group** (in some properties **Session primary channel group**).
4. Make sure the table shows **Sessions**, **Engaged sessions**, **Key events** and **Total revenue** (customise the report if one is missing).
5. Share this report > Download File > Download CSV.

A daily file by channel (rows Date and Session default channel group, from Explore > Free form) works too: the skill adds up the days.

## File 2. Landing pages, both periods (needed)

GA4 > Reports > Engagement > Landing page, same dates and comparison, same metrics, download CSV. Expected columns: `Landing page + query string`, `Date range`, `Sessions`, `Engaged sessions`, `Key events`, `Total revenue`.

## File 3. Landing page by channel, last 28 days (recommended)

GA4 > Explore > Free form. Rows: **Landing page + query string** and **Session default channel group**. Values: **Sessions**, **Engaged sessions**, **Key events**, **Total revenue**. Show 500 rows or more. Download > CSV.

## File 4. Source / medium, last 28 days (recommended)

In Explore > Free form, add **Session source / medium** and **Session default channel group** as rows. Add **Sessions**, **Engaged sessions**, **Key events** and **Total revenue**. Use the same date range as the channel table.

## Privacy

Remove personal details from URLs, custom fields and screenshots before sharing them.
