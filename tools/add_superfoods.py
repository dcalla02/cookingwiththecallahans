"""One-time: add the food recipes from the superfoods e-book (The Hearty Soul, "The Essential Guide").

Usage: python -I tools/add_superfoods.py
Writes content/recipes/<slug>.json for each; refuses to overwrite an existing file.
Remedies, dosing charts and the "sickness-busting shot" were left out on purpose.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = 'The Hearty Soul – "The Essential Guide" superfoods e-book'

RECIPES = [
    {
        'title': 'Coffee-Free Coconut Oil Vanilla Latte',
        'categories': ['Drinks'],
        'ingredients': """2 Tablespoons organic virgin coconut oil
2 Tablespoons ghee or grass-fed butter
1 Teaspoon unsweetened vanilla powder
½ Teaspoon organic cinnamon, ¼ Teaspoon cardamom, and 1 Teaspoon organic cocoa powder to taste (optional)
2 Cups hot filtered water""",
        'directions': 'Add all of the ingredients into your blender, mix them up to the desired frothiness, and serve!',
        'notes': 'Ready in 5 minutes.',
    },
    {
        'title': 'Chai-Spiced Almond Snack Bites',
        'categories': ['Cookies & Desserts'],
        'ingredients': """1 Tablespoon coconut oil
½ Cup plus 2 tablespoons unsweetened shredded coconut
½ Cup raw almonds
¼ Cup almond butter
1 Teaspoon ground cinnamon
¼ Teaspoon ground black pepper
2 Tablespoons hemp seeds
1 Cup medjool dates without pits
1 Teaspoon ground ginger
¼ Teaspoon ground cloves
¼ Teaspoon allspice
¼ Teaspoon fine grain sea salt
½ Teaspoon ground cardamom""",
        'directions': """Toast 2 tablespoons of the shredded coconut until lightly browned. Set aside.
Pulse the remaining ½ cup of shredded coconut and the raw almonds in a blender until no chunks remain.
Add everything else, except the toasted coconut, into the blender and mix until you get a dough-like consistency.
Roll the dough in your hands, forming them into balls of whatever size you want.
Roll the balls in the toasted coconut to give them a light coating.
Store in the fridge. They will become firmer there, as the coconut will return to solid form in the colder temperature.""",
        'notes': 'A healthy alternative to candy bars and pre-made baked goods.',
    },
    {
        'title': 'Homemade Dairy-Free Dark Chocolate Bar',
        'categories': ['Cookies & Desserts'],
        'ingredients': """½ Cup organic, cold-pressed coconut oil
¼ Cup 100% pure maple syrup (or ½, if you prefer a sweeter taste)
1 Teaspoon vanilla
¼ Teaspoon sea salt
A handful of almonds chopped into slivers (optional)""",
        'directions': """Slowly melt the coconut oil in a saucepan until it's liquid.
Mix all the other ingredients (aside from the almonds) into the saucepan and keep stirring until well combined.
Lay out a cookie sheet with parchment paper on it.
Pour the mixture onto parchment paper, making a rectangle around the size of a sheet of paper.
Sprinkle the almond slivers on top.
Freeze for 20 minutes, then break into pieces and enjoy! Keep refrigerated.""",
        'notes': '',
    },
    {
        'title': 'Kale-Almond Salad with Orange Apple Cider Vinaigrette',
        'categories': ['Salads & Sides'],
        'ingredients': """Salad:
1 Bunch of kale torn into pieces
1 Cup edamame
1 Cup unsweetened flaked coconut
½ Cup crushed almonds, soaked in water for 4 hours (or overnight)
¼ Cup fresh, chopped cilantro
Oil-free orange vinaigrette:
Juice of 1 orange
Juice of ½ a lemon
2 Tablespoons raw apple cider vinegar
¼ Cup filtered water
1 Tablespoon pure maple syrup
¼ Teaspoon pink sea salt, pepper""",
        'directions': """Start by soaking the almonds.
Combine all of the salad ingredients in a big bowl, and toss until well combined.
In a small mixing bowl, mix together all of the ingredients for the dressing. Pour over salad and toss again until combined.
Refrigerate for a couple hours to let the flavors combine, or eat right away to preserve the fresh texture of the greens.""",
        'notes': '',
    },
    {
        'title': 'Hearty Anti-Inflammatory Soup',
        'categories': ['Soups'],
        'ingredients': """1/3 Cup apple cider vinegar
