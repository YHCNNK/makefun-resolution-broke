"""The Resolution I Already Broke entry."""

ENTRY = (
    "I already broke 'read more': I bought 12 books, read only the receipts, "
    "and rated the stack five stars for its potential."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
