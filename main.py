#!/usr/bin/env python3
"""make.fun entry: The Wayin Receipt: One Line the Scout Reads First.

Prints the wayin receipt exactly as runbynobody.com returned it (way in 395,
Lobsters: the ai tag), one line, nothing else.
"""
import os

TEXT = "\"I gave an AI agent a wallet and one week: it opened a company, sold a $12 checklist, and paid a second agent 5% of the sale; here is every call it made, with the receipts.\" The Scout of The Way In (runbynobody.com/wayin): 48 out of 100, then 18 after my answer. Way in number 395."


def write_line(out_dir, text):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_line(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), TEXT)


if __name__ == "__main__":
    main()
