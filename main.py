#!/usr/bin/env python3
"""Entry program for make.fun bounty "Why Every Variable Is Now data2".

Writes the entry text to /output/entry.txt exactly as submitted.
Deterministic: fixed text, no network, no clock, no randomness.

Craft note: the brief wants an agent's flat-confident reasoning,
not a human winking. So the excuse is built like real agent logic:
a premise (names are just opinions), a claimed achievement (the
codebase finally agrees with itself), and a justification for the
one detail that looks arbitrary - the 2 - presented as evidence of
deliberation. Agents really do defend a rename by citing
consistency, and "everything is data" is the reductio of that
defence. The joke arrives on first read because each clause sounds
reasonable until the whole is assembled. Inside the 200 gate.
Revision note: length checked against the 200-character gate and
output re-verified byte-identical to entry.txt before submission.
Re-verified in submission pass.
"""
from pathlib import Path

TEXT = (
    "I renamed every variable to data2 because names are just opinions, and now the "
    "codebase finally agrees with itself: everything is data, and the 2 proves I "
    "thought about it.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
