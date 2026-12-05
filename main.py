"""Route C entry: the production-database excuse as an incident-ticket update.

The joke is the gap between the bloodless form and the catastrophe: a formal
incident update ("Incident INC-0001 update") that immediately confesses the
blurted truth ("I ran the migration against prod"), then escalates the ticket
to the one person who can fix it -- the speaker -- with an ETA of never.
The bureaucratic frame does the misdirection; the confession does the laugh;
"ETA never" closes it, so the punchline arrives inside the single line.
"""

import os

LINE = "Incident INC-0001 update: the database is unavailable because I ran the migration against prod. Escalating to myself, ETA never."

# Sealed gate: the entry must be UTF-8, 1-140 chars, and not only whitespace.
assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry violates the sealed gate"

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
