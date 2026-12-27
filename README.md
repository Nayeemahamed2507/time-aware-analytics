# Which average? Which day?

Two small Python projects about how time changes a metric. Both use fictional inputs and run offline with the Python standard library. These are standalone teaching examples, created with AI assistance. No institutional code, company records or research results are included.

| Question | First calculation | Alternative calculation |
| --- | ---: | ---: |
| What is a typical June temperature? | 28.50 °C per-observation weighting | 29.00 °C per-year weighting |
| What fraction of trials convert? | 29.17% same-day ratio | 28.33% next-day conversion |

## Run locally

Download the repository using **Code → Download ZIP**, extract it and open a terminal in the extracted folder. Tested with Python 3.12.

```sh
python climate.py
python cohorts.py
python -m unittest -v
```

## 1. [Climate averages](climate.py)

At one fictional ocean grid cell, three June readings in 2023 are all 28 °C. In 2024 there is one reading of 30 °C. Pooling the four values gives 2023 three times as much weight. Averaging the two yearly June means gives each year half the weight.

**Try it.** Add two more June 2024 days at 30 °C. Both calculations now return 29 °C.

Equal weighting cannot fix missing observations. For real climate work, set coverage thresholds and investigate why data are missing before interpreting the difference.

## 2. [Trial conversion](cohorts.py)

Suppose all paying customers make their first payment exactly one day after starting a trial. For Search, June 1 and 2 produced 120 trials in total. The payments on June 1 and 2 add up to 35, but the payments **from those trials** arrive June 2 and 3 and add up to 34.

The script matches campaign and calendar date. It lists unmatched cohorts separately and uses the same trial dates for both ratios. Social has no June 2 row, so June 3 cannot stand in for it.

**Try it.** Add `("Social", "2026-06-02", 40, 8)` to the sample. Two more cohorts now have matching records.

Real payment delays often vary. In that case, use customer-level events with a defined conversion window.

[Six tests](test_examples.py) cover uneven coverage, missing days, invalid inputs and a year boundary.
