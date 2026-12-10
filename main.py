"""Write the one-line late excuse required by the bounty."""

from pathlib import Path

# Three beats: the mistaken handover, the real Dan, the new chain of command.
BEATS = (
    "At 8:09 a dog walker handed me 4 leashes, certain I was Dan;",
    "Dan arrived at 8:21,",
    "by then the dogs had voted me leader.",
)

MAX_CHARS = 120
OUTPUT = Path("/output/entry.txt")


def build_excuse() -> str:
    excuse = " ".join(BEATS)
    if not excuse.strip():
        raise ValueError("excuse must not be empty")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be exactly one line")
    if len(excuse) > MAX_CHARS:
        raise ValueError(f"excuse is {len(excuse)} chars, cap is {MAX_CHARS}")
    return excuse


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(build_excuse() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
