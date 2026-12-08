"""Solana Lowest Price entry: writes the one-line call to /output/entry.txt."""
from pathlib import Path

ENTRY = "$52.46: -13.5%, 74.17-29.3%, $61.17 dies <$62.94 double-top, 75% long, ETFs $0x4 sessions; $2.6M DEX longs $57.63 break>$1.1M 53.25-50>Dec5 low $53.02>BB $52.58-12c>Fri low $51.74."

def main() -> None:
    # Competition gate: the entry line must fit 1-180 characters.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 180"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
