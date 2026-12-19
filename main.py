"""Two Hours Late, One Perfect Excuse - make.fun one-liner entry."""

import os

LINE = "Boss, I woke up two hours late because my bed filed a formal complaint and won. On my way now."


def main():
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
