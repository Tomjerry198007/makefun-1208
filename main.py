from pathlib import Path

TEXT = """Shelf Life
You run a corner shop where every item expires, every customer lies, and the freezer has opinions.
Restock shelves, haggle with suppliers, and talk the freezer out of another midnight rebellion.
Every run reshuffles the suppliers, the lies, and the freezer's mood — no two shops go bankrupt the same way."""

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
