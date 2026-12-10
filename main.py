"""Letter to Your Future Self: One Crypto Lesson. Writes the entry line to /output/entry.txt."""
import os
LINE = "Dear future me: the coin was never the lesson, position size was. You survived every crash you sized for and nearly died on the one trade you called can't lose. Keep cash, write the thesis before buying, and if you cannot explain who pays you and why, you are the exit liquidity. Love, the version of you who learned it the expensive way."
def main() -> None:
    line = LINE.strip()  # single gated line
    assert 1 <= len(line) <= 500, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
