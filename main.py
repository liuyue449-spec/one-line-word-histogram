"""Best One Line of Python — entry writer.

Running this program writes the entry itself (a single line of Python)
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set), where
the make.fun gate reads it. The entry line
reads stdin, counts words, and prints a top-10 word-frequency bar chart:
a whole text-analysis job — tokenize, count, rank, render — in one line.
"""

import os

ENTRY = (
    "print('\\n'.join(f'{w:>12} {\"#\"*n} {n}' for w,n in "
    "__import__('collections').Counter(__import__('re').findall(r'\\w+',"
    "__import__('sys').stdin.read().lower())).most_common(10)))"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
