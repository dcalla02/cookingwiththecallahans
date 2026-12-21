"""Hand-cleaned versions of recipes the parser can't structure on its own.

Keyed by source file (relative to the _docx folder). Wording is mom's (or the
original source's) verbatim; only line breaks, headings and obvious typos in
titles are fixed. Ingredient lines ending in ':' are section headings.
"""

BREAD_SOURCE = "Artisan Bread in Five Minutes a Day – https://www.artisanbreadinfive.com/2010/02/09/back-to-basics-tips-and-techniques-to-create-a-great-loaf-in-5-minutes-a-day"
SALLY = "Sally's Baking Addiction – https://sallysbakingaddiction.com/2014/07/03/salted-caramel-apple-pie-bars/"

OVERRIDES = {
    'beatty/ot rhubarb season.docx': {
        'title': 'Rhubarb Crumb Cake',
        'ingredients': """Butter for greasing pan
For the rhubarb filling:
1/2 pound rhubarb, trimmed
1/4 cup (50 grams) sugar
2 teaspoons (15 grams) cornstarch
1/2 teaspoon ground ginger
For the crumbs:
1/3 cup (65 grams) dark brown sugar
1/3 cup (65 grams) granulated sugar
1 teaspoon ground cinnamon
1/2 teaspoon ground ginger
1/8 teaspoon salt
1/2 cup (4 ounces or 113 grams) butter, melted
1 3/4 cups (225 grams) cake flour (I was out and used all-purpose and it worked great)
For the cake:
1/3 cup (80 grams) sour cream
1 large egg
1 large egg yolk
2 teaspoons (10 ml) vanilla extract
1 cup (130 grams) cake flour (ditto on the all-purpose flour–worked just fine)
1/2 cup (100 grams) sugar
1/2 teaspoon baking soda
1/2 teaspoon baking powder
1/4 teaspoon salt
6 tablespoons (85 grams) softened butter, cut into 8 pieces.""",
        'directions': """Preheat oven to 325 degrees. Grease an 8-inch-square baking pan. For filling, slice rhubarb 1/2 inch thick and toss with sugar, cornstarch and ginger. Set aside.
To make crumbs in a large bowl, whisk sugars, spices and salt into melted butter until smooth. Then, add flour with a spatula or wooden spoon. It will look and feel like a solid dough. Leave it pressed together in the bottom of the bowl and set aside.
To prepare cake, in a small bowl, stir together the sour cream, egg, egg yolk and vanilla. Using a mixer fitted with paddle attachment, mix together flour, sugar, baking soda, baking powder and salt. Add butter and a spoonful of sour cream mixture and mix on medium speed until flour is moistened. Increase speed and beat for 30 seconds. Add remaining sour cream mixture in two batches, beating for 20 seconds after each addition, and scraping down the sides of bowl with a spatula. Scoop out about 1/2 cup batter and set aside.
Scrape remaining batter into prepared pan. Spoon rhubarb over batter. Dollop set-aside batter over rhubarb; it does not have to be even.
Using your fingers, break topping mixture into big crumbs, about 1/2 inch to 3/4 inch in size. They do not have to be uniform, but make sure most are around that size. Sprinkle over cake. Bake cake until a toothpick inserted into center comes out clean of batter (it might be moist from rhubarb), 45 to 55 minutes. Cool completely before serving.""",
        'notes': """Yield: 6 to 8 servings.
Not rhubarb season? Don't fret. I think this cake would be amazing with a blueberry, raspberry, sour cherry or any other tangy fruit filling you can think of. Simply adjust the sugar level accordingly–most of these will need far less than rhubarb does to make them palatable.""",
    },
    'Breads and Muffins/artisan country white bread.docx': {
        'title': 'Artisan Country White Bread',
        'source': BREAD_SOURCE,
        'ingredients': """3 cups lukewarm water
1 1/2 tablespoons granulated yeast (you can use any kind of yeast including: instant, rapid rise, bread machine, active dry or cake yeast*)
1 to 1 1/2 tablespoons Morton's Kosher Salt (adjust to suit your taste or eliminate it all together)
6 1/2 cups (2-pounds) unbleached all-purpose flour""",
        'directions': """Stir together
Let rise 2 hours
Put in fridge overnight
Pull out cantaloupe size piece
Let sit on parchment for 40-90 mins
Preheat oven to 450 – put in baking stone
Put in oven on parchment on baking stone – also put in metal tray with water – on bottom shelf
Cut slices on top of crust
Bake 35 mins – after 20 take out parchment so bottom gets crusty""",
        'notes': """*If you use cake yeast you will need 1.3 ounces.
I buy the 2-pound bulk package of Red Star Yeast to drive down the cost.""",
    },
    'Breads and Muffins/Bread-5min-Cinnamon Raisin.docx': {
        'title': '5-Minute Cinnamon Raisin Bread',
        'source': BREAD_SOURCE,
        'ingredients': """Cantaloupe size portion of the Buttermilk Bread dough
Butter or neutral tasting oil for greasing the pan
1 1/2 t. cinnamon
1/3 c. sugar
3/4 c. raisins
Egg wash (1 egg beaten with 1 tb. water)""",
        'directions': """Lightly grease a 9x4x3" nonstick loaf pan. Set aside. Dust the surface of the refrigerated dough with flour and cut off a cantaloupe size (1 1/2#) piece. Dust the piece with more flour and shape into ball as usual.
With a rolling pin, roll out the dough to an 8x16" rectangle about 1/4" thick, dusting the board and rolling pin with flour as needed. You may need to use a metal dough scraper to loosen rolled dough from the board as you are working with it.
Using a pastry brush, cover the surface of the dough lightly with egg wash. Mix together the sugar and cinnamon and sprinkle the mixture evenly over the dough. Evenly distribute the raisins.
Starting from the short side, roll it up jelly roll style. Pinch the edges and ends together, tucking the ends under.
Place the loaf seam side down in the prepared pan. Allow to rest 1 hr. and 40 min (or just 40 min. if you're using fresh, unrefrigerated dough).
Twenty min. before baking time, preheat the oven to 375 deg. If you're not using a stone in the oven, 5 min. is adequate. The stone is not essential when using a loaf pan.
Bake for 35-40 min or until golden brown.
Remove from pan and allow to cool thoroughly before slicing.""",
        'notes': 'BTW, no broiler pan is mentioned for the steam in this recipe nor is flouring the top or the slashing of top.',
    },
    'Breads and Muffins/Bread-Artisan Ciabatta.docx': {
        'title': 'Artisan Ciabatta',
        'source': BREAD_SOURCE,
        'ingredients': '1 lb. grapefruit size portion Boule dough',
        'directions': """Cut off a 1 lb. piece of dough without dusting the surface with flour; wet hands will help prevent sticking. Shape the dough into a ball as usual. With your wet fingers, flatten the ball into an elongated oval about ¾" thick. Don't make it thinner than ¾" or it will puff like pita bread.
Twenty min. before baking time, preheat the oven to 450F with a baking stone placed on middle rack. Place an empty broiler tray on lower shelf or any other shelf that won't interfere with the rising bread.
Place loaf on flour covered pizza peel and allow to rest for 20 min. Dust the top with flour but don't slash the loaf.
Slide loaf directly onto hot stone. Pour 1 c. hot tap water into the broiler tray and quickly close the oven door. Bake for about 20 min. or until deeply brown.
Allow to cool on a rack before cutting.""",
        'notes': """Makes one loaf.
Shape loaf with wet hands rather than dusting with flour. The bread will be chewy and moist with large and appealing air holes. Ciabatta is baked without cornmeal on the bottom so dust the pizza peel with a thick coating of white flour instead or use parchment paper.""",
    },
    'Breads and Muffins/Bread-Artisan Focaccia w Onion Rosemary.docx': {
        'title': 'Artisan Focaccia with Onion & Rosemary',
        'source': BREAD_SOURCE,
        'ingredients': """Olive oil for greasing the cookie sheet
1# pre-mixed dough (olive oil dough preferred, or Boule, Italian Semolina)
¼ med. onion, thinly sliced
2 tb. EVOO + 1 t. for drizzling
¾ t. dried rosemary leaves (or 1 ½ t. fresh)
Coarse salt and pepper for top""",
        'directions': """Five min. before baking, preheat oven to 425 with empty broiler tray, as usual.
Grease cookie sheet w/sides with a bit of olive oil or line with parchment. Set aside. Cut off and prepare dough as usual.
Flatten into a ½ to ¾" thick round, using your hands or rolling pin and a minimal amt. of flour. Place round on cookie sheet.
Saute the onion slices in the 2 tb. oil until softened but not browned. Strew the onion sparingly over surface of dough, leaving a 1" border at the edge. Allow the majority of the dough surface to show through the onions as bare dough.
Sprinkle with rosemary, salt and pepper. Finish with light drizzle of remaining olive oil over the surface, about 1 t. but not so much that it starts dripping off the sides. You won't cover the whole surface with oil.
Allow focaccia to rest and rise for 20 min.
After focaccia has rested, place the cookie sheet on a rack near center of oven. Pour 1 c. of hot water into the broiler tray and close door. Bake for about 25 min. or until the crust is med. brown. Be careful not to burn the onions. The baking time will vary according to the focaccia's thickness. It will not develop a crackling crust because of the olive oil.
Cut into wedges and serve warm.""",
        'notes': "Bake at slightly lower temperature than usual to avoid burning the onions and bake on a cookie sheet rather than baking stone to avoid smoking oil on the stone. Go light w/onion – don't completely cover the dough surface w/onions as it just won't brown and will be pale.",
    },
    'qqinoa flatbread pizza.docx': {
        'title': 'Quinoa Flatbread Pizza',
        'categories': ['Breads & Muffins'],
        'ingredients': """1 cup (200g) quinoa
1 cup hot water
additional 1/4 cup water to blend
salt
Toppings:
cherry tomatoes
5oz (125g) mozzarella cheese
1.5 tbsps homemade pesto
1 tbsp (10g) pine nuts
arugula""",
        'directions': """Let the quinoa soak for 15 minutes in hot water.
Blend the quinoa with additional 1/4 cup water, add a pinch of salt.
Spread the mixture on a baking tray and top with the toppings of your choice.
Bake your flatbread for approx. 20-25 minutes in the oven at 175 C / 350 F until slightly golden brown.""",
        'notes': """Makes 2 servings.
This gluten-free quinoa flatbread provides you with 27g of protein and almost 8g fiber. It's a great vegetarian protein option for 678kcal per serving.""",
    },
    'Meat and Poultry/Pork Loin Marinated (1).docx': {
        'title': 'Marinated Pork Tenderloin',
        'ingredients': """1 2/3 cups chicken broth (13 1/2 ounces)
1/4 cup soy sauce
1/4 cup packed brown sugar
3 tablespoons ketchup or 2 tablespoons tomato paste
3 tablespoons finely grated peeled fresh ginger
3 garlic cloves, minced
1 tablespoon cider vinegar or balsamic vinegar
1 (3/4 pound) pork tenderloin
1 tablespoon olive oil
Corn Starch or gravy starter""",
        'directions': """Whisk together 2/3 cup broth, soy sauce, brown sugar, ketchup, ginger, garlic, and vinegar and pour into a large sealable plastic bag. Add tenderloin and seal bag, then marinate, chilled, turning bag over occasionally, 2 hours or more.
Bring tenderloin to room temperature, about 1 hour.
Put oven rack in middle position and preheat oven to 350°F.
Pat tenderloin dry and reserve marinade. Heat oil in a 12-inch ovenproof skillet over moderately high heat until hot but not smoking, then brown tenderloin on all sides, turning with tongs, about 3 minutes total. Transfer skillet to oven and roast pork until thermometer inserted diagonally into center of meat registers 155°F, 12 to 15 minutes. Transfer to a cutting board and let stand, loosely covered with foil, 10 minutes.
While meat is roasting, pour marinade through a fine-mesh sieve into a small saucepan and boil until reduced to about 1/3 cup, 10 to 15 minutes. Stir in remaining cup broth and bring sauce to a simmer. Thicken with corn starch or gravy starter. Serve slices of tenderloin with sauce.""",
        'notes': 'Special equipment: an instant-read thermometer',
    },
    'Soups/muchroom chicken wild rice soup.docx': {
        'title': 'Creamy Mushroom Chicken and Wild Rice Soup',
        'ingredients': """2 tablespoons butter
1 pound mushrooms, sliced
1 tablespoon butter
1 onion, diced
2 carrots, diced
2 stalks celery, diced
2 cloves garlic, chopped
1 teaspoon thyme, chopped
6 cups chicken broth
1 cup wild rice (or a blend of rice including wild rice)
1 1/2 cups chicken, cooked and diced or shredded
1 cup milk or cream
1 cup parmigiano reggiano (parmesan), grated
salt and pepper to taste""",
        'directions': """Melt the butter in a pan over medium-high heat, add the mushrooms and cook until the mushrooms have released their liquids and the liquid has evaporated, about 10-15 minutes, before setting aside.
Melt the butter in the pan, add the onions, carrots and celery and cook until tender, about 8-10 minutes.
Mix in the garlic and thyme and cook until fragrant, about a minute.
Add the broth, rice, chicken and mushrooms, bring to a boil, reduce the heat and simmer, covered, until the rice is tender, about 20-30 minutes.
Mix in the milk and cheese and cook until the cheese has melted, before seasoning with salt and pepper to taste.""",
        'notes': '',
    },
    'Salads and Sides/shaved salad.docx': {
        'title': 'Shaved Veggie Salad',
        'ingredients': """Dressing:
1/4 cup lemon juice
1 TBS Dijon mustard
3/4 cup olive oil
salt and freshly ground black pepper
Salad:
Any raw veggies – zucchini, yellow squash, peeled multi-colored carrots, string beans, scallions
Optional: feta or blue cheese, beets, baby artichokes, turnips, parsnips
Microgreens for garnish""",
        'directions': """Whisk mustard and lemon juice together, gradually add oil until emulsified.
Using a regular vegetable peeler, make lengthwise slices of any raw veggie. Zucchini, yellow squash (stop when you get to the seedy part), peeled multi-colored carrots (available at Trader Joe's). I also included raw string beans, topped and tailed and sliced crosswise, as well as sliced scallions. Use your imagination - add feta or blue cheese, beets, baby artichokes, turnips, parsnips, whatever looks interesting, etc.. Oh, and I added microgreens on top for garnish.""",
        'notes': '',
    },
    'Salads and Sides/SESAME KALE SALAD.docx': {
        'title': 'Sesame Kale Salad',
        'ingredients': """1lb Harvest Sensation Kale Salad Blend (from Whole Foods) or 2 bunches of kale chopped, shredded carrots (2?), chopped red cabbage 1 cup or more (all organic if possible)
½ cup Olive oil
½ cup Rice Wine Vinegar (Rice Vinegar but not Brown Rice Vinegar)
2 tbsp sesame oil
1 tbsp sugar
¼ cup toasted sesame seeds
1 tsp good salt (sea salt or kosher salt)
1 tsp freshly ground pepper""",
        'directions': """Toast sesame seeds: add seeds to frying pan, no oil, and toss until slightly browned – about 2-3 minutes. Keep tossing/stirring or they will burn.
Whisk together and toss with salad 30 minutes before serving (sesame seeds can be added to dressing before or after tossing – you don't necessarily need to blend them with the dressing).""",
        'notes': 'Salad will last for 2 days and can also be served warm as a side dish.',
    },
    'Cookies and Desserts/Salted Caramel Apple Pie Bars.docx': {'source': SALLY},
    'Cookies and Desserts/Homemade Salted Caramel Sauce.docx': {'source': SALLY},
    # title-only fixes
    'Salads and Sides/Thai Peanut Sauce.docx': {'title': 'Thai Peanut Sauce',
                                                'categories': ['Sauces & Dressings', 'Salads & Sides']},
    'Appetizers/Crispy Baked Quinoa Super Seed Crackers.docx': {'title': 'Crispy Baked Quinoa Super Seed Crackers'},
    'Stews and Other One Pot Meals/Pot Roast in Dutch Oven.docx': {'title': 'Pot Roast in Dutch Oven'},
}

