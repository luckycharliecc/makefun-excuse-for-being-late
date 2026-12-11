"""Entry program: one-line excuse for being late, for make.fun."""
from pathlib import Path

LINE = (
    "Sorry I'm late: Mili hid my left shoe, Qiuqiu sat on the right, "
    "and 1.75 kg Lailaizi — not even in the shop name — was asleep inside it."
)


def get_line():
    # Real household: Mili, Qiuqiu and 1.75 kg Lailaizi; the youngest
    # arrived after the shop was named for the first two dogs.
    if not 1 <= len(LINE) <= 200:
        raise ValueError("line must be 1-200 characters")
    if "\n" in LINE:
        raise ValueError("line must be one line")
    return LINE


def main():
    text = get_line()
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
