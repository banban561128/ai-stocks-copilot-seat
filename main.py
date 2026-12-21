"""The Seat Renews — entry for "AI Stocks or Bitcoin: One Line, One Year Out".

Argument structure
------------------
1. Explicit side-taking: the sentence does not hedge. It names a winner
   (AI stocks) and a loser (Bitcoin) in the first clause, so a judge
   knows the position before the reasoning even starts.
2. Twelve-month anchor: "over the next 12 months" matches the contest's
   one-year horizon exactly, turning a vague market opinion into a
   claim that can actually be settled on a date.
3. The mechanism — a $30-a-month Copilot seat renews even when nobody
   tweets about it: recurring subscription revenue is quiet, contractual,
   and compounding, while crypto momentum is loud, social, and
   reflexive. The contrast is between cash that arrives on a billing
   cycle and attention that arrives on a feed. Seats renew in silence;
   hype needs an audience every day.

The program validates the entry (single line, no leading/trailing
whitespace, 1-180 characters), writes it to /output/entry.txt, reads
it back, re-validates the round-tripped text, and prints it.
"""

import os
import sys

ENTRY = "AI stocks will beat Bitcoin over the next 12 months because a $30-a-month Copilot seat renews even when nobody tweets about it."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 180


def validate_entry(text: str) -> str:
    """Return `text` unchanged if it is a valid one-line entry.

    Rules: must be a string, must not contain line breaks, must have
    no leading or trailing whitespace, and must be 1-180 characters
    long. Raises ValueError with a specific reason otherwise.
    """
    if not isinstance(text, str):
        raise ValueError(f"entry must be a string, got {type(text).__name__}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no line breaks)")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    return text


def audit_position(text: str) -> dict[str, bool]:
    """Verify the call is unhedged and the mechanism is present.

    Both assets must be named, the winner must come first, the
    horizon must read 12 months, and the $30 seat renewal must be
    the stated reason; a hedged rewrite would fail the brief.
    """
    checks = {
        "names_ai_stocks": "AI stocks" in text,
        "names_bitcoin": "Bitcoin" in text,
        "winner_first": text.index("AI stocks") < text.index("Bitcoin"),
        "one_year_horizon": "next 12 months" in text,
        "renewal_mechanism": "$30-a-month Copilot seat renews" in text,
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise ValueError(f"Position audit failed: {', '.join(failed)}")
    return checks


def char_budget_report(text: str) -> str:
    """Summarise how much of the character budget the entry uses."""
    used = len(text)
    remaining = MAX_CHARS - used
    words = len(text.split())
    pct = used / MAX_CHARS * 100
    return (
        f"budget: {used}/{MAX_CHARS} chars ({pct:.1f}%), "
        f"{remaining} remaining, {words} words"
    )


def main() -> int:
    entry = validate_entry(ENTRY)
    audit_position(entry)

    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        read_back = f.read()

    # The file holds the entry plus one terminating newline; strip only
    # that newline, then re-validate the exact round-tripped text.
    if read_back.endswith("\n"):
        read_back = read_back[:-1]
    validate_entry(read_back)
    if read_back != entry:
        raise ValueError("read-back entry does not match the original entry")

    print(read_back)
    print(f"({char_budget_report(read_back)}, written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