# Source files that aren't recipes, or are exact copies of another file.
SKIP = {
    'recipe template.docx',
    'Cookies and Desserts/Doc1.docx',
    'beatty/TIPS.docx',                       # becomes the Tips page
    'Cookies and Desserts/Caramel sauce.docx',  # same blog recipe as Homemade Salted Caramel Sauce
}

# Recipes with no folder of their own.
LOOSE_CATEGORY = {
    'coconut miso salmon.docx': ['Fish'],
    'entrees/spinach sausage pasta.docx': ['Pasta'],  # the no-feta version only lives in entrees
}

# Beatty folder: sort into real categories.
BEATTY_CATEGORY = {
    'beatty/Aioli Easy Gorgonzola.docx': ['Sauces & Dressings'],
    'beatty/Barbecue Sauce (1).docx': ['Sauces & Dressings'],
    'beatty/Salad Dressing 95 House (1).docx': ['Sauces & Dressings'],
    'beatty/Salad Dressing Italian (2).docx': ['Sauces & Dressings'],
    'beatty/apple bake.docx': ['Cookies & Desserts', 'Breakfast'],
    'beatty/ot rhubarb season.docx': ['Cookies & Desserts'],
}

FOLDER_CATEGORY = {
    'Appetizers': 'Appetizers',
    'Breads and Muffins': 'Breads & Muffins',
    'Breakfast': 'Breakfast',
    'Cookies and Desserts': 'Cookies & Desserts',
    'entrees': None,  # every recipe here is also filed in a real category
    'Fish': 'Fish',
    'Meat and Poultry': 'Meat & Poultry',
    'Pasta': 'Pasta',
    'Salads and Sides': 'Salads & Sides',
    'Sauces and Dressings': 'Sauces & Dressings',
    'Soups': 'Soups',
    'Stews and Other One Pot Meals': 'Stews & One-Pot Meals',
}
