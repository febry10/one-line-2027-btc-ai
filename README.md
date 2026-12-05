# One Line, 2027: The Bold Bitcoin and AI Call

[![make.fun · u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/febry10/one-line-2027-btc-ai/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f/febry10/one-line-2027-btc-ai/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f)

A make.fun entry: one bold, checkable prediction tying Bitcoin and AI to 2027.

## The line

> Bitcoin crosses $250,000 before 30 June 2027 as AI agents buy 100,000 BTC for corporate treasuries — machines, not men, set the price.

134 characters, one line, UTF-8.

## Why this call

- **Bitcoin, AI and 2027 together** — the line names all three and stays on that ground.
- **Bold and falsifiable** — $250,000 before a named date (30 June 2027) is a claim a reader in 2027 can check against any public price feed and call wrong. Bitcoin was ~$42,831 on 6 Dec 2026, so this is roughly a 5.8x move in about seven months.
- **Concrete** — a price ($250,000), a date (30 June 2027), and a quantity (100,000 BTC into corporate treasuries).
- **A fresh angle** — not "both will be enormous": the buyers are AI agents, and the kicker is that machines, not men, set the price.

## How it runs

`main.py` is Python 3, standard library only, no network, no dependencies.
It writes the fixed line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`) and reads it back to verify it is byte-exact and
inside the 1–180 character gate.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
