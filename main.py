import os
from pathlib import Path


def wallet_day_after_payday_line():
    """The wallet's own honest confession, one day after payday."""
    return (
        "I survived payday for exactly 26 hours \u2014 then rent took half, "
        "a Rp500,000 wedding envelope took my dignity, and one Rp68,000 "
        "celebratory latte took the rest."
    )


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        wallet_day_after_payday_line() + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
