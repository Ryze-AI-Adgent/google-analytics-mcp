# Sample run for `ga4-ai-traffic`

Codex ran skill version 1.1.0 on December 1, 2026 using the included CSVs.

> How much traffic comes from ChatGPT and other assistants? Which landing pages should we check?

**Inputs.** [`source-medium-weekly-8w.csv`](data/source-medium-weekly-8w.csv), [`ai-sources-landing-pages-28d.csv`](data/ai-sources-landing-pages-28d.csv), [`landing-pages-28d-vs-prev.csv`](data/landing-pages-28d-vs-prev.csv)

GA4 recorded **771 AI Assistant sessions** from October 26 to November 22, up 61.6% from 477 in the four weeks before. AI traffic reached 2.2% of site sessions, up from 1.2%. ChatGPT sent the most visits. Two older blog URLs accounted for 452 AI sessions (58.6%) and fell below the page engagement threshold.

| Assistant | Prior 4 weeks | Last 4 weeks | Change | Engagement | Revenue | Verdict |
|---|---:|---:|---:|---:|---:|---|
| ChatGPT | 302 | 491 | +62.6% | 44.2% | €513.28 | Growing |
| Perplexity | 78 | 134 | +71.8% | 59.0% | €271.24 | Growing |
| Gemini | 42 | 76 | +81.0% | 34.2% | €84.56 | Growing |
| Claude | 27 | 36 | +33.3% | 30.6% | €0 | Too small to judge |
| Copilot | 28 | 34 | +21.4% | 29.4% | €0 | Too small to judge |

| Week starting | AI sessions | Share of site sessions |
|---|---:|---:|
| Sep 28 | 91 | 0.9% |
| Oct 5 | 110 | 1.1% |
| Oct 12 | 128 | 1.3% |
| Oct 19 | 148 | 1.5% |
| Oct 26 | 162 | 1.7% |
| Nov 2 | 180 | 2.0% |
| Nov 9 | 204 | 2.4% |
| Nov 16 | 225 | 2.7% |

AI engagement was 44.5% (343 / 771), compared with 56.3% for the whole site. GA4 recorded 42 key events and €869.08 from AI sessions (€1.127 per session vs €1.317 sitewide). The AI export mixes key events, so the revenue comparison is rough.

| Landing page | AI sessions | Share | AI engagement | Action |
|---|---:|---:|---:|---|
| `/blog/linen-vs-cotton` | 287 | 37.2% | 27.9% | Check the URL |
| `/blog/how-to-wash-linen` | 165 | 21.4% | 24.2% | Check the URL |
| `/` | 122 | 15.8% | 68.9% | |
| `/products/linen-shirt` | 115 | 14.9% | 69.6% | |
| `/pages/size-guide` | 54 | 7.0% | 66.7% | |
| `/products/linen-dress` | 28 | 3.6% | 82.1% | |

The page check threshold is 33.8% (0.6 × site engagement), with at least 20 AI sessions. Both flagged URLs also show weaker engagement than before for all traffic. Check that they load or redirect to the relevant page. In this sample all five sources use GA4's `ai-assistant` medium. The report covers identifiable visits. Mentions in AI answers, visits without an identifiable source, and Google's AI Overviews and AI Mode are outside the cut.

After checking the two URLs, [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-google-analytics-mcp&utm_content=example_ai_traffic) can pull their AI sessions and engagement again.
