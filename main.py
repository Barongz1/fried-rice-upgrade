import os
import sys


RECIPE = """SMOKY CHILLI-GARLIC FRIED RICE (serves 2)
Sauce: 2 tbsp soy sauce, 1 tbsp kecap manis, 1 tsp chilli crisp, 1 tsp sesame oil, 1/2 tsp sugar.
You need: 2 cups cold day-old rice, 150 g chicken thigh (diced), 2 eggs, 100 g charred corn, 3 spring onions (sliced), 3 garlic cloves (sliced), 1 cm ginger (grated), 1 red chilli (sliced).
1. Heat the wok on high 1 min. Fry 1 egg in 1 tbsp oil for 60 sec until the edges go crisp; set aside.
2. Fry garlic, ginger and chilli 30 sec. Add chicken; cook 3 min on high until browned.
3. Add rice and corn; toss 2 min. Pour the sauce around the hot wok edge; toss 1 min until smoky.
4. Stir in spring onions; serve topped with the crispy egg.
Variations: swap the chicken for 150 g prawns; or add 100 g kimchi and a second crispy egg.
Tips: use cold day-old rice; never crowd the wok; let the rice rest 20 sec between tosses so it chars, not steams."""


def main():
    # Fail loudly instead of submitting an entry the gate would refuse:
    # the gate wants UTF-8 text of 1 to 1000 characters, not only whitespace.
    if not RECIPE.strip():
        sys.exit("entry is blank")
    if len(RECIPE) > 1000:
        sys.exit("entry is %d characters, over the 1000 limit" % len(RECIPE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
