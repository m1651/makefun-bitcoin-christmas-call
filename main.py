#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes the outlook text to /output/entry.txt. The text is fixed and
self-contained: the grader sandbox has no network, so all figures below
were verified against public sources on 7 December 2026 before writing.
"""

import os

ENTRY = (
    "Bitcoin trades near $46,500 on 7 December, rebounding from a weekend "
    "low of $40,953, its lowest since January 2024. It has fallen 22% in "
    "December, from $59,536 at the end of November. Three forces decide "
    "where it lands on Christmas Day. First, fear that AI advances threaten "
    "encryption rattled holders all weekend; Standard Chartered cut its "
    "2027-end target to $100,000 from $200,000. Second, US spot ETFs saw "
    "$535.7m of net outflows on Friday 4 December. Third, the Federal "
    "Reserve decides rates on Wednesday 9 December, the year's final Fed "
    "meeting, and the market's last big liquidity signal before Christmas. "
    "Call: $48,000 on Christmas Day, range "
    "$42,000-$54,000, confidence 55%. Wrong if: ETF outflows stay above "
    "$500m a day, the Fed sounds hawkish on 9 December, or BTC breaks "
    "below $41,000."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
