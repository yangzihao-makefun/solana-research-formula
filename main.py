import os

# Daily Solana research: read price, flows, catalysts, sentiment; act on agreement.
TEXT = """Daily Solana loop, 08:00 UTC. Read: 1) SOL price, funding, open interest; 2) active addresses, DEX volume, stablecoin supply, top-wallet flows (Helius/Solscan); 3) unlocks, governance, client releases; 4) mention velocity vs 7-day median.
Score signals -2..+2; act only when price, flow and catalyst agree (total >= 4 or <= -4), else log 'no trade' and why. Alert on funding beyond +/-0.05%/8h, DEX volume 2x median, or a top-50 wallet moving >$5M; deduplicate 6h with source attached.
One brief daily: regime, top 3 signals with numbers, invalidation, yesterday's call graded. Silence is data."""


def entry_text():
    return TEXT


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
