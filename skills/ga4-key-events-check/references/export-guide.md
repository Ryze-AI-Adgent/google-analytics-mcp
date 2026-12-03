# What to export from GA4 for the key events check

For help downloading reports, see "Share & export reports" in `links.md`.

Use full days in the property's time zone. Leave out the two newest dates: GA4 can take 24 to 48 hours to process data.

## File 1. Key events list (needed)

GA4 > Admin > Data display > Events > Key events. Take a screenshot of the whole list, or type each key event's name and its counting method ("Once per event" or "Once per session", in the three-dot menu of each row). A typed CSV is fine:

```
Key event,Counting method
purchase,Once per event
generate_lead,Once per session
```

## File 2. Events report, last 28 days (needed)

GA4 > Reports > Engagement > Events, the last 28 full days. Share this report > Download File > Download CSV. Expected columns: `Event name`, `Event count`, `Total users`, `Key events` (customise the report to add the key events column if it is missing).

## File 3. Purchases by transaction ID, last 28 days (needed for a shop)

1. GA4 > Explore > Free form, the same 28 days.
2. Rows: **Transaction ID**. Values: **Ecommerce purchases** and **Purchase revenue**. Show the maximum number of rows.
3. Sort by Ecommerce purchases, highest first, so IDs counted twice and `(not set)` appear at the top.
4. Download > CSV.

Expected columns: `Transaction ID`, `Ecommerce purchases`, `Purchase revenue`. Transaction IDs may identify orders; you can still replace them with row numbers before uploading, as long as each ID keeps its own number.

## File 4. Key events by day, last 8 weeks (recommended)

GA4 > Explore > Free form, rows **Date**, values **Sessions**, **Key events**, **Total revenue**, the last 8 full weeks, Download > CSV. A file by day and channel (as for the other skills in this repository) works too.

## Privacy

Remove personal details from URLs, custom fields and screenshots before sharing them.
