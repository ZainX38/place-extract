# PlaceExtract

Extracting structured details about restaurants from their web pages in Spanish, Catalan and English, and measuring how well different extractors do it.

## Language

**Page**:
One restaurant web page captured from a Common Crawl snapshot, identified by its URL and its position in the crawl archive.
_Avoid_: Document, site, URL

**Manifest**:
The list of Pages that make up the corpus, recording where each one sits in the crawl archive and which Page Language it has.
_Avoid_: Index, dataset list

**Page Language**:
The language that covers most of a Page's visible text: es, ca or en. Taken from the text, never from the HTML `lang` attribute.
_Avoid_: Locale, lang

**Gold Label**:
The correct value of a field for a Page, taken from the Page's own schema.org JSON-LD.
_Avoid_: Ground truth, answer, target

**Scrubbed Page**:
A Page with every form of structured markup removed (JSON-LD, microdata, RDFa, meta/OpenGraph tags), so that only human-visible content remains. Extractors only ever see Scrubbed Pages.
_Avoid_: Clean page, stripped HTML

**Leak**:
Any part of a Gold Label that is still readable by machines in a Scrubbed Page.

**Answerable Field**:
A field whose Gold Label can be found in the visible text of the Scrubbed Page. Only Answerable Fields are scored. The rest are counted and reported, never silently dropped.
_Avoid_: Valid field, present field

## Opening hours

**Weekly Schedule**:
A place's regular opening hours as seven days, each holding zero or more Opening Intervals. A day with no intervals means closed.
_Avoid_: Hours string, timetable, horario

**Opening Interval**:
A period of continuous opening, with an opening time and a closing time. It belongs to the day it opens on, even if it closes after midnight.
_Avoid_: Shift, slot, range

**Exact Match (hours)**:
Two Weekly Schedules are an Exact Match when every day has exactly the same Opening Intervals.

**Regular Hours**:
The opening hours that apply every week, with no date limits. Seasonal and holiday hours are not Regular Hours, and they are not scored.
_Avoid_: Default hours, normal hours

## Other fields

**Place Details**:
The four fields extracted for one Page: address, phone, Weekly Schedule and Cuisine Categories. Any of them may be missing.
_Avoid_: Record, entity, business data

**Cuisine Category**:
One label from a small, fixed, language-neutral list of cuisines (e.g. Mediterranean, Japanese, Tapas). Free-text cuisines in any language are mapped onto this list before comparison.
_Avoid_: Cuisine type, food type, tag

## Extraction

**Visible Text**:
The human-readable text of a Scrubbed Page, including header and footer, which is where addresses and hours usually appear. Every Extractor gets the same Visible Text.
_Avoid_: Clean text, content, body

**Extractor**:
Something that turns Visible Text into Place Details. There are exactly two: the Baseline Extractor and the LLM Extractor.
_Avoid_: Model, pipeline, parser

**Baseline Extractor**:
The cheap Extractor: regular expressions and rules for phone, postcode and hours, plus a small named-entity model (GLiNER) for address and cuisine.
_Avoid_: Small model, regex model

**LLM Extractor**:
The Extractor that asks a large language model for Place Details, with the answer forced to match the Place Details schema.
_Avoid_: AI extractor, Claude extractor

**Extraction Failure**:
An Extractor run that gave no valid Place Details for a Page (invalid output after a retry, an API error, or a crash). It is scored as wrong on every Answerable Field, never skipped.
_Avoid_: Error, null result

## Evaluation

**Gold Audit**:
A manual check of a sample of Pages, where a person judges whether each Gold Label matches what the page really says. It gives the Gold Label accuracy figure.
_Avoid_: Manual labelling, annotation
