# 04: Opening hours end to end

## Goal
Gold, Baseline and LLM Weekly Schedules, plus Exact Match scoring. This is the project's headline result.

## Scope
- Parse gold `openingHours` strings (`"Mo-Fr 09:00-17:00"`, `"Mo,We 13:00-16:00 20:00-23:30"`) and `OpeningHoursSpecification` into a Weekly Schedule.
- Baseline: rules that read day names and times in es, ca and en (`dilluns`, `lunes`, `Monday`, `dl.`, `L-V`, `de 13 a 16h`, `13:00h`, `1pm`).
- LLM: add `hours` to `PlaceDetails`.
- Exact Match scoring, plus a softer per-day accuracy for diagnosis.
- Answerability: the gold opening and closing times appear in the Visible Text.

## Edge cases
- Split shifts (lunch and dinner) on the same day.
- Past midnight: `20:00-02:00` belongs to the opening day. `24:00` and `00:00` as a closing time mean the same thing.
- Open 24 hours, and an explicit `Closed` / `Cerrado` / `Tancat`.
- Day ranges that wrap around the week (`Fr-Mo`).
- Seasonal or holiday hours (`validFrom`/`validThrough`) are not Regular Hours: gold is excluded and counted with a reason.
- Gold that can't be parsed: excluded and counted, never guessed.
- Overlapping or duplicate intervals in gold: merge them before comparing.
- 12-hour clock (`7pm`) on English Pages.

## Out of scope
Holidays, timezone handling (everything is local time in Spain).
