from pathlib import Path

TEXT = "The outage happened because the backup server got promoted to production, read its own job description, and quit on the spot."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
