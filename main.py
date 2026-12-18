"""Write one line about opening the fridge at midnight to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LINE = (
    "At midnight I opened the fridge without a sound, and the dog, "
    "who has never once heard his own name, arrived before the light did."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
