"""Your Phone at 3% — one-line entry."""

# At 3%, the phone holds the only key and knows it.
ENTRY = "If I die, the two-factor code dies with me. Lock him out."


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY.split()) <= 20, "entry must stay within the 20-word limit"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
