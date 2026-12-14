# 06: Cuisine end to end

## Goal
Gold, Baseline (GLiNER) and LLM cuisines, mapped onto Cuisine Categories and compared as sets.

## Scope
- A fixed list of about 20 Cuisine Categories, with synonyms in es, ca and en (`cuina mediterrània`, `comida mediterránea`, `Mediterranean`).
- Gold `servesCuisine` (a string or a list) is mapped onto the list. Values that don't map are counted and reported.
- Scored as an exact set match, with set overlap (Jaccard) reported for diagnosis.

## Edge cases
- `servesCuisine` holds several values in one string (`"Tapas, Mediterranean"`).
- Marketing text (`"the best food in town"`) in the gold: doesn't map, excluded and counted.
- Different capitalisation and accents for the same cuisine.
- No gold cuisine: no gold, not counted as a miss.

## Out of scope
Learning the categories from data.
