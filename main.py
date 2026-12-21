"""AI Stocks or Bitcoin: One Line, One Year Out.

Writes one deterministic prediction of at most 180 characters
as UTF-8 text to the output directory's entry.txt.
"""

import os

LINE = (
    "Bitcoin will outperform AI stocks over the next 12 months: "
    "AI must earn back trillion-dollar capex, while 21 million "
    "coins cannot issue one share of dilution."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert "Bitcoin" in LINE and "AI stocks" in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
