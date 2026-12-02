# AI and Human Contributions at the Review Checkpoints

## Background and scope

The visual-complexity analysis turns participants' explanations of image comparisons into reviewed phrases, a standardized vocabulary, and sub-topics linked to images. AI assists with extraction and vocabulary suggestions; researchers review the annotations and define the conceptual groupings.

The analysis materials are available in [VC Comment Processing](https://github.com/mling216/vc_comment_processing). This tally follows stages 3–5 of the [research workflow](./RESEARCH_WORKFLOW.md), where researchers review the extracted phrases, standardize the labels, and consolidate the vocabulary.

**AI phrases or labels** are AI suggestions that researchers kept. **Human phrases or labels** are wording introduced during curation instead of, or in addition to, an AI suggestion. Both categories went through human review. The distinction is about what was carried forward, not which entries researchers reviewed. At Stage 3, “AI phrase” means wording the AI selected from a participant's comment, not wording written by AI.

The counts use the saved tables and notebook definitions at repository revision [c7c3b70](https://github.com/mling216/vc_comment_processing/tree/c7c3b70d50b908bcab4b5b560b36022721cf8065), not the live spreadsheets.

## At a glance

| Review stage | Carried forward or processed automatically | Human contribution |
| --- | --- | --- |
| **3. Review extracted phrases** | **635 AI phrases** (30.5% of 2,082 reviewed phrase occurrences) | **1,447 human phrases** (69.5%) with wording not present in the paired AI extraction. Edits and additions cannot be separated reliably. |
| **4. Standardize the vocabulary** | **350 AI labels** (19.7% of 1,777 entries) | **1,424 human labels** (80.1%) that replace an AI label. Three remaining entries (0.2%) contain a dash, not a label. |
| **5. Consolidate phrases and define sub-topics** | **21 phrases** (5.3% of 399 inputs) routed to automatic text-similarity matching; **45** (11.3%) neither redirected nor renamed at initial consolidation | **333 phrases** (83.5%) changed by human-defined grouping or renaming rules: 328 merges and five direct renames. Researchers also defined **19 sub-topics**. |

The denominators are different: Stage 3 counts phrase occurrences within a record and image side, Stage 4 counts original expressions within a topic, and Stage 5 counts distinct input phrases. These counts should not be added across stages.

## Stage 3. Review extracted phrases

In PostquestionareAnalysisGPT5 → 0.postquestionare_all, the saved review fields can be compared with the AI extraction for the same record and image side. An image side is the more-complex or less-complex image in one comparison, not a unique image. There are **869 comparable image sides**, covering 93.3% of the 931 with a saved AI extraction. The other 62 have a blank or malformed review field in the snapshot; that does not mean they were not reviewed.

### Whose wording appears in the reviewed output?

The unit here is a **phrase occurrence**: count the same wording once per image side, even if it is listed under several topics. If researchers keep the wording but change its topic, it still counts as an AI phrase in the wording tally. Capitalization, whitespace, and complexity-sign prefixes do not affect the match.

| Phrase source in the reviewed output | Occurrences | Percentage of 2,082 |
| --- | ---: | ---: |
| **AI phrases** — wording carried forward | 635 | 30.5% |
| **Human phrases** — wording introduced during review | 1,447 | 69.5% |
| **Total reviewed phrase occurrences** | **2,082** | **100.0%** |

Looking from the AI input instead, **635 of 2,089 AI phrase occurrences (30.4%)** carry forward the same wording, and **1,454 (69.6%)** have no wording match in the reviewed output. The 1,454 are not necessarily deletions: shortening a passage can make the original wording disappear and introduce a human-curated phrase. The saved columns do not link each changed phrase to a specific original, so they cannot distinguish one-to-one rewrites from removals, splits, or additions.

Review also changes how phrases are classified. Of **2,120 reviewed topic–phrase assignments**, **563** retain both the AI wording and topic, **106** retain the AI wording under a topic not assigned to that wording by AI, and **1,451** use wording not in the paired AI extraction. In record 380, for example, “more information to process” carried forward under Data Density / Image Clutter, while its Immediacy / Cognitive Load assignment did not. The wording counts as one AI phrase.

Complexity direction is not tallied as a wording edit. Most entries in the saved review fields do not have an explicit sign, and the sign cannot be inferred from the image side.

## Stage 4. Standardize the vocabulary

The saved mapping table corresponding to PostquestionareAnalysisGPT5 → 1.keyword.S&Y(AI+humanCuration) pairs each original expression with an AI-curated label and a human-curated label.

There are **1,777 original-phrase entries across the seven topics**, each with paired AI and human-curation fields. Because both labels refer to the same original expression, this stage gives a direct count of how many AI labels researchers carried forward versus replaced.

| Label carried forward | Entries | Percentage of 1,777 |
| --- | ---: | ---: |
| **AI labels** — AI suggestion kept after review | 350 | 19.7% |
| **Human labels** — reviewer’s label replaces the AI suggestion | 1,424 | 80.1% |
| No label recorded (dash) | 3 | 0.2% |
| **Total** | **1,777** | **100.0%** |

Among the **1,774 entries with a label**, 350 (19.7%) carry an AI label and 1,424 (80.3%) carry a human label. A human label can restore the participant's original wording if AI had proposed something else.

### AI and human labels by topic

Percentages use only entries with a label, as in the research workflow. The
three dash entries all belong to Semantics / Text Legibility.

| Topic | Entries with a label | AI labels kept | Human replacement labels |
| --- | ---: | ---: | ---: |
| Data Density / Image Clutter | 337 | 12 (3.6%) | 325 (96.4%) |
| Visual Encoding Clarity | 289 | 170 (58.8%) | 119 (41.2%) |
| Semantics / Text Legibility | 281 | 59 (21.0%) | 222 (79.0%) |
| Schema | 167 | 13 (7.8%) | 154 (92.2%) |
| Color, Symbol, and Texture Details | 270 | 55 (20.4%) | 215 (79.6%) |
| Aesthetics Uncertainty | 65 | 9 (13.8%) | 56 (86.2%) |
| Immediacy / Cognitive Load | 365 | 32 (8.8%) | 333 (91.2%) |
| **Total** | **1,774** | **350 (19.7%)** | **1,424 (80.3%)** |

Rounding can make a row sum to slightly more or less than 100%.

### Examples

| Original expression | AI-curated label | Human-curated label | Tally category |
| --- | --- | --- | --- |
| a lot of information to take in | information overload | information overload | AI label |
| easy to understand | easy to understand | easy to interpret/read/understand | Human label |
| hard to understand | difficult to understand | hard to interpret/read/understand | Human label |
| large key | large key | - | No label |

These examples are from the saved mapping table. The first three belong to Immediacy / Cognitive Load; “large key” belongs to Semantics / Text Legibility. The other placeholder entries are “Involves words/sentences” and “link.” A dash does not establish whether a phrase was intentionally excluded or awaits a label.

These counts are per original-phrase entry, not per unique label: one label can represent several original expressions. The mapping and reduction-input snapshots also differ slightly, as detailed in Supplement B, so the Stage 4 and Stage 5 inventories cannot be matched row for row.

## Stage 5. Consolidate phrases and define sub-topics

The saved reduction input from ResultsStepByStep → 2.curatedPhrases contains **404 topic–phrase entries representing 399 distinct phrases**. Five phrases appear under two topics.

Unlike Stage 4, these inputs are already curated labels; an unchanged phrase is not necessarily an AI label. The tally separates changes directed by researchers' grouping and renaming rules from phrases sent to automatic similarity matching.

| Route at initial consolidation | Input phrases | Percentage of 399 |
| --- | ---: | ---: |
| **Human-directed change** — merged under a human-defined synonym group (328) or directly renamed (5) | 333 | 83.5% |
| **Automatic matching** — routed to text-similarity matching | 21 | 5.3% |
| **Input wording carried forward** — neither redirected nor directly renamed at this point | 45 | 11.3% |
| **Total** | **399** | **100.0%** |

Researchers defined 16 synonym groups. The notebook chooses a representative for each group by image-association count and redirects the other members. The 333 count reflects how many terms those rules change on the saved input, not how many individual edits researchers made by hand. For example, the rules directly rename “much/more data/info/info spread” to “much/little data/info.”

The 21 phrases routed to similarity matching are rare phrases outside those groups. The matcher uses word overlap (TF-IDF and cosine similarity), not a language model. The saved material does not show how many of those matches researchers kept or changed. Likewise, the 45 unchanged inputs are counted before later filtering and sub-topic assignment; they are not a final retention count.

The taxonomy defines **19 sub-topics across seven broad topics**. To count manual changes after the initial consolidation, including overrides of similarity matches, the saved suggestions would need to be paired with the final review decisions.

---

# Supplement: Counting Definitions and Evidence

## A. How the counts were calculated

1. **Review coverage:** The comparison snapshot has 685 retained records after removing the wholly empty row and records flagged for exclusion. Compare the extraction and reviewed-phrase cells only when both can be read as valid JSON. Do not repair malformed cells or treat blank cells as rejections.
2. **Phrase wording:** Within each record and image side, strip leading (+)/(−) signs, collapse whitespace, and ignore case. Preserve other punctuation and wording. Count each phrase once per side, regardless of topic. If wording occurs in both fields, count it as an AI phrase; if it occurs only in the reviewed field, count it as a human phrase.
3. **Topic assignments:** Count distinct `(topic, phrase)` pairs within each record and image side. Map the historical names “Density / Clutter” and “Encoding Clarity” to their current equivalents before comparing. If a reviewed assignment has the same wording but no matching AI topic for that wording, count it separately as a topic assignment introduced in review.
4. **Vocabulary labels:** For each topic, compare the AIcurated and HumanCuration values for each nonempty original expression after trimming edge whitespace. Ignoring capitalization and internal whitespace does not change the result. A dash in the HumanCuration field is tallied separately. The table has 365 physical rows with seven side-by-side topic blocks; the denominator is the 1,777 populated original-phrase entries across those blocks.
5. **Reduction rules:** Sum `num_images` by distinct phrase string. In each active synonym group, the notebook selects the member with the highest summed count, with ties broken by group order. Of 251 phrases with a count below three, 229 redirect by group, one is a group representative, and 21 route to similarity matching. After accounting for those routes, count direct renames by checking which remaining input phrases are in the notebook's renaming table. One rename key is already among the group redirects and is not counted twice. The similarity scores, later filtering, and final assignments were not rerun for this tally.
6. **Percentages:** Weight each entry equally and round to one decimal place. Rounding can make percentages sum to slightly more or less than 100%.

| Availability of the two annotation fields | More-complex side | Less-complex side | Total |
| --- | ---: | ---: | ---: |
| Both populated and valid JSON | 627 | 242 | 869 |
| AI populated; reviewed field blank | 14 | 37 | 51 |
| AI populated; reviewed field malformed | 9 | 2 | 11 |
| Both blank | 35 | 404 | 439 |
| **Total possible image sides** | **685** | **685** | **1,370** |

The strict-parser exclusions are:

| Reviewed field | Source record keys |
| --- | --- |
| More-complex image | 333, 120, 144, 391, 399, 458, 50, 142, 503 |
| Less-complex image | 149, 332 |

These exclusions concern the saved cells' syntax, not the validity of the participants' comments. The phrase-curation notebook attempts repairs for some malformed JSON; the conservative comparison here does not use that repaired-data pathway.

Reconciliation checks:

- Stage 3 wording: `635 + 1,454 = 2,089` AI phrases before review; `635 + 1,447 = 2,082` phrases in the reviewed output.
- Stage 3 topic assignments: `563 + 2,869 = 3,432` AI assignments before review; `563 + 106 + 1,451 = 2,120` assignments in the reviewed output.
- Stage 4 vocabulary entries: `350 + 1,424 + 3 = 1,777`.
- Stage 5 consolidation: `328 + 5 + 21 + 45 = 399`.

## B. Differences between the mapping and reduction-input snapshots

The Stage 4 human-curation column contains 408 distinct topic–value pairs, counting the dash as a field value. It shares 403 pairs with the 404 entries in the Stage 5 reduction input. The six pairs below occur in only one snapshot.

| Topic | Label | Present only in |
| --- | --- | --- |
| Semantics / Text Legibility | - | Mapping table |
| Semantics / Text Legibility | values in the middle | Mapping table |
| Visual Encoding Clarity | fine/layered details | Mapping table |
| Visual Encoding Clarity | take longer to derive patterns or separate main data from images | Mapping table |
| Visual Encoding Clarity | take longer to understand | Mapping table |
| Visual Encoding Clarity | values in the middle | Reduction input |

“values in the middle” occurs under different topics in the two tables. This is an observed topic-label difference, not evidence of a documented human reassignment.

## C. Sources

The calculations use the fixed repository files below. Spreadsheet names identify their corresponding workflow checkpoints; live spreadsheet edits are outside this tally.

| Evidence | Fixed source |
| --- | --- |
| PostquestionareAnalysisGPT5 → 0.postquestionare_all: comparison records, extraction, and reviewed phrases | [Source comparison snapshot](https://github.com/mling216/vc_comment_processing/blob/c7c3b70d50b908bcab4b5b560b36022721cf8065/data_table/paired_comparison.csv) |
| PostquestionareAnalysisGPT5 → 1.keyword.S&Y(AI+humanCuration): original, AI-curated, and human-curated expressions | [Phrase-mapping snapshot](https://github.com/mling216/vc_comment_processing/blob/c7c3b70d50b908bcab4b5b560b36022721cf8065/data_table/phrase_curation.csv) |
| ResultsStepByStep → 2.curatedPhrases: reduction input and image-association counts | [Curated phrase snapshot](https://github.com/mling216/vc_comment_processing/blob/c7c3b70d50b908bcab4b5b560b36022721cf8065/data_table/curated_phrases.csv) |
| Topic aliases, JSON-repair pathway, and manually supplied mapping values | [Phrase-curation notebook](https://github.com/mling216/vc_comment_processing/blob/c7c3b70d50b908bcab4b5b560b36022721cf8065/notebooks/2_phrase_curation.ipynb) |
| Manual synonym groups, representative-selection rules, similarity matching, and taxonomy | [Phrase-reduction notebook](https://github.com/mling216/vc_comment_processing/blob/c7c3b70d50b908bcab4b5b560b36022721cf8065/notebooks/3_phrase_reduction.ipynb) |
| Assembly of reviewed-phrase fields from intermediate annotation columns | [Extraction and annotation notebook](https://github.com/mling216/vc_comment_processing/blob/c7c3b70d50b908bcab4b5b560b36022721cf8065/notebooks/1_llm_extraction.ipynb) |