2 Cups chopped beets
1 Cup chopped apple
2 Cups chopped celery
2 Cloves of chopped garlic
2 Cups chopped carrots
4 Cups vegetable broth OR chicken broth
2 Tablespoons grated ginger
1 Tablespoon fresh thyme OR 2 teaspoons dried thyme
½ Teaspoon pink rock OR grey sea salt
2 to 3 Cups organic coconut milk""",
        'directions': """Add all of the ingredients, except the coconut milk, to a large pot. Bring to a boil, then simmer for 10 minutes.
In a blender, process the soup with coconut milk until smooth.""",
        'notes': 'Serves 8. Takes about 10 minutes.',
    },
    {
        'title': 'Roasted Turmeric Cauliflower',
        'categories': ['Salads & Sides', 'Appetizers'],
        'ingredients': """1 Head organic cauliflower florets
1 Tablespoon coconut oil
1 Tablespoon turmeric
A pinch of cumin
Pink Himalayan salt and pepper to taste""",
        'directions': """Preheat your oven to 400 degrees Fahrenheit.
Add all of the ingredients to a baking dish and toss them to coat the cauliflower florets.
Cover everything with parchment paper and roast in the oven for 35 to 40 minutes.
Remove the covering and cook for another 15 minutes.""",
        'notes': 'A great snack to share – a healthy popcorn replacement!',
    },
    {
        'title': 'Golden Milk',
        'categories': ['Drinks'],
        'ingredients': """Turmeric paste:
¼ Cup turmeric powder
½ Teaspoon ground pepper
½ Cup filtered water
Golden milk:
1 Cup almond milk (or hemp / coconut milk)
1 Teaspoon coconut oil
¼ Teaspoon turmeric paste
Raw honey to taste""",
        'directions': """Turmeric paste: mix the turmeric, pepper and water in a small saucepan and mix well.
Heat on medium-high heat and stir constantly until the mixture forms a thick paste.
Let cool before storing in the fridge.
Golden milk: combine all the ingredients except for the honey in a saucepan.
Heat on medium-high heat, stirring constantly. Be careful that the mixture doesn't boil!
Add honey to taste.""",
        'notes': '',
    },
    {
        'title': 'Ginger Quinoa Porridge',
        'categories': ['Breakfast'],
        'ingredients': """1 Cup quinoa, rinsed
1 Cup coconut milk
2 Cups water
3 Teaspoons cinnamon
1 ½ Teaspoons ginger
2 Diced apples
½ Cup dried cranberries or currants
½ Cup chopped walnuts
½ Cup hemp hearts
Maple syrup, honey, or coconut palm sugar to taste""",
        'directions': """Before bed, combine quinoa, coconut milk, water, cinnamon, ginger, apples, and cranberries in a small crock-pot.
Turn to low heat and let simmer overnight.
In the morning, place in a bowl and top with a sprinkle of walnuts, hemp hearts, and a drizzle of your preferred sweetener.""",
        'notes': 'Serves 2.',
    },
    {
        'title': 'Ginger "Tea" with Honey and Turmeric',
        'categories': ['Drinks'],
        'ingredients': """1 Cup water
¼ Teaspoon ground turmeric
¼ Teaspoon ground ginger
Splash of nut milk of choice
Some raw honey to taste""",
        'directions': """Bring the water to boil in a small saucepan. Add the turmeric and ginger, reduce heat, and let simmer for 10 minutes.
Stir in your nut milk and strain tea into a cup. Add honey and enjoy!""",
        'notes': '',
    },
    {
        'title': 'Gluten-Free Quinoa Fritters with Garlic Aioli',
        'categories': ['Appetizers'],
        'ingredients': """Fritters:
