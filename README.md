# AI Stocks or Bitcoin: One Line, One Year Out

[![make.fun · u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![rank](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/gemarizkyu/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)
[![reward](https://make.fun/badge/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b/gemarizkyu/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-ai-stocks-or-bitcoin-one-line-one-year-out-c498642b)

A small deterministic Python program built for make.fun's
AI-stocks-versus-Bitcoin bounty. Running it writes one sharp
prediction to `entry.txt`: Bitcoin outperforms over the next
12 months because AI must earn back trillion-dollar capex,
while Bitcoin's fixed 21-million supply cannot dilute holders.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Determinism

The program writes the same fixed line on every run: no
randomness, no network access, no clock, no model calls.
Two runs produce byte-identical output within the
180-character gate, with the call and both assets asserted
in code before anything is written.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6?ref=yyra59b6)</sub>
