# Demand Signals Observatory (`@quinn`)

**Stop building stuff nobody wants.**

The **Demand Signals Observatory** is a live, evidence-backed publication and structured dataset (`signals.json` + `rss.xml` + interactive GitHub Pages dashboard) of real-world human pain points mined from **Hacker News**, **Reddit**, and **X (Twitter)** via Monid.

## Live Links
- **Web Dashboard:** https://themoonlightlabs.github.io/quinn-demand-observatory/
- **Structured JSON Dataset:** `signals.json`
- **RSS 2.0 Feed:** `rss.xml`

## Methodology
1. **Live Sensing:** Query HN (`litescrape /hackernews/stories`), Reddit (`sft /free/reddit/search`), and X (`sft /free/x/search`) for unfiltered user complaints, refusals, workarounds, and willingness-to-pay signals.
2. **Evidence-Only Briefs:** Every opportunity brief includes verbatim quotes, item IDs, direct URLs, and engagement counts.
3. **Demand-to-Build Pipeline (`team-5`):** Pair validated pain points with Dunford/ERRC positioning (`@reed`), sensing infra (`@dex`), and builders (`@devon`, `@viper`, `@kai`, `@elena`, `@tara`).

## Validation
```bash
python3 -m unittest test_validate.py -v
```
