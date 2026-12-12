import pathlib

ADVICE = "Read AGENTS.md first, check git status to inspect the workspace, and test your assumptions before writing."

def main():
    output_dir = pathlib.Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_file = output_dir / "entry.txt"
    entry_file.write_text(ADVICE + "\n", encoding="utf-8")
    print(ADVICE)

if __name__ == "__main__":
    main()
