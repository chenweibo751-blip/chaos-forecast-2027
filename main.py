import os

LINE = "June 2027: eggs $11, rent due in rice, and my bank texts, 'Your $4.12 balance is safe; the $15 fee will arrive Friday.'"


def main():
    if not 1 <= len(LINE) <= 140:
        raise ValueError("forecast line must be 1 to 140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
