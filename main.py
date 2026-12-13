import os

LINE = (
    "I'm the fridge light: at 3 a.m. you're 'testing' your brother's cold "
    "garlic naan for staleness; he'll blame Dad at breakfast, who taught "
    "you that excuse."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
