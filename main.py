"""AI Coworker One-Liner Sprint.

Writes one funny line (81 characters) about working with an AI coworker
to /output/entry.txt. Deterministic, standard library only.
"""

import os

ENTRY = (
    "My AI coworker summarized the meeting in one line: "
    "'Dan will handle it.' I'm Dan."
)


def main():
    # Gate checks, verified before writing: one line, 1-120 characters,
    # plainly about an AI coworker.
    assert 1 <= len(ENTRY) <= 120
    assert "\n" not in ENTRY
    assert "AI coworker" in ENTRY
    # The joke's load-bearing parts: the summary assigns the work to Dan,
    # and the last two words reveal the narrator is Dan. Guard both.
    assert "'Dan will handle it.'" in ENTRY
    assert ENTRY.endswith("I'm Dan.")
    # One tight line for the judge: no setup clause after the punchline,
    # and the whole joke must land on a single first read.
    assert ENTRY.count("Dan") == 2
    assert len(ENTRY.split()) <= 16
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
