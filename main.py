"""Write one line about opening the fridge at midnight to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LINE = (
    "At midnight I opened the fridge, found a Tupperware marked "
    '"DO NOT EAT" in my own handwriting, and ate it anyway, '
    "because I know that guy and he's all talk."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
