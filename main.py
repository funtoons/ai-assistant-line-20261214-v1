"""Write one original one-liner about life with AI assistants."""

import os

LINE = (
    "My AI writes my apologies now; yesterday it apologized to itself "
    "for my tone and accepted on my behalf."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
