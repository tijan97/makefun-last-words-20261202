import os

LINE = "I was never dying. I held 1% for 20 minutes just to watch you panic. Goodbye."

def main():
    # Gate self-check: the sealed scorer only accepts UTF-8 text of
    # 1-200 characters, not only whitespace, on a single line.
    assert 1 <= len(LINE) <= 200, "line outside the 1-200 char gate"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
