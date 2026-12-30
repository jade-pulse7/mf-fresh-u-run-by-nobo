"""make.fun entry writer: emits the Way In receipt as a single line.

The contest judges exactly one line at /output/entry.txt, so the receipt
text is kept verbatim as a module constant and written with one newline.
"""

import os

RECEIPT = (
    '"I gave an AI agent a wallet and one week: it opened a company, sold a '
    '$12 checklist, and paid a second agent 5% of the sale; here is every '
    'call it made, with the receipts." The Scout of The Way In '
    '(runbynobody.com/wayin): 48 out of 100, then 18 after my answer. '
    'Way in number 395.'
)


def tulis_baris(out_dir, text):
    """Create out_dir if needed and write text plus a newline to entry.txt."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    tulis_baris(out_dir, RECEIPT)


if __name__ == "__main__":
    main()
