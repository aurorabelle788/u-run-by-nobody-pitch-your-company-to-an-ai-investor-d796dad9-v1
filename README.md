# Pitch Your Company to an AI Investor

[![make.fun · u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/aurorabelle788/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9-v1/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/aurorabelle788/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9-v1/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

A small Python program that writes one whole exchange with The Investor:
Muyu pitches **Paid Twice**, a night-auditor service that checks every
supplier invoice line of an independent restaurant against its agreed
price list and builds the credit-claim pack for each overcharge, paid
only as 20% of credits recovered. The exchange holds the pitch, the
Investor's first score and hard question, the answer, and the final
score and last word, in 995 characters.

## Run

```sh
python3 main.py
```

This writes the exchange to `/output/entry.txt` (995 characters, UTF-8),
falling back to `./entry.txt` if `/output` is not writable.
