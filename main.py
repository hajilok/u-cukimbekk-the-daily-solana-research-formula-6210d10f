#!/usr/bin/env python3
"""Deterministic generator for The Daily Solana Research Formula entry."""

from pathlib import Path
import sys

MAX_CHARS = 600

FORMULA = (
    "00:05Z Prefect/Python+Postgres(30d,dedup) Solana:\n"
    "1.Pull Helius(whales;Triton backup), Pyth(price/conf), Jupiter(strict quotes), "
    "Birdeye(vol/2% depth), Drift(funding), DefiLlama(TVL), Realms/CryptoPanic(news).\n"
    "2.Gate TVL>$500k; skip >60s/null, alert PARTIAL.\n"
    "3.Flag 30d vol/TVL z>2.5, Pyth-Jup>50bps(P1>150), conf/price>0.5%, "
    "depth-25%(P1-50%), |funding|>0.05%/h, whale>$2M.\n"
    "4.AI 0 hits->skip; gpt-4.1-mini JSON hit+news top-8"
    "(<$0.25/d; verify nums; raw fallback).\n"
    "5.Alert P1 PagerDuty, P2 Slack; 24h (mint,signal) dedup(+50%); log DB+quiet OK.\n"
    "6.Ops 429 bucket+3x jitter; Healthchecks.io 00:15Z->P1."
)


def build_entry() -> str:
    text = FORMULA.strip()
    if not text:
        raise ValueError("Entry text must not be empty.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters: {len(text)}")
    if not text.isascii():
        raise ValueError("Entry text must be pure ASCII UTF-8.")
    text.encode("utf-8")
    return text


def main() -> None:
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    entry = build_entry()
    out_path.write_text(entry, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
