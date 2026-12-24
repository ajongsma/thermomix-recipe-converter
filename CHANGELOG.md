# Changelog (this fork)

## v1.3.2 (2026-12-24)

- Following the source: the source's own Thermomix method is the basis (settings checked against the model profile, deviations named); form and size kept; no silent quantity changes; control points and decisive techniques kept; cup conversions checked per ingredient (caramel sauce and ground nuts added to the table); richer cream (double cream approx. 48% versus whipping cream approx. 35%) noted in the tips.
- Thermomix technique: whipping time is a maximum with a "start watching from" moment; scraping down is its own step; butterfly needs at least approx. 200 g cream, large amounts in portions; small amounts already in the bowl are whipped on there; after long Varoma steaming check the liquid and reduce in rounds of 10 min.
- Other appliances: KitchenAid for approx. 250 g cream and more and for gelatin in a thin stream; small amounts (under approx. 200 g) with the whipping disc of the hand blender in a tall measuring jug; KitchenAid recipes start with bowl and whisk in the fridge; ingredients for KitchenAid steps are weighed separately; always an alternative without the extra appliance.
- Step text: no place in Thermomix-only recipes; in recipes with several appliances every step names its bowl, and the tips get "Welk apparaat:"; preparation that decides the result is in the step.
- Ingredient lines: `amount product (shopping info) [part]`, no preparation words, `[part]` only for products used in more than one part (replaces ", voor de bodem").
- Cookidoo form: wait about 1 minute after "te snel wijzigingen"; read steps and ingredients back after saving.

## v1.3.1 (2026-12-17)

- Amounts are in the step text again: "Voeg 70 g boter toe". The scale label holds amount and name, worded so the sentence is correct; handwork names amounts too. This replaces the v1.2.2 rule that the amount appears only in the device field.
- Recipe language: asked once with the other profile questions, Dutch by default. Chat answers stay in the language the user writes in.
- Order: the source order is kept unless the Thermomix needs another one, which is then explained. Each component has its own ingredient lines, and words such as "garnish" are explained.
- Action steps describe one action, name everything in the bowl and give the result a concrete name that later steps reuse.
- Steps without the Thermomix no longer start with "Outside the Thermomix:"; they say what you take, where it goes and what you do. The overview at the top and the heading in the tips stay.
- Cookidoo form: wait and click into another step before leaving the editor, because the last label can be lost.

## v1.2.2 (2026-12-15)

Installation:
- Fix: an installed copy held only `SKILL.md`, without the 12 files in `reference/`. The release ZIP was complete; the files were most likely lost when Claude converted the uploaded skill to a plugin. Releases now also include `thermomix-recipe-converter-plugin.zip`, which already has the plugin layout.
- `scripts/build_zips.py` builds both ZIPs from the one source folder, takes the version from the tag and fails if a reference file is missing.
- SKILL.md reads reference files only from its own folder, reports an incomplete installation once, and holds the key limits per model itself.

Skill (rules from filling in real Cookidoo recipes):
- Title: no model such as "(TM6)" in the Cookidoo title; the chat answer still names it. No photos.
- Steps: no period before a setting or at the end of an add step; every action names what it works on; scale labels are worded so the step reads as one sentence, with the amount only in the device field.
- Tips: fixed plain-text layout (topic line with a colon, text below, blank line between topics), source as "Site – Title (URL)", no bold. The copyright warning moved from the tips to the chat answer.
- Default model: TM6 when the user names no other model and none is saved; the model is no longer asked. The "any model" version is only written on request or for someone whose model is unknown.
- Saving: the final "Done" stays with the user by default, but Claude may click it when explicitly asked.

## v1.2.1 (2026-12-14)

- Fix: the rule for counted and spooned items in SKILL.md section 6 was split in two by the v1.2 egg-weight exception; the sentence is whole again.

## v1.2 (2026-12-13)

Skill:
- Typical settings for fresh egg pasta dough and for meat paste (bakso, fish balls, sausage meat), both marked as own estimates; cold water for long-rise pizza dough.
- Eggs given by weight or volume in the source are weighed, not counted; 1-2 g amounts (fresh yeast) get a spoon equivalent or a precise kitchen scale.
- A source that shows an updated method next to the original: follow the current one, mention the other once.

