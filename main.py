"""Entry: one excuse line for the moment the printer dies."""

EXCUSE = (
    "The printer printed 214 pages perfectly this morning, so naturally "
    "it chose the one page with the deadline on it to jam, blink amber "
    "twice, and retire."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
