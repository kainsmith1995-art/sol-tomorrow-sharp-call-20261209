from pathlib import Path


CALL = (
    "SOL will close at $154.00 on Thursday, December 10, as basis traders unwind crowded shorts, "
    "forcing market makers to buy spot into the close."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(CALL.strip(), encoding="utf-8")


if __name__ == "__main__":
    main()
