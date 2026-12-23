import os

# Your Phone at 3%: one English sentence, 140 characters or
# fewer, in the dying phone's own first-person voice. Calm
# opening, one exact resource left, petty twist in the final
# words: the last vibration is spent escaping under the fridge,
# where a charger cable and a human hand both arrive too late.
LINE = (
    "At 3%, I have one vibration left in me, and I plan to "
    "spend it sliding under your fridge."
)


def main():
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
