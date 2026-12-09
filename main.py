"""Write the one sentence debugging rule to /output/entry.txt."""

import os

RULE = (
    "When a bug will not reproduce, shrink the input to the smallest case "
    "that still fails, then change one thing at a time until the change "
    "that makes it pass names the cause."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
