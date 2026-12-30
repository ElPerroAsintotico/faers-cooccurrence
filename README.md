# Which adverse events appear together?

We looked at FDA adverse event reports mentioning pembrolizumab or Keytruda. Connecting every pair of terms made the graph hard to read. Even a single report could add dozens of edges.

| Step in the original group analysis | Terms | Links |
| --- | ---: | ---: |
| All co-reported pairs | 4,545 | 133,527 |
| Pairs with at least ten reports | 585 | 5,586 |
| Remove five administrative terms | 580 | 5,197 |

## How an edge gets its weight

Each report contributes at most one vote per unordered pair. A repeated term within one report must never count as a second observation. The original grouping key was the report identifier `primaryid`; multiple reports can concern the same case.

```sh
python3 pairs.py
```

The script uses three invented reports and a threshold of two so the calculation fits on a page. In the first report, *Nausea* appears twice. After deduplication and filtering, the remaining link is **Fatigue ↔ Nausea**, supported by two reports. [The test](test_pairs.py) checks both term order and duplicate handling.

## Interpretation

I’d use the network to choose reports worth reading together. Spontaneous reports have no denominator for all exposed patients, and a co-occurrence cannot establish that the drug caused either event.

Source for the original study: [FDA quarterly adverse event data](https://fis.fda.gov/extensions/FPD-QDE-FAERS/FPD-QDE-FAERS.html). The public example contains no individual reports. The table records the original graph sizes; the script demonstrates the counting rule.
