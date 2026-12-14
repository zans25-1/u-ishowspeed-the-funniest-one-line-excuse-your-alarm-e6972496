"""Write one deterministic alarm-clock excuse line to entry.txt."""

import os

LINE = (
    "I did ring at seven — you swatted me into the laundry basket, "
    "so I spent the morning face-down in your gym socks, technically a hostage."
)


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
