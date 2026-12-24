# Cups, ounces and imperial units

Used by the thermomix-recipe-converter skill (SKILL.md, section 3). Read this when the source recipe uses cups, spoons or ounces, or when the output must be imperial (US Cookidoo or the user asked for it).

## Imperial output

Weights in oz (1 oz = 28.35 g; round to 0.1 oz below 2 oz, to 0.5 oz above), liquids in fl oz or cups, temperatures in °F on the device's settings: 37°C = 98°F, 60°C = 140°F, 90°C = 194°F, 100°C = 212°F, 120°C = 248°F (shown as 250°F on some US devices – use the nearest setting the device offers), 160°C = 320°F; Varoma stays "Varoma". Keep all device limits (section 2) in the same unit system as the recipe. Bowl max 2.2 l = approx. 74 fl oz; basket 1.4 l = approx. 47 fl oz; oil for Browning max 100 ml = approx. 3.4 fl oz; steaming water 0.5 l = approx. 17 fl oz per 30 min.

## Converting the source recipe – cups, spoons, ounces

Step 1: decide which cup/spoon the recipe uses.
- US recipe (cups + °F + sticks of butter + "all-purpose flour", American site) -> US cup = 237 ml, US tbsp = 14.8 ml, tsp = 4.9 ml.
- Metric / EU / AU / NZ recipe -> cup = 250 ml, tbsp = 15 ml (Australia: 20 ml), tsp = 5 ml.
- Old UK imperial cup = 284 ml (rare, only in old recipes).
- Unsure -> assume US and say so in one line.
- If the source offers a metric toggle or gram weights in the text/JSON-LD, use those instead of converting.

Step 2: convert by ingredient, never by volume alone. Per US cup (237 ml):

| Ingredient | g per US cup | Per tbsp |
|---|---|---|
| Water, milk | 237 | 15 |
| Cream, yoghurt, sour cream | 240 | 15 |
| All-purpose flour (spooned and levelled) | 120-125 | 8 |
| Bread flour | 130 | 8 |
| Whole-wheat flour | 120 | 7.5 |
| Granulated sugar | 200 | 12.5 |
| Brown sugar (packed) | 215 | 13.5 |
| Icing / powdered sugar | 115-120 | 7.5 |
| Butter | 227 (1 stick = 113 g) | 14 |
| Oil | 218 | 13.5 |
| Honey, syrup | 340 | 21 |
| Rice (uncooked, long grain) | 185 | – |
| Risotto rice (arborio, uncooked) | approx. 200 (own estimate) | – |
| Rolled oats | 90 | – |
| Cocoa powder | 85-90 | – |
| Chopped nuts | 120-130 | – |
| Grated parmesan | 90-100 | – |
| Grated cheddar | 110 | – |
| Dry breadcrumbs / panko | 115 / 55 | – |
| Chocolate chips | 170 | – |
| Peanut butter | 260 | 16 |
| Caramel sauce, dulce de leche | 320 (1/4 cup = approx. 80 g) | 20 |
| Ground pecans / ground nuts (fine) | 100-120 (2 tbsp = approx. 15 g) | 7.5 |

- For a metric 250 ml cup, multiply the g-per-cup value by 250/237 (approx. +5.5%).
- Salt: 1 tsp fine table salt approx. 6 g; coarse kosher salt is lighter (Diamond Crystal approx. 3 g, Morton approx. 5 g) – say which was assumed.
- Ingredient not in the table: estimate from the density of a similar ingredient and mark it "approx." in the tips.
- Flour is the biggest source of error (scooped cups can be 20-30% heavier than spooned). For baking, mention in the tips that the amount of flour/liquid may need adjusting on the first try.

Step 3: rounding and small amounts
- Round to 5 g above 50 g, to 1 g below. Liquids in ml or g (1 ml water/milk = 1 g).
- Amounts under approx. 5 g (pinch of salt, baking powder, spices) stay as teaspoon/pinch – the bowl's scale is too coarse for them.
- Whole items stay whole + approx. weight (medium onion approx. 100 g, garlic clove approx. 5 g).
- Ounces: weight oz (1 oz = 28.35 g) is not fluid oz (1 fl oz = 29.6 ml). Check from context whether a liquid or a solid is meant.
- Cans and packs ("a 14 oz can") -> convert to the nearest regional size and keep the original in brackets.
- Odd imperial numbers are often converted from metric (13.53 fl oz = 400 ml, 17.6 fl oz = 500 ml, 35 oz = 1 kg, 28 oz = 800 g can). Convert back and round to the metric original instead of keeping the odd value.

Converting to the bowl's weights is always the first step; convert to imperial only at the end, if imperial was chosen.
