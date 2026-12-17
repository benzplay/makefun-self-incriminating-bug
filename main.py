"""Self-Incriminating Bug Lines entry.

Writes one bug-report subject line to /output/entry.txt. The reporter
complains about the app while accidentally confessing that the fault
is entirely their own.
"""

import os

ENTRY = (
    "Doorbell app keeps alerting me about a suspicious man "
    "watering my plants at dawn in my dressing gown."
)


def main() -> None:
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= 200, len(entry)
    assert "\n" not in entry
    assert entry.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
