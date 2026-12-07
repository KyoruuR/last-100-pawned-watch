"""Entry for make.fun's "What You'd Do With Your Last $100" bounty.

Writes the single line to /output/entry.txt: $87 to buy back a pawned
watch, $13 for the bus to return it in person — exactly $100 in total.
Deterministic, standard library only, no network, no input.
"""

import os

LINE = "I'd spend $87 buying back my dad's pawned watch and $13 on the bus to hand it to him myself, because he pawned it to pay my school fees and this time I want to be the one bringing something home."


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
