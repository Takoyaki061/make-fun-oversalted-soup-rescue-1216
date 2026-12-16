"""Save the Oversalted Soup.

Writes a rescue plan (at most 120 words, gate 1-780 chars) to
/output/entry.txt. Winner of the critique in CANDIDATES.md: real
dilution plus unsalted bulk, nothing thrown away.
"""

import os

# Revision after local grade (551 chars, 104 words, gate pass): say what
# happens to the ladled litre (nothing wasted) and finish with parsley
# for freshness, still inside 120 words.
TEXT = (
    "1. If the pot is full, ladle 1 litre into a second pan and keep it "
    "for tomorrow. Stir 750 ml hot water into the main pot.\n"
    "2. Add 400 g unsalted frozen vegetables or diced potato and carrot. "
    "Simmer 12 minutes, stirring twice.\n"
    "3. Stir in 200 g cooked unsalted rice or drained beans; simmer "
    "3 minutes. Taste.\n"
    "4. Off the heat, add 1 tablespoon lemon juice, 1 teaspoon sugar, "
    "2 tablespoons olive oil or cream and chopped parsley if you have "
    "it. Taste; add lemon by the teaspoon if needed.\n"
    "Why it works: extra water and unsalted bulk cut the salt in every "
    "spoonful, while acid and fat soften what remains."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 780, len(TEXT)
    assert len(TEXT.split()) <= 120, len(TEXT.split())
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(out, len(TEXT), "chars", len(TEXT.split()), "words")


if __name__ == "__main__":
    main()
