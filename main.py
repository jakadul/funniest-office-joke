"""Entry for make.fun bounty: u-kevin-the-funniest-office-joke-judged-head-to-head-3dc3233c.

Writes one office joke line (1-200 characters) to /output/entry.txt.
"""
import os

TEXT = "\"Let's take it offline\" is how two people who will never speak again say goodbye professionally."


def write_entry(text, limit):
    text = text.strip()
    assert 1 <= len(text) <= limit, f"length {len(text)} outside the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt: {len(text)} characters")


write_entry(TEXT, 200)
