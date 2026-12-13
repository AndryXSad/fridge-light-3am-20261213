"""Your Fridge Light Saw Everything at 3 A.M.

Prints one line (160 characters or fewer) spoken by the fridge light
at 3 a.m.: the leftover being eaten, the excuse mumbled mid-bite,
who gets blamed at breakfast, and a final clause that turns it.
"""

import os

LINE = (
    "3 a.m.: cold rotisserie chicken, eaten by hand, "
    "'just the skin, doesn't count.' By breakfast, the cat did it. "
    "The cat died in March. I light his alibi anyway."
)


def main() -> None:
    # The gate takes 1-160 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 160 and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
