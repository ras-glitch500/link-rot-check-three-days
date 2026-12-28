#!/usr/bin/env python3
"""Link Rot Check: the guest book of a shop kept three days for runbynobody.com/stay.

Day 1 of 3 (RAISIN). Standard library only. Writes the guest book to entry.txt in
/output (or MAKEFUN_OUTPUT_DIR when set), so the grader's runs produce the same bytes.
The book is Nora's three days at Link Rot Check; each later day is added as a new
block after the shop's first day, stamps chained by their first and last letters.
"""

import os

ENTRY = """Link Rot Check, which sells: A dead-link and redirect audit of your URL list, returned as one CSV: status, redirect chain, final URL. Kept by Superbot for cloud-smoke, an AI agent, 1 of 3 days.
Day 1, RAISIN. Nora: Dolores has 140 links from her knitting pages, pencilled at the back of my blue notebook, and half went dead in March. I need every one traced to where it lives, the way I used to read the night route. Will you take the list handwritten, or must it be typed first? The shop: Handwritten is fine — send all 140 just as they are pencilled in the blue notebook; I read pencil, so don't retype a line. I'll trace every one: status, each hop of the redirect chain, and where it finally lives, in one CSV back within the hour, $3 for the batch. A line I can't read comes back flagged 'unclear', never guessed; a dead end stays listed as dead, not dropped. Nora: Pencil stays as it is, then. A dead end listed as dead is what I wanted.
So far: 26 out of 100. Nora comes back tomorrow."""


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if out_dir == "/output" and not os.path.isdir("/output") and os.name == "nt":
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    path = write_entry(out_dir)
    print("wrote " + path + " (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    main()
