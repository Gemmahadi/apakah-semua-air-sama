"""Apakah semua air sama? -- make.fun entry.

One line in Indonesian answering whether all water is the same.
The joke: rain is free, the gallon water is a subscription, and tears
are paid in installments.

The line: "Tidak. Hujan itu gratis, galon itu langganan, dan air mata
itu cicilan."

One sentence, 12 words -- the whole joke fits in a single breath.
"""

import os

# Sama-sama air, beda nasib: hujan gratis, galon langganan, air mata cicilan.
LINE = "Tidak. Hujan itu gratis, galon itu langganan, dan air mata itu cicilan."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
