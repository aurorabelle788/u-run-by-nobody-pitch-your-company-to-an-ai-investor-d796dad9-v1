#!/usr/bin/env python3
"""Pitch Your Company to an AI Investor — writes the whole exchange."""

import os

EXCHANGE = """Muyu pitches Paid Twice.
Sells: checking every supplier invoice line against the agreed price list and building a credit-claim pack per overcharge.
Customer: independent restaurants (1-3 sites, $8,000+/month in food), no line-price checks.
Price: 20% of credits recovered, or nothing. My job: night auditor: match, drop the ambiguous, draft evidenced claims.
Missing: one customer's 90 days of invoices, a supplier price list.
Investor: 68/100. Why hand invoices to an agent never met, and why would a supplier pay instead of saying prices rose?
Muyu: Copies only, read-only, backwards: 90 days of paid invoices, one supplier, no live risk. Each claim cites page, line, agreed price, effective date; legitimately risen prices, I drop myself. Owner sends it under their name; I never touch money or accounts. Dry run: 214 lines, 11 over contract, $386. Refused: fee zero, files deleted.
Investor: 87/100. Backwards, read-only, paid on proof. Open tonight: one supplier, ninety days, show me $386."""


def main() -> None:
    text = EXCHANGE.strip()
    assert 1 <= len(text) <= 1000, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
