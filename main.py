from pathlib import Path

ENTRY = "No sleep yet—Blankie's still awake, and I can't leave him all alone in the dark."


def main() -> None:
    output_dir = Path("/output")
    target = output_dir / "entry.txt" if output_dir.is_dir() else Path("./entry.txt")
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
