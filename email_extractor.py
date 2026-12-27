"""
Email Extractor

Reads a text file, pulls out every email address it can find, and saves the
unique ones to another file.

    python email_extractor.py notes.txt
    python email_extractor.py notes.txt found.txt
"""

import re
import sys

# Rough shape of an address: something@domain.tld
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

DEFAULT_OUTPUT = "emails.txt"


def extract(text):
    """Return the unique addresses and how many duplicates were dropped."""
    seen = set()
    addresses = []
    duplicates = 0

    for match in EMAIL.finditer(text):
        # A match often carries the punctuation sitting next to the address,
        # like the comma in "mail me at x@y.com, thanks".
        address = match.group(0).strip(".,;:'\"()<>[]")

        key = address.lower()
        if key in seen:
            duplicates += 1
            continue

        seen.add(key)
        addresses.append(address)

    return addresses, duplicates


def save(addresses, path):
    with open(path, "w", encoding="utf-8") as file:
        for address in addresses:
            file.write(address + "\n")


def main():
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print("Usage: python email_extractor.py <input file> [output file]")
        sys.exit(1)

    source = sys.argv[1]
    target = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_OUTPUT

    try:
        with open(source, encoding="utf-8", errors="ignore") as file:
            text = file.read()
    except OSError as error:
        print(f"Could not read {source}: {error}")
        sys.exit(1)

    addresses, duplicates = extract(text)

    if not addresses:
        print("Nothing found. That file has no email addresses.")
        return

    try:
        save(addresses, target)
    except OSError as error:
        print(f"Could not write {target}: {error}")
        sys.exit(1)

    print(f"Found {len(addresses)} address(es).")
    if duplicates:
        print(f"Skipped {duplicates} duplicate(s).")
    print(f"Written to {target}")


if __name__ == "__main__":
    main()
