#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza (round 2 entry).

Writes one short, deterministic pitch to /output/entry.txt.

Recipe math (checked, all standard supermarket values):
  - Dough: 250 g Greek yogurt (~25 g protein) + 200 g self-raising
    flour (~20 g protein) = 45 g protein before any topping.
  - Sauce: 120 g garlicky tomato sauce (~2 g protein).
  - Cheese: 120 g mozzarella (~29 g) + 40 g parmesan (~14 g).
  - Toppings: 120 g charred chicken breast (~37 g) + mushrooms and
    peppers to fill the pan (~2 g).
  - Total weight: 250 + 200 + 120 + 120 + 40 + 120 + 150 = 1000 g.
  - Total protein: ~129 g, stated as 130 g; a quarter is ~32 g.
"""

import os

PITCH = (
    "One kilo of pizza, 130 grams of protein - no powder, no compromise. "
    "The dough is 250g Greek yogurt kneaded into 200g self-raising flour: "
    "soft, chewy, already 45g of protein before the toppings. "
    "Spread it with garlicky tomato sauce, then 120g mozzarella that "
    "bubbles and browns, 40g salty parmesan, 120g charred chicken breast, "
    "mushrooms and peppers. Twenty-five minutes in a hot home oven and it "
    "comes out blistered and golden, the cheese pulling in strands - "
    "properly pizza, not a diet compromise. Cut it in four: every quarter "
    "is a 32g-protein meal. Bake it tonight. This pizza pulls its weight."
)


def main() -> None:
    text = PITCH.strip()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"pitch length {len(text)} outside 1-600 chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
