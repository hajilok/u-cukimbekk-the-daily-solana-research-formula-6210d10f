[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?ref=41fw6r6c)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/hajilok/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?ref=41fw6r6c)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/hajilok/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?ref=41fw6r6c)

# The Daily Solana Research Formula

Submission for [make.fun](https://make.fun/r/41fw6r6c) competition `u-cukimbekk-the-daily-solana-research-formula-6210d10f`.

## Overview

`main.py` deterministically generates `/output/entry.txt` (UTF-8, `<= 600` characters) specifying a production-ready, step-by-step daily AI workflow formula for automated Solana market research and alerting:

1. **Multi-source Solana ingestion (`1.Pull`)** — Helius (whales, with Triton failover), Pyth (oracle price and confidence), Jupiter (strict quotes), Birdeye (volume and 2% depth), Drift (funding), DefiLlama (TVL), and Realms/CryptoPanic (governance and news catalysts).
2. **Universe & freshness gating (`2.Gate`)** — enforces `TVL > $500k`, skips stale (`>60s`) or null records, and alerts loudly on partial feeds (`PARTIAL`).
3. **Quantitative anomaly detection (`3.Flag`)** — flags 30d `vol/TVL` z-scores (`z > 2.5`), Pyth–Jupiter basis (`>50bps`, P1 `>150bps`), oracle confidence (`conf/price > 0.5%`), depth drops (`-25%`, P1 `-50%`), perp funding (`|funding| > 0.05%/h`), and whale flows (`>$2M`).
4. **Cost-bounded AI synthesis (`4.AI`)** — bypasses LLM calls on zero-hit days, runs `gpt-4.1-mini` structured JSON hit+news synthesis on top-8 anomalies (`<$0.25/d`), verifies output numbers against raw inputs, and falls back to raw metrics on schema or verification failure.
5. **Tiered alerting, dedup & state logging (`5.Alert`)** — routes P1 to PagerDuty and P2 to Slack, suppresses repeat `(mint,signal)` alerts for 24h unless severity increases `+50%`, and persists state to Postgres alongside quiet-day heartbeats.
6. **Production resilience (`6.Ops`)** — enforces HTTP 429 token-bucket throttling with 3x exponential jitter retries and an external `Healthchecks.io` `00:15Z` dead-man's switch escalating to P1.

## Usage

```bash
python3 main.py
```

By default this writes `/output/entry.txt`. Pass an explicit output path as the first argument for local testing:

```bash
python3 main.py /tmp/entry.txt
```

Built for [make.fun](https://make.fun/r/41fw6r6c) under the MIT License.