Tests:
- Remaining open cases run on paper: bakso with home-made meatballs (Indonesian set), brioche, cheesecake, fresh pasta and a large pizza batch (KitchenAid set). Both test sets are now complete on paper; nothing has been cooked yet.

## v1.1 (2026-12-13)

Skill:
- Unknown model: write the "any model" version instead of assuming a TM7 (TM7-only steps don't exist on a TM6 or TM5).
- TM7 lid rule rewritten from the Vorwerk TM7 manual: the lid locks only above speed 2.
- New rules from the test runs: recipes for a pressure cooker, slow cooker or air fryer; source errors (missing units, list and method disagree); large liquid volumes (3 l stock, whole bird); cooking times over 99 min split; capacity counted including what is stirred in at the end; risotto stock about 3:1 by weight; a pan step in parallel with a long cook; Thermomix sources checked against the model profile, not copied.
- TM7 Browning in Created Recipes: manual 120°C with the mode named in the step text (the typical-settings line clashed with section 6).
- Odd imperial numbers converted back to their metric originals (13.53 fl oz = 400 ml); arborio row in the cups table.
- Indonesian and Southeast Asian ingredient names (NL) in `reference/ingredient-names.md`.
- Chrome form-filling offer now lives only in section 7 (it was also in section 6).
- `reference/devices/` renamed to `reference/tm-models/`.

Tests:
- New: pumpkin soup (TM6, easy 5-star case), mushroom risotto (TM5), chilli con carne (TM7).
- Indonesian test set: all 8 cases run on paper, results and findings added.
- KitchenAid test set: cases 3, 5 and 7 run (pastry cream, pavlova, cookies); 4 and 6 need a working source, 8 and 9 a source.
- Lasagne test: metric step no longer says "1/2 cup".

Repository:
- Release workflow: every `v*` tag builds the skill ZIP and publishes it as a GitHub release; README links to the latest ZIP.
- README structure lists `stand-mixer.md`, `hand-blender.md` and `tests/`.

## v1.0 (2026-12-13)

First release on GitHub. Test findings up to then:
- Test 1 (banana bread): eggs and spooned items had no rule -> added "no weighing" / "by spoon" lines; quick-bread batter setting added (10 s/speed 3).
- Test 2 (lasagne, US units): added minced-meat browning setting, soft add-in mixing setting, packaged items given as grams of content, kosher-to-fine salt check, calibration from a public blog recipe when Cookidoo steps are behind a login, Friend-variant wording made consistent.
- Gear-neutral principle: nothing about one user's model, accessories or oven is assumed for others; unknown = standard kit, plain oven (conventional and fan side by side), thermometer only as an optional line.
- Profile questions (model, accessories, oven type) are asked per conversion in one combined message until answered; known answers are never asked again.
- Closing block: offer Cookidoo form filling when a browser is available, otherwise explain step by step how to enter it by hand.
- tests/indonesian-testset.md: eight popular Indonesian dishes as test cases (source link, what each tests, checks); sources taken from search results and not yet verified.
- tests/kitchenaid-testset.md: nine cases for combining the Thermomix with a stand mixer (macarons, buttercream, pastry cream, brioche, pavlova, cheesecake, cookies, pasta, bread). Sources found only for four; the rest still to choose. Expected splits are my own reasoning, not verified. (The stand mixer as optional appliance was built afterwards: reference/stand-mixer.md.)
- reference/stand-mixer.md: stand mixer (KitchenAid Artisan/Classic/bowl-lift/Mini and other brands) as optional appliance: profile question, division of labour, tools and speeds, fallback. Capacity numbers from retailer and product pages; check the manual.
- Test 3 (Swiss meringue buttercream, TM6 + KitchenAid): scale-up of tiny batches, Thermomix-only whip, cooling cue added to stand-mixer.md.
- reference/hand-blender.md: hand blender (Bamix Cordless Plus facts from the manufacturer page, other brands) as optional appliance; where it beats the Thermomix (tiny batches, pan finish, emulsions); profile question extended.
- Tests 4 (macarons) and 5 (mayonnaise): source-sum check rule, whisk reach in small batches, macaron oven note, Thermomix-only whip caveat, yolk-vs-egg weight, raw-egg note.
