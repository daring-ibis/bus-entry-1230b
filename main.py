from pathlib import Path

sentence = (
    "You waved, but a man in row four was midway through his divorce, "
    "so I drove past your stop to hear who got the house."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(sentence, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
