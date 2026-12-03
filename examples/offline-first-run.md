# Local first-run transcript

From the `skills/ga4-channel-landing-pages` folder with Python 3.11. CSV data is synthetic.

```text
> python first_run.py sample.csv
GA4 change by channel and landing page
Email | /offers | sessions +20 | key events +2 | undefined (0 sessions) -> 2/20 (10.0%)
Organic Search | /guides | sessions -20 | key events +4 | 8/80 (10.0%) -> 12/60 (20.0%)
[exit 0]

> python first_run.py counterexample.csv
Input error: missing previous period for Organic Search / /guides
[exit 2]
```
