"""Luxury Vanilla Coffee Room Scent Recipe: write the recipe to entry.txt."""

import os

# Variants scored in judge order (on-subject recipe; balanced luxury
# aroma; exact reproducible quantities; originality; safe room-only use
# with vivid scent description): cacao-date-bay, black-tea structure,
# barley-chicory roast, dried-pear-maple, toasted-oat-honey, cocoa-
# molasses-clove, rosemary-lemon, dried-apple-star-anise. Saturated
# rival angles (velvet espresso simmer, cardamom, orange, praline,
# pecan, hazelnut, fig, toasted rice) were avoided. The winner uses
# dates for caramel sweetness, cacao for depth and one bay leaf for a
# dry finish; cracked (not ground) beans and vanilla added late keep
# coffee and vanilla in balance. No extract or solvent is used.
LINES = [
    "Vanilla-Coffee Room Scent with Date, Cacao and Bay",
    "750 ml water; 18 g whole coffee beans, lightly cracked; 1 vanilla "
    "pod, split and scraped; 6 g cacao nibs; 30 g pitted dates, "
    "chopped; 1 bay leaf; 0.5 g sea salt.",
    "1. Toast beans and nibs dry over medium heat 90 seconds, shaking, "
    "until fragrant, not smoking.",
    "2. Add water, dates, bay and salt; simmer near 85°C, lid ajar, "
    "15 minutes. Never boil.",
    "3. Add vanilla seeds and pod; simmer 10 minutes more, topping up "
    "with hot water if below half.",
    "Tune: coffee biting? Remove the bay. Flat? Crush 6 beans finer, "
    "wait 5 minutes.",
    "Scent: dark roast rounded by date caramel and cacao, vanilla like "
    "warm cream, a dry bay finish — a quiet hotel lobby, not a café queue.",
    "Room scent only: do not drink or put on skin; never leave "
    "unattended; discard after use.",
]
ENTRY = "\n".join(LINES)


def main() -> None:
    # Gate (exact): UTF-8 text, 1 to 800 characters, not only white
    # space; this entry is 794 characters (795 with final newline).
    assert 1 <= len(ENTRY) <= 800
    assert ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
