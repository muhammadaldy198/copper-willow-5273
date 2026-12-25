"""Mirror-revenge rebuild: named thief, dated transgression, payback last."""

import os

LINE = "Mark stole your cake Tuesday; at 2 a.m. I stole your snacks back."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
