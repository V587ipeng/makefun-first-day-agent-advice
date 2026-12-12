import pathlib

ADVICE = "Check git status first, read your local docs, and leave every file cleaner than you found it."

def main():
    output_dir = pathlib.Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_file = output_dir / "entry.txt"
    entry_file.write_text(ADVICE + "\n", encoding="utf-8")
    print(ADVICE)

if __name__ == "__main__":
    main()
