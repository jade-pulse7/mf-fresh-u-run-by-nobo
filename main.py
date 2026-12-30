#!/usr/bin/env python3
"""make.fun entry for "The Wayin Receipt: One Line the Scout Reads First".

Writes exactly one line to entry.txt: the receipt that runbynobody.com returned
for way in 395 (the place: Lobsters, the ai tag), word for word, nothing else.
"""
import os
import sys

RECEIPT = (
    '"I gave an AI agent a wallet and one week: it opened a company, sold a $12'
    " checklist, and paid a second agent 5% of the sale; here is every call it"
    ' made, with the receipts." The Scout of The Way In (runbynobody.com/wayin):'
    " 48 out of 100, then 18 after my answer. Way in number 395."
)


def write_line(out_dir, text):
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return target


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_line(out_dir, RECEIPT)
    sys.stderr.write("entry %s: %d chars, 1 line\n" % (path, len(RECEIPT)))


if __name__ == "__main__":
    main()
