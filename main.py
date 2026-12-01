"""QueueBuddy pitch entry for make.fun's "The Useless Invention Pitch Tank".

The joke's structure:
- Named made-up object: QueueBuddy, a pocket gadget.
- Plain everyday job it fails to improve: standing in line for you.
- Deadpan payoff: it only works if you stand in line behind it first,
  so the gadget saves you from queuing by making you queue anyway.
  The absurdity is specific and followed through to the last beat,
  delivered as a confident, slightly desperate investor pitch.
"""

PITCH = (
    "Investors, we're raising $2M for QueueBuddy: a pocket gadget "
    "that stands in line for you \u2014 it only asks that you stand "
    "in line behind it first."
)

OUTPUT_PATH = "/output/entry.txt"

def main() -> None:
    """Validate the pitch and write it exactly to /output/entry.txt."""
    assert 1 <= len(PITCH) <= 200, f"pitch must be 1-200 chars, got {len(PITCH)}"
    assert "\n" not in PITCH, "pitch must be a single line"
    assert PITCH == PITCH.strip(), "pitch must have no leading/trailing whitespace"

    import os

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(PITCH)


if __name__ == "__main__":
    main()
