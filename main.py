import os

CARD = """MIDNIGHT CHILI-CRISP PEANUT NOODLES (8 min, 1 pot, for 1)

INGREDIENTS - ratio 2 : 1 : 2/3
85g instant ramen (toss seasoning) or 100g spaghetti
60g frozen peas (optional)
2 Tbsp (32g) peanut butter, 1 Tbsp (15ml) soy sauce
2 tsp rice vinegar or lime, 1 tsp sugar or honey
1-2 tsp chili crisp + oil, 1 garlic clove, grated
Swap: 1/2 tsp chili flakes + 1 tsp oil for the crisp.

METHOD
1. Boil 750ml water; ramen 3 min (spaghetti 9), peas last 60 sec.
2. Save 120ml noodle water before draining - it thins the sauce.
3. In your bowl, whisk sauce ingredients to a stiff paste.
4. Whisk in noodle water 1 Tbsp at a time (4-5 Tbsp) till glossy as double cream.
5. Drain, add noodles to bowl, toss 30 sec till coated. Eat now.

PRO TIP: Peanut sauce seizes grainy on dry noodles/direct heat; loosen first with starchy noodle water, off heat, for silk. Thickening mid-bowl? One spoonful revives it. Too salty? +1/2 tsp sugar, +1 tsp vinegar - not water.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()
