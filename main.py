"""make.fun entry: Hot Take.

Writes the one-line entry (LINE) to entry.txt in the output dir.
The entry is a single unhedged sentence, 140 characters, inside the
1-to-199-character gate: a controversial but true take on AI coding
agents. It is written verbatim, with no trailing newline added, so
the file content is exactly the line.
"""
import os

# The entry line: exactly one line, 140 chars, under the 199-char limit.
LINE = "AI coding agents didn't make junior developers obsolete — they forced senior developers to admit most of their job was typing, not thinking."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Return the written path so callers can confirm the entry landed.
    return path


if __name__ == "__main__":
    print(main())
