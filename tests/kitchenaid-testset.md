# Test set: Thermomix together with a stand mixer (e.g. KitchenAid)

Purpose: cases where the best result comes from using both machines, so the skill can offer a "Thermomix + stand mixer" split. A stand mixer is an optional extra appliance: the skill must never assume it (gear-neutral principle). Without one, every case must still have a plain Thermomix or manual version.

Basis: I did not find a ranked list of popular Thermomix + stand mixer dishes. The cases are chosen from the usual division of labour: the Thermomix heats, melts, grinds, chops and cooks custards and syrups; the stand mixer whips large volumes, creams butter, kneads big or stiff doughs and has attachments (pasta roller, shredder). The Vorwerk page on macarons (vorwerk.com/fr, "robot pâtissier") says the Thermomix can make the batter, and describes the meringue with a stand mixer; it gives no head-to-head comparison. Expected splits below come from my own reasoning and have not been checked by running the recipes.

| # | Dish | Thermomix part | Stand mixer part | Source (public, from search results, not yet opened) |
|---|---|---|---|---|
| 1 | Macarons (Italian or French meringue) | Grind almonds and icing sugar; heat sugar syrup (Italian meringue) | Whip the meringue; fold outside | https://www.kitchenaid.com/countertop-appliances/recipes/salted-caramel-macarons |
| 2 | Swiss meringue buttercream | Warm egg whites and sugar to about 70°C with the butterfly | Whip to stiff peaks, then add butter piece by piece | https://www.piesandtacos.com/wprm_print/21748 |
| 3 | Pastry cream (crème pâtissière) + whipped cream: éclairs, diplomat cream tart | Pastry cream (cook, stir) | Whip cream, fold | https://www.acanadianfoodie.com/wprm_print/thermomix-pastry-cream |
| 4 | Brioche with pastry cream | Warm milk with yeast and butter; pastry cream | Knead the sticky, butter-rich dough for a long time | https://cdn.shopify.com/s/files/1/0841/2615/files/brioche-with-pasty-cream-recipe.pdf |
| 5 | Pavlova with fruit curd or coulis | Fruit coulis or curd (cook, blend) | Meringue with long whipping | choose a public pavlova recipe |
| 6 | Cheesecake (baked, New York style) | Crumb base: grind biscuits, melt butter | Beat cream cheese filling until smooth, no air | choose a public cheesecake recipe |
| 7 | Brown-butter chocolate chip cookies | Brown the butter (varoma temperature, check) and chop chocolate | Cream butter and sugar, add eggs and flour | choose a public cookie recipe |
| 8 | Fresh pasta + sauce | Knead the dough in the bowl (small batch) and cook the sauce | Roll with the pasta roller attachment | choose a public pasta recipe |
| 9 | Large bread or pizza batch | Weigh and warm the liquid; or knead small batch | Knead a double batch of dough | choose a public bread recipe |

## Checks for every case

- All the checks of `tests/indonesian-testset.md` also apply.
- Profile question: the stand mixer is one more optional item in the combined profile question ("none" is a valid answer).
- Without a stand mixer: a complete version with the Thermomix alone (or by hand/with a hand mixer), clearly marked, with its limits stated (for example meringue volume, dough capacity).
- With a stand mixer: the recipe says which machine does what and in which order, so that nothing waits unnecessarily (for example start the pastry cream in the Thermomix while the stand mixer whips). Bowl, whisk and paddle are named in Dutch/English as the user's language needs ("garde", "platte menger/vlakmenger", "deeghaak").
- Stand mixer speeds are given as the KitchenAid speed numbers (1-10) or general words (low, medium, high), because brands differ; no Thermomix speed numbers for the mixer.
- Times for the stand mixer are given as a range plus a doneness cue (stiff peaks, window pane, ribbon stage), not as exact times.
- Mixing bowl capacity and dough limits of the user's mixer are not assumed: say "for a bowl of about 4.8 l; check your model's maximum" (a typical tilt-head mixer is about 4.5-5 l; verify per model).
- Eggs, cream and butter temperatures noted when it matters (cold for whipping cream, room temperature for cream cheese).

## Results

Add a line per run: date, case number, what the split should have been, what failed, what the skill gained.

## Extra cases for a hand blender (optional)

| # | Dish | Hand blender part | Thermomix part |
|---|---|---|---|
| H1 | Mayonnaise from 1 yolk (tiny batch) | whisk in a jar | none (batch too small), or a 3x batch in the Thermomix |
| H2 | Soup finished in the pot | purée in the pot | cook the soup in the bowl, or make it all in the bowl |
| H3 | Whipped cream for 2 portions | beater | whipping in the bowl needs more cream |
Checks: the Thermomix-only version exists; the hand blender appears only as a tip or an alternative; hot-liquid warning present.
