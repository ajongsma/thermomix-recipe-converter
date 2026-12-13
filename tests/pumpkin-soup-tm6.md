# Test 6: pumpkin soup (easy 5-star case) -> TM6, metric, NL/BE

Source: RecipeTin Eats "Pumpkin Soup – Classic and Easy" (https://www.recipetineats.com/wprm_print/pumpkin-soup-classic-and-easy), 4-6 servings, pumpkin in kg, liquids in US cups. Private conversion on paper (not cooked), source text not copied.
Purpose: check that the skill handles the simple, ideal case cleanly and doesn't over-complicate it.
Rating: 5/5. Everything happens in the bowl: chop, cook, blend, finish.

Ingredients (TM6, in order of use; scaled to about 80 % to fit the bowl):
- 100 g onion, halved; 2 garlic cloves
- 800 g pumpkin or butternut squash, peeled, 4 cm pieces (about 1 kg unpeeled)
- 600 g vegetable or chicken stock (low salt); 200 g water
- 120 g cream (or milk); salt, pepper

Steps:
1. Add the onion and garlic.   -> scale: 100 g onion; no weighing: 2 garlic cloves
2. Chop.                       -> 5 s / speed 5
3. Add the pumpkin, stock and water. -> scale: 800 g pumpkin, 600 g stock, 200 g water
4. Cook.                       -> 20 min / 100°C / speed 1 (check with a knife: pumpkin very soft)
5. Blend.                      -> 1 min / speed 5->10, increase gradually, measuring cup in
6. Add the cream.              -> scale: 120 g cream; by spoon: salt, pepper to taste
7. Mix.                        -> 20 s / speed 3 (no further heating: the source warns that cream can split if boiled)

Checks: rating with reason ✅; weigh as you go, no "prepare first" step ✅; add and action steps separate ✅; hot blending gradual with cup in ✅; cups converted (3 cups stock -> 710 g, 1 cup water -> 237 g, before scaling) ✅.

Findings:
1. At the source's full amount the bowl would hold about 1 kg pumpkin + 950 g liquid + onion = about 2.05 kg before the cream, and about 2.2 kg after it. The 2.2 l check must count what is stirred in at the end -> added to SKILL.md (ingredients and checklist).
2. The source simmers 10 min in a pot that is already boiling; from cold in the bowl 20 min is a safer starting point (heating time is in the bowl's time). Written with a doneness cue.
3. Salt and pepper without amounts stay "to taste" by spoon; no grams invented. Works as the rules say.
