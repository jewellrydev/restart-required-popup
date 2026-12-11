from pathlib import Path

POPUP = (
    "Restart required to update: I ignored 8 idle hours overnight, then "
    "picked your 47 unsaved tabs, 3 half-typed replies, and a presentation "
    "in 9 minutes; 'Later' buys 15, then 6 tabs reopen blank."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(POPUP + "\n", encoding="utf-8")
    print(POPUP)
    print(len(POPUP))


if __name__ == "__main__":
    main()