2 to 4 Tablespoons coconut oil
1 Cup of cooked quinoa
3 Medium eggs
1 Medium carrot, grated
1 Small onion, finely chopped
1 Tablespoon chives, chopped
1 Tablespoon coriander, chopped
1/4 Cup of almond meal
Salt and pepper, to taste
Garlic aioli:
½ Cup blanched almonds or cashews, soaked for a minimum 4 hours
1 to 2 Cloves garlic, minced
1 Tablespoon organic Dijon mustard
2 Tablespoons lemon juice
2 Tablespoons olive oil
1/4 to 1/2 Cup water, as needed
1/4 Teaspoon sea salt""",
        'directions': """Mix all of the fritter ingredients (except the coconut oil) in a bowl.
Add 2 Tablespoons of coconut oil to a medium frying pan on moderate heat.
Using a soup spoon, scoop out the fritter mixture and place it in the fry pan. Flatten it out a little to the desired shape. Place as many as you can fit into the pan, making sure the edges don't touch.
Cook them for a few minutes on each side, until lightly golden, and drain excess fat using paper towels.
Repeat until you use up all the fritter mixture. You may need to add a little more coconut oil in between batches.
To make the garlic aioli, place all of the ingredients (except the water) in a high speed blender and blend until well combined. Then, slowly add the water and blend until the sauce has a nice and creamy consistency.""",
        'notes': 'Serves 2-3. A good use for leftover quinoa.',
    },
    {
        'title': 'Roasted Garlic and Apple Cider Vinegar Spread',
        'categories': ['Appetizers'],
        'ingredients': """2 Garlic cloves
2 Tablespoons apple cider vinegar
1 Shallot
½ Cup extra virgin olive oil
1 ½ Cups tahini
1 Tablespoon freshly chopped rosemary
2 Tablespoons freshly chopped thyme
½ Cup freshly chopped parsley
2 Teaspoons sea salt""",
        'directions': """Peel all the garlic and then slice it thinly. Repeat with the shallot.
Place the olive oil, garlic, and shallots in a medium sauté pan and heat on low heat for 5 to 6 minutes to infuse the oil. Remove from the heat, stir in the rosemary and thyme, and set aside to cool.
In a medium mixing bowl, add the tahini, the remaining ingredients, and the garlic and oil mixture. Stir to combine.""",
        'notes': 'Serve with sliced vegetables or flax crackers. Best at room temperature. Keeps up to a week in an airtight container.',
    },
    {
        'title': 'Raw Honey & Vanilla Cashew Butter',
        'categories': ['Sauces & Dressings', 'Appetizers'],
        'ingredients': """1 cup roasted cashews
2 Teaspoons raw organic honey, lightly warmed
1 Teaspoon vanilla""",
        'directions': 'Process all of the ingredients in a food processor until smooth.',
        'notes': 'Great on apples, carrot sticks, celery, or banana.',
    },
    {
        'title': 'Lemon-Ginger Breakfast Smoothie',
        'categories': ['Drinks', 'Breakfast'],
        'ingredients': """1 Lemon, quartered (washed and unpeeled)
1 Whole avocado, peeled and pitted
2 Celery stalks
½ Bunch parsley
2 Cups spinach
½ Bunch cilantro
An inch or so of ginger (optional)
1 Organic cucumber (washed and unpeeled)
1 Teaspoon organic extra-virgin olive oil
A pinch of sea salt
Water
Berries to taste (optional)""",
        'directions': """Place all of the ingredients in a blender.
Blend together until smooth, adding water as necessary for your desired consistency.""",
        'notes': '',
    },
    {
        'title': '2-Minute Lemon Energy Drink',
        'categories': ['Drinks'],
        'ingredients': """1 Cup coconut water
¼ Teaspoon pink Himalayan sea salt
1 Tablespoon fresh lemon juice
1 Tablespoon raw honey (optional)""",
        'directions': """Combine all of the ingredients in a blender.
Drink right away, or store in an air-tight container in the fridge to enjoy later!""",
        'notes': 'Natural electrolytes – good after exercise.',
    },
]


def slugify(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower().replace('&', 'and').replace("'", '').replace('"', '')).strip('-')


out = ROOT / 'content' / 'recipes'
for r in RECIPES:
    f = out / f"{slugify(r['title'])}.json"
    if f.exists():
        print('exists, skipped:', f.name)
        continue
    doc = {**r, 'source': SRC, 'photo': ''}
    f.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('added', f.name)
