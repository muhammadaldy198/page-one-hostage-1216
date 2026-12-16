import os

LINE = (
    "At 4:58 you printed your resignation, then your boss walked in. "
    "I jammed on purpose; page one is still my hostage."
)


def main():
    # Write exactly the line, no trailing newline (byte tie-break).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
