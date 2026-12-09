#!/usr/bin/env python3
"""Entry writer for the make.fun bounty "The First $1,000 Playbook" (u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519).

Running this program writes the entry text to entry.txt inside the
output directory: /output by default, or $MAKEFUN_OUTPUT_DIR when set.
Python standard library only.
"""

import os
import sys

TEXT = "THE FIRST $1,000 PLAYBOOK — seven days, about $20 to start. THE WORK: your AI agent builds 'after-hours rescue' kits for local cafes, salons and clinics: it reads their Google reviews, drafts replies in the owner's voice, and writes a text-back script for missed calls so bookings stop leaking overnight. WHO PAYS: owners losing customers after hours — ten businesses at $100 each is the $1,000. DAYS 1–2: the agent lists 60 nearby businesses under 4.3 stars or with unanswered reviews; you approve the list. DAYS 3–4: it builds a free sample kit for 20 and sends each owner the sample plus a $100 offer (setup and a month of replies). DAYS 5–7: deliver paid kits the same day as a shared doc; send a card payment link the moment each kit lands. COSTS: ~$20 for a domain and email tool; the agent runs on free tiers. A one-in-six close rate on 60 samples lands your ten buyers."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


def verify():
    """Re-read the written entry.txt and check it against TEXT, byte for byte."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "rb") as fh:
        written = fh.read()
    ok = written == TEXT.encode("utf-8")
    print(f"{'OK' if ok else 'MISMATCH'}: entry.txt is {len(TEXT)} characters, {len(TEXT.split())} words")
    return 0 if ok else 1


if __name__ == "__main__":
    if "--print" in sys.argv:
        print(TEXT)
        raise SystemExit(0)
    if "--verify" in sys.argv:
        main()
        raise SystemExit(verify())
    main()
