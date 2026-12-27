"""Align trials to next-calendar-day payments within each campaign."""
from datetime import date, timedelta

# Synthetic rows: campaign, date, new trials, first payments from yesterday.
SAMPLE = [
    ("Search", "2026-06-01", 100, 5),
    ("Search", "2026-06-02", 20, 30),
    ("Search", "2026-06-03", 60, 4),
    ("Social", "2026-06-01", 50, 2),
    ("Social", "2026-06-03", 40, 10),
]


def compare(rows):
    """Return same-day and aligned ratios on the same trial dates, plus gaps."""
    records = {}
    for campaign, stamp, trials, paid in rows:
        key = campaign, date.fromisoformat(stamp)
        if key in records or any(type(n) is not int or n < 0 for n in (trials, paid)):
            raise ValueError(f"Duplicate key or invalid counts at {key}")
        records[key] = trials, paid

    denominator = same_day = aligned = 0
    unmatched = []
    for (campaign, day), (trials, payments) in sorted(records.items()):
        tomorrow = records.get((campaign, day + timedelta(days=1)))
        if tomorrow is None:
            unmatched.append((campaign, day.isoformat()))
            continue
        if tomorrow[1] > trials:
            raise ValueError("Next-day payments exceed eligible trials")
        denominator += trials
        same_day += payments
        aligned += tomorrow[1]
    if not denominator:
        raise ValueError("No matched trials")
    return same_day / denominator, aligned / denominator, unmatched


if __name__ == "__main__":
    naive, matched, gaps = compare(SAMPLE)
    print(f"Same-day ratio:      {naive:.2%}")
    print(f"Next-day conversion: {matched:.2%}")
    print("Excluded trial dates without a next-day record:")
    for campaign, stamp in gaps:
        print(f"  {campaign} / {stamp}")
