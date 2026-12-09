#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one short plan (<=900 characters) for making $1,000 in the first
week with an AI agent to /output/entry.txt. Deterministic: the same bytes
on every run. Standard library only, no network, no input files.
"""

import os

ENTRY = (
    "Day 1: pick one service \u2014 set up an AI missed-call text-back for "
    "local dentists and plumbers. Your agent finds 200 nearby clinics on "
    "Google Maps, pulls owner names and emails, and drafts a short pitch: "
    '"I install a text-back that answers missed calls in 30 seconds \u2014 '
    "$200 setup, $49 a month.\" Clinics miss a third of calls, so the pitch "
    "names a loss they already feel. Days 2-3: send 50 emails a day, each "
    "personalised by the agent; expect about 10 replies, 5 calls, 2-3 "
    "buyers \u2014 most say no, that is the plan. Days 4-7: for each buyer "
    "the agent builds the flow in a free tool, tests it on the owner's own "
    "phone, then invoices $200 by card link before handover, paid the same "
    "day. Cost to start: $0 \u2014 free agent tier, free forms and payment "
    "links. Math: 5 setups x $200 = $1,000, plus 5 x $49 a month recurring. "
    "Start today: list 20 clinics near you and let the agent draft the "
    "first 10 emails."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 900, f"entry is {len(text)} chars, must be 1-900"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Self-check: read the file back and confirm it holds exactly the
    # intended bytes, so a silent write failure can never pass unnoticed.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == text.encode("utf-8"), "written bytes differ from ENTRY"
    print(f"wrote {OUTPUT_PATH} ({len(text)} characters, verified)")


if __name__ == "__main__":
    main()
