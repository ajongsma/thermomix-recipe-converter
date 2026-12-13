# Test set: Thermomix together with a stand mixer (e.g. KitchenAid)

Purpose: cases where the best result comes from using both machines, so the skill can offer a "Thermomix + stand mixer" split. A stand mixer is an optional extra appliance: the skill must never assume it (gear-neutral principle). Without one, every case must still have a plain Thermomix or manual version.

Basis: I did not find a ranked list of popular Thermomix + stand mixer dishes. The cases are chosen from the usual division of labour: the Thermomix heats, melts, grinds, chops and cooks custards and syrups; the stand mixer whips large volumes, creams butter, kneads big or stiff doughs and has attachments (pasta roller, shredder). The Vorwerk page on macarons (vorwerk.com/fr, "robot pâtissier") says the Thermomix can make the batter, and describes the meringue with a stand mixer; it gives no head-to-head comparison. Expected splits below come from my own reasoning; the runs in Results show where the real source changed them.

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

Earlier runs: case 1 -> `tests/macarons-tm6-kitchenaid.md`, case 2 -> `tests/swiss-meringue-buttercream-tm6-kitchenaid.md`.

Run on 2026-12-13, TM6 + KitchenAid Artisan 4.8 l, metric, NL. Conversions on paper (not cooked), source texts read, not copied.

**3. Pastry cream** – source: A Canadian Foodie, a Thermomix recipe (metric). Split: pastry cream in the Thermomix, whipped cream for a diplomat cream in the stand mixer (wire whip, KitchenAid 8, to soft peaks, 1-2 min, cold cream). Findings: (a) the source raises the butterfly to 110°C to boil the custard – above the butterfly's 100°C limit. Corrected to: yolks and sugar with the butterfly 1 min/speed 4; starch, flour, salt 10 s/speed 4; milk and vanilla 7 min/90°C/speed 4, then 2 min/100°C/speed 3 so the starch boils, with the butterfly still in (within 100°C). Strain and cool. New rule in SKILL.md section 1, step 4: check a Thermomix source's settings, never copy them; (b) the source lists 75 g butter twice for the mousseline – treated as a source error (section 1, step 9): written as 75 g + 75 g with a line that the source is unclear. Rating 5/5 for the pastry cream, the stand mixer is optional.

**4. Brioche with pastry cream** – the source is a PDF that contains only an illustration (no readable text). The skill's rule "ask for the text or another source, never guess ingredients" applies. Case still needs a readable source.

**5. Pavlova** – source: RecipeTin Eats "Pavlova Bombs" (https://www.recipetineats.com/pavlova/), US cups and metric, 5 pieces. Split: meringue in the stand mixer (3 whites = 80 ml, wire whip, KitchenAid 8 for 1 min, sugar in slowly over 1 min, then KitchenAid 10 for 5 min until glossy and no grit); lemon curd from the 3 leftover yolks and raspberry coulis in the Thermomix; whipped cream in the stand mixer. Oven: 150°C to start, straight down to 110°C conventional (100°C fan) for 1 h 30 min, cool in the oven 3 h or overnight. Findings: (a) 80 ml whites is a tiny batch for the butterfly – the stand-mixer file already says scale up or use another tool; without a stand mixer the Thermomix-only version needs 2x the meringue; (b) 2/3 cup caster sugar: the source's own note says 125 g, which beats the cups table (133 g) – the rule "use the source's grams when given" worked. Rating 3/5 for the Thermomix alone, 4/5 together.

**6. Cheesecake** – the planned source URL (RecipeTin Eats New York cheesecake) gives a 404. Still to choose.

**7. Chocolate chip cookies** – source: RecipeTin Eats "Soft Easy Chocolate Chip Cookies" (https://www.recipetineats.com/chocolate-chip-cookies/), US cups and metric, 13 large cookies. This source uses melted butter, not creamed butter, so the planned split (cream butter in the stand mixer) does not apply: everything fits the Thermomix. Butter 175 g, 1.5 min/50°C/speed 2 (almost melted, as the source asks); sugars (1/2 cup packed brown = 110 g, 1/2 cup caster = 100 g) 15 s/speed 3; egg, yolk, vanilla 15 s/speed 3; flour (1 3/4 cups = 215 g), salt, baking soda 10 s/🔄/speed 3; 1 cup chips (170 g) 10 s/🔄/speed 2. Oven 180°C conventional (160°C fan), 11 min. Rating 4/5, no stand mixer needed. Finding: like the sate case in the Indonesian set, the test plan's expected split was written before the source was read; check the source first.

**8. Fresh pasta + sauce** and **9. Large bread or pizza batch** – no source chosen yet.

Summary: 5 of 9 cases now run (1, 2, 3, 5, 7); 4 and 6 need a working source, 8 and 9 a source to be chosen.

## Extra cases for a hand blender (optional)

| # | Dish | Hand blender part | Thermomix part |
|---|---|---|---|
| H1 | Mayonnaise from 1 yolk (tiny batch) | whisk in a jar | none (batch too small), or a 3x batch in the Thermomix |
| H2 | Soup finished in the pot | purée in the pot | cook the soup in the bowl, or make it all in the bowl |
| H3 | Whipped cream for 2 portions | beater | whipping in the bowl needs more cream |
Checks: the Thermomix-only version exists; the hand blender appears only as a tip or an alternative; hot-liquid warning present.
