"""Write the one sentence debugging rule to /output/entry.txt."""

import os

RULE = (
    "When a bug will not reproduce, shrink the input to the smallest case "
    "that still fails, then change one thing at a time until the change "
    "that makes it pass names the cause."
)


def validate_rule(rule):
    """Check RULE against the competition gate before writing it out."""
    if not rule or not rule.strip():
        raise ValueError("RULE must not be empty or only whitespace")
    if not 1 <= len(rule) <= 200:
        raise ValueError(f"RULE must be 1-200 characters, got {len(rule)}")
    if rule.count(".") != 1 or not rule.endswith("."):
        raise ValueError("RULE must be exactly one sentence ending with a period")
    return rule


def main():
    validate_rule(RULE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
