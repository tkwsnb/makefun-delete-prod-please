from pathlib import Path

APOLOGY_PREFIX = "Please accept my deepest apologies"
INCIDENT_SUMMARY = (
    "I have deleted production, backed up my regret in triplicate, "
    "and left staging untouched as a small, useless apology gift."
)
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry_text() -> str:
    return ": ".join((APOLOGY_PREFIX, INCIDENT_SUMMARY))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(build_entry_text().encode("utf-8"))


if __name__ == "__main__":
    main()
