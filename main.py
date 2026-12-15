"""Quick Fix, Three Days Later: write one status line to entry.txt."""

import os

ENTRY = (
    "Day 3 of my quick fix for a tooltip typo: the tooltip now has a "
    "migration plan, a feature flag, a rollback script, and its own "
    "daily standup. Anyway — shipped ✅"
)


def validate(text: str) -> None:
    """Enforce the gate locally: 1-280 characters, one non-blank line."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single status line")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
