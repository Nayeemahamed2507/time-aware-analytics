"""Compare two definitions of a typical month at a single ocean grid cell."""
from collections import defaultdict
from datetime import date
from math import isfinite
from statistics import mean

# Synthetic daily sea surface temperatures in degrees Celsius.
SAMPLE = [
    ("2023-06-01", 28), ("2023-06-02", 28), ("2023-06-03", 28),
    ("2024-06-01", 30), ("2024-07-01", 32),
]


def monthly_means(rows, month):
    """Return pooled mean, equal-year mean and observed day counts by year."""
    if month not in range(1, 13):
        raise ValueError("Month must be 1 to 12")
    groups = defaultdict(list)
    seen = set()
    for stamp, temperature in rows:
        day = date.fromisoformat(stamp)
        if day.month != month:
            continue
        if day in seen or not isfinite(temperature):
            raise ValueError(f"Duplicate day or invalid temperature on {day}")
        seen.add(day)
        groups[day.year].append(temperature)
    if not groups:
        raise ValueError("No readings for the selected month")
    pooled = mean(t for values in groups.values() for t in values)
    equal_years = mean(mean(values) for values in groups.values())
    return pooled, equal_years, {y: len(groups[y]) for y in sorted(groups)}


if __name__ == "__main__":
    pooled, yearly, counts = monthly_means(SAMPLE, 6)
    print("June observations by year:", counts)
    print(f"Equal weight per observation: {pooled:.2f} C")
    print(f"Equal weight per year:        {yearly:.2f} C")
    print(f"Difference:                   {yearly - pooled:+.2f} C")
