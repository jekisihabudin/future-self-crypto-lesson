"""Entry for make.fun bounty "Letter to Your Future Self: One Crypto Lesson".

Writes one short letter, a single line, to /output/entry.txt.
The letter is about one real lesson: chasing a pumping Solana meme coin,
buying the top, and learning patience the expensive way.
"""

from pathlib import Path

LETTER = (
    "Dear future me \u2014 remember the night you chased a Solana meme coin "
    "pumping 10x, bought the top, and watched it bleed to nothing while the "
    "chart you trusted kept falling? That loss taught you the chart never "
    "owes you anything. Now you set your exit before you enter, and you let "
    "the next pump pass without you. Stay patient. Love, me from December 2026."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LETTER, encoding="utf-8")
    print(f"Wrote {len(LETTER)} characters to {out}")


if __name__ == "__main__":
    main()
