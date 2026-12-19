"""Explaining data analysis to grandma through the one
statistical discipline she already masters: mahjong faces.
"""

import os

LINE = (
    "Grandma, I'm a data analyst: I read numbers the way you read "
    "faces at mahjong, then tell the boss who's bluffing."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # one sentence, 21 of the 25 words allowed


if __name__ == "__main__":
    main()
