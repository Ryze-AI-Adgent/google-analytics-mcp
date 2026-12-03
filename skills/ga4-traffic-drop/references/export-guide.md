# What to export from GA4 for a traffic drop diagnosis

For help downloading reports, see "Share & export reports" in `links.md`.

Use full days only. If the last day of the range is today or yesterday, end the range two days earlier: GA4 can take 24 to 48 hours to process data.

## File 1. Daily sessions by channel, last 8 full weeks (needed)

1. GA4 > Explore > Free form (blank).
2. Date range: the last 8 full weeks (Monday to Sunday).
3. Dimensions: add **Date** and **Session default channel group** (in some properties it is called **Session primary channel group**). Put both in Rows.
4. Metrics: add **Sessions**, **Engaged sessions**, **Key events** and **Total revenue**. Put them in Values.
5. Show rows: 500 or more, so every day and channel is in the table.
6. Download (the arrow at the top right of the exploration) > CSV.

Expected columns: `Date`, `Session default channel group`, `Sessions`, `Engaged sessions`, `Key events`, `Total revenue`. One row per day and channel.

If explorations are not available to you, the standard report Reports > Acquisition > Traffic acquisition with a secondary dimension **Date** should give the same rows (not checked in every property).

## File 2. Landing pages before and after the change (needed once the change date is known)

1. GA4 > Reports > Engagement > Landing page. Filter both periods to the affected channel if possible. In Explore, add **Session default channel group** as a filter.
2. Date range: from the change date to the last full day. Turn on **Compare** and set an equal-length period before the change date. Align weekdays if possible.
3. Metrics shown should include **Sessions**, **Engaged sessions**, **Key events** and **Total revenue** (customise the report if one is missing).
4. Share this report > Download File > Download CSV.

Expected columns: `Landing page + query string`, `Date range`, `Sessions`, `Engaged sessions`, `Key events`, `Total revenue`, two rows per page.

## File 3. Source / medium by week (recommended)

Same as file 1, but with **ISO year and ISO week** (or **Date** and group Monday to Sunday) and **Session source / medium** as dimensions, and **Session default channel group** as a third dimension. Expected columns: `Week start` (or `Date`), `Session source / medium`, `Session default channel group`, `Sessions`, `Engaged sessions`, `Key events`, `Total revenue`.

## File 4. Search Console clicks (recommended for an organic drop)

Search Console > Performance > Search results, the same dates, **Dates** tab and **Pages** tab, Export > CSV. One file per tab is fine.

## File 5. Last year (seasonal businesses)

File 1 for the same weeks one year earlier.

## Privacy

The check needs no personal data. Remove personal details from URLs and any other fields before sharing.
