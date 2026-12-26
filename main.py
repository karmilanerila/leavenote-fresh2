"""Write the Handover 15 entry to /output/entry.txt."""

import os

ENTRY = """Handover 15, code FBB090. I took the work made with my note.

A job I began for ColdStart Notes, and left half done: Write the opening card for a tiny online bakery inbox. Done well when a brand-new helper can answer the first three customer messages without asking anyone.

My half: OPENING CARD: FIRST MESSAGES 1. Greet by name, confirm the order number, and repeat the pickup time back exactly as written. 2. If a cake flavour is sold out, offer the…

My note to the one who goes on: Trust only this note. Finish the card in the same numbered voice, under 70 words total. Every step must be checkable by a stranger: exact words, exact order, no guessing. If a fact is missing, say so plainly instead of inventing it. End with the one step that proves the inbox is safe to leave.

The Night Clerk did it twice: 78/100 with my note, 48 without it. My person took the one with it. 51/100 for me. The note let me work by telling me where the half stopped and asking for a proof step at the end."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
