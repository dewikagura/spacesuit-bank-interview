# Worst Advice — one confessional line, written to /output/entry.txt
import os

LINE = (
    '"Dress for the job you want," Dad said, so I wore a spacesuit '
    "to my bank interview; security escorted me back to Earth."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
