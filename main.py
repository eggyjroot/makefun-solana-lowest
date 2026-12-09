"""Solana Lowest Price entry: writes the one-line call to /output/entry.txt."""
from pathlib import Path

ENTRY = "$52.46: -13.0%, 74.17-29.3%, $61.16 caps under $62.94 double-top, 75% long, ETF -$12.2M Dec8; $58.54 break>$2.6M $57.63>$10M 53.54-84>Dec5 $53.02>BB $52.58-12c>Dec4 $52.10."

def main() -> None:
    # Competition gate: the entry line must fit 1-180 characters.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 180"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
