# VC Comment Processing

Turns participants' explanations of visual complexity (VC) into a vocabulary
linked to visualization images. The notebooks split paired comments by image,
extract evidence for seven coding topics, and organize researcher-reviewed
phrases into sub-topics and word/stem tables.

See the [research workflow](RESEARCH_WORKFLOW.md) for the method and key results
and the [curation tally](CURATION_TALLY.md) for how researcher contributions were
counted.

![VC workflow from splitting paired comments to image-linked vocabulary and word/stem tables](docs/vc_comment_pipeline.svg)

## Workflow workbook and handoffs

The main workflow uses **[ResultsStepByStep](https://docs.google.com/spreadsheets/d/1cVCOfBjHmcvsyrn7U0CbXoBSksF4JDRqWYm-ZJPbL4k/edit)**.
All tabs below are in that workbook. Notebooks write CSVs under `data_processing/`;
review and copy results back manually, using column headers and the `index`
column to match comparisons, not row positions.

| Tab | GID | Role |
| --- | --- | --- |
| `0.postquestionare_all` | `1540814304` | Paired comparisons, split comments, AI extractions, and human-reviewed phrases |
| `1.phraseCuration` | `1455332435` | Original phrases, AI labels, and reviewed vocabulary labels |
| `2.curatedPhrases` | `517808299` | Curated labels and distinct-image counts, including counts by visualization type |
| `3.topicSubTopics` | `209240136` | Saved taxonomy and phrase assignments |
| `4.0.imageDataCompiled` | `483858074` | Canonical 520-image order, `VisType`, and `NormalizedVC` |
| `4.1.imageTopicPivot`, `4.2.imageSubTopicPivot` | `1209987054`, `2078984146` | Saved image counts by topic and sub-topic |
| `5.0.dictByTopic`, `5.1.dictByVisType`, `5.2.dictCountPivot` | `1353502396`, `1696984989`, `1750206569` | Saved vocabulary summaries |
| `5.2 Dictionary`, `5.3.LiteratureWords` | `1654996673`, `1575493629` | Combined dictionary and literature terms |

| Step | Input and manual handoff | Code and local output |
| --- | --- | --- |
| 0. Split comments | In `0.postquestionare_all`, read `commentCollected` (N) and both image names (C/D). Write the reviewed split comments to O/S. | [Notebook 0](notebooks/0_split_comments.ipynb) → `parsed_comments_results_gpt5mini.csv` |
| 1. Extract evidence | Read the paired comment (N) for topic classification and the split comments (O/S) for per-image extraction. Copy to `ExtractedPhrasesMoreComplex` (P) and `ExtractedPhrasesLessComplex` (T) by `index`. | [Notebook 1](notebooks/1_llm_extraction.ipynb), Sections 2 and 3.1 → `extracted_topics.csv`, `ExtractedPhrasesMoreComplex.csv`, `ExtractedPhrasesLessComplex.csv` |
| 2. Review evidence | Check the extracted wording, topic, image, and complexity direction against the comments. Save the reviewed topic-to-phrase JSON to `CuratePhrasesMoreComplex` (Q) and `CuratePhrasesLessComplex` (U). The signs (+)/(-) describe complexity direction, not emotion. | Manual review in `0.postquestionare_all` |
| 3. Standardize labels and count images | Generate the wide mapping from Q/U and existing labels in `1.phraseCuration`. Refresh that tab by header without overwriting auxiliary columns. Review the `HumanCuration` fields, then run the pivot cell and copy its output to `2.curatedPhrases`. | [Notebook 2](notebooks/2_phrase_curation.ipynb) → `term_mapping_regenerated.csv`, then `phrase_pivot_regenerated.csv` |
| 4. Consolidate phrases | Read `2.curatedPhrases`; review synonym groups, text-similarity suggestions, and sub-topics. For the image-level outputs, also read the comparisons, reviewed mapping, and canonical image order. `3.topicSubTopics` holds the saved taxonomy; notebook 3 exports the taxonomy defined in its code. | [Notebook 3](notebooks/3_phrase_reduction.ipynb) → `phrase_shortlist.csv`, `subtopic_taxonomy.csv`, `phrase_reduction_tracking.csv`, `image_phrase_word_mapping.csv` |
| 5–6. Compile and report | Compile images in the reference order and attach `NormalizedVC` from `4.0.imageDataCompiled`; or summarize words and stems using the reviewed comparison and mapping fields. Both branches need [additional CSVs](#external-artifacts). The combined dictionary and summaries are available in the workbook. | [Notebook 4](notebooks/4_image_compilation.ipynb) → `image_compiled_phrases.csv`, `stem_dictionary.csv`, reports; [notebook 5](notebooks/5_keyword_extraction.ipynb) and [notebook 6](notebooks/6_keyword_stems.ipynb) → `image_phrase_matching.csv`, `unique_words*.csv`, `unique_stems*.csv` |

In `1.phraseCuration`, the original-phrase column is named for the topic
followed by a line break and `(CuratePhrasesMore/LessComplex)`; the code also
accepts a bare topic header. The pivot counts each image once per topic and
curated phrase, using `VisType` from the canonical list where available and
the type from the paired comparison otherwise.
Compare a regenerated pivot with the saved `2.curatedPhrases` before replacing
it. The study totals below describe the saved table, not a fresh aggregation
of the live reviews.

Notebook 1's **optional** Section 6.2 scores a broader image set through
**Sub.Vis2025VisComplexity.PerceivedScoreAndObjectiveMetrics** /
[`FormalExp1800Images`](https://docs.google.com/spreadsheets/d/1N6nK03QiPAM6AELb9kC3beETnKmG6u23/edit#gid=67202923).
It includes the 180 comparison images outside the 520-image reference list.
No other stage needs this score workbook.

## Step 0: Split paired comments by image

[`0_split_comments.ipynb`](notebooks/0_split_comments.ipynb) adapts the study's
`ParseCommentsForEachImageGPT5.ipynb` Colab code and keeps its GPT-5 mini prompt.
The model sees the paired comment and both images. Only run it when you need
to generate split comments; notebook 1 reads the saved split fields.

1. Read **ResultsStepByStep / `0.postquestionare_all`**:
   `ToRemove` (A), `index` (B), `MoreComplexImageName` (C),
   `LessComplexImageName` (D), and `commentCollected` (N). Local mode reads
   `data_table/paired_comparison.csv` with the same headers.
2. Set `RUN_SPLITTER = True` to generate
   `data_processing/parsed_comments_results_gpt5mini.csv`. The notebook resumes
   by `index`; use a fresh checkpoint if the inputs or prompt change. If an
   interrupted write leaves an incomplete checkpoint, repair it before resuming.
3. Review and join the split fields back by `index` to the same tab (the
   comparison CSV if using local mode). Notebooks 1 and 4 both read
   `CommentCollectedOnMoreComplexFig` (O) and
   `CommentCollectedOnLessComplexFig` (S) from that input.

## External artifacts

The repository intentionally does not include every historical intermediate CSV.
Before running the downstream branches, confirm that these files exist under
`data_processing/`:

| File | Consumed by | Required columns or role |
| --- | --- | --- |
| `term_mapping.csv` | notebooks 4 and 5 | Notebook 5 reads `Original`, `AIcurated`, `HumanCurated`; notebook 4 core reads lowercase `original` and `OriginalSign`. A shared export must include both `original` and `Original` with identical phrase values. Optional notebook 4 sentiment reports also use `HumanCurated` and `HumanCuratedSign`. |
| `image_compiled_phrases.csv` | notebook 4 | Existing per-image phrase table used as the compilation source |
| `stem_dictionary.csv` | notebook 4 setup and later dictionary cells | Existing or previously generated original-stem dictionary |
| `phrase_lineage_all_vistypes.csv` | notebook 6 lineage section | Mapping from `original_phrase` to `final_subtopic_phrase` |

Notebook 2 creates `term_mapping_regenerated.csv`, a wide per-topic table. It
does not create the long-format `term_mapping.csv` expected by notebooks 4 and
5. Adapt or export the regenerated table into that schema before using those
notebooks. Likewise, `phrase_lineage_all_vistypes.csv` is not produced by the
current notebook 3 cells and must be supplied if the notebook 6 lineage report
is needed.

Column names are case-sensitive. The reviewed workbook field is
`HumanCuration`, while the downstream long-format file uses `HumanCurated`;
adapt these names explicitly at export. The notebooks do not currently
normalize the two original-phrase column spellings automatically.

Use live mode to pick up workbook edits. To rerun against edited local data,
apply the same handoffs in a working copy of the snapshots; do not overwrite
the checked-in historical evidence. `data_processing/` is ignored by Git.

## Key numbers

| Quantity | Value |
| --- | --- |
| Comparison records | 698 nonempty rows; 685 kept after `ToRemove` |
| Comparisons eligible for Step 0 | 683 in the saved snapshot; two retained records lack image names |
| Canonical image reference list | 520 |
| VC topics / standard VisType categories | 7 / 9 |
| Curated topic-phrase entries | 404 |
| Distinct curated phrases entering reduction | 399 |
| Sub-topics after reduction | 19 (3/3/3/3/2/2/3 per topic) |
| Combined dictionary | 689 entries (688 distinct stem strings); 668 entries from comments and 21 from the literature |

The 7 topics are Data Density / Image Clutter (DDIC), Visual Encoding Clarity
(VEC), Semantics / Text Legibility (STL), Schema (SCH), Color, Symbol, and
Texture Details (CSTD), Aesthetics Uncertainty (AU), and Immediacy / Cognitive
Load (ICL).

These figures are reported workflow totals, not results of a fresh run.
Comparison records are not participant counts. The 520-image canonical list
is a downstream subset, not the full set of source images. The curated table
has 404 topic-phrase entries and 399 distinct phrase strings because five
phrases each belong to two topics. The nine standard VisTypes are reporting
categories; source records also contain other and mixed-type labels. The
combined dictionary count is from `5.2 Dictionary`, not a guaranteed notebook
output size on every rerun.

## Reading the data: two ways

The paired-comparison study table and other supported tabs can be read from the
master Google Sheet or from local CSV copies:

```python
import config
from data_loader import load_paired_comparison, load_workflow_sheet

# Live Google Sheet
pairs = load_paired_comparison(source="master")

# Local copy under data_table/
pairs = load_paired_comparison(source="local")

# Read the saved snapshot for ResultsStepByStep / 2.curatedPhrases.
df = load_workflow_sheet(config.CURATED_PHRASES_GID, source="local")
```

The default source is `config.DATA_SOURCE` (`"master"`). Set
`VC_DATA_SOURCE=local` to use the shipped CSV snapshots where available; an
unmapped or missing local tab prints a message and falls back to the live
Google Sheet. Sheet IDs, tab mappings, topic names, VisTypes, and folder
locations are defined in `config.py`.

`load_workflow_sheet(gid)` and `load_paired_comparison()` use ResultsStepByStep.
For other workbooks, use `load_sheet(spreadsheet_id, gid)`. Local snapshots
are keyed by both identifiers and available for `0.postquestionare_all`,
`1.phraseCuration`, and `2.curatedPhrases`. They are compatible with the
current schemas but are not copies of the latest live data. In particular,
the canonical image list has no checked-in snapshot, so its reads need internet
access even in local mode.

## Notebook summary

| # | Notebook | Purpose | Main outputs |
| --- | --- | --- | --- |
| 0 | [`0_split_comments.ipynb`](notebooks/0_split_comments.ipynb) | Use GPT-5 mini to split each paired comment into observations about each image. Set `RUN_SPLITTER = True` only when splits are needed. | `parsed_comments_results_gpt5mini.csv` |
| 1 | `1_llm_extraction.ipynb` | Classify topics, extract phrases and complexity directions, and aggregate keywords by image | `extracted_topics.csv`, `ExtractedPhrasesMoreComplex.csv`, `ExtractedPhrasesLessComplex.csv`; optional image/VisType summaries |
| 2 | `2_phrase_curation.ipynb` | Rebuild the phrase mapping from all reviewed source-tab phrases | `term_mapping_regenerated.csv`, `phrase_pivot_regenerated.csv` |
| 3 | `3_phrase_reduction.ipynb` | Reduce the reviewed vocabulary into named sub-topics | `phrase_shortlist.csv`, `subtopic_taxonomy.csv`, `phrase_reduction_tracking.csv` |
| 4 | `4_image_compilation.ipynb` | Downstream branch A: compile per-image phrases, sentiments, stems, sub-topics, and reporting tables | `image_compiled_phrases.csv`, `stem_dictionary.csv` |
| 5 | `5_keyword_extraction.ipynb` | Downstream branch B: create lemmatized word tables and image phrase matching | `unique_words*.csv`, `image_phrase_matching.csv` |
| 6 | `6_keyword_stems.ipynb` | Continue branch B with Snowball stem tables; the optional final-phrase lineage section needs an additional lineage CSV | `unique_stems*.csv` |

## Layout

```text
config.py            shared config: sheet IDs, topics, VisTypes, paths, data source
data_loader.py       load_workflow_sheet(), load_paired_comparison(), load_sheet()
requirements.txt
data_table/          local CSV copies of key Google Sheet tabs
data_processing/     notebook outputs (Git-ignored)
notebooks/           0..6 pipeline notebooks
RESEARCH_WORKFLOW.md  standalone researcher-facing method and supplement
CURATION_TALLY.md    AI and human contributions, counting rules, pinned evidence
docs/                shared SVG pipeline diagram
```

## Setup

```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

Run notebooks from the repository root, or use the portable setup cell included
in each notebook. Notebooks 0 and 1 call the OpenAI API; set `OPENAI_API_KEY` in
your environment before running the LLM cells. The spaCy model is required by
notebook 3's per-image section and notebooks 4-6. Internet access is required
for live Google Sheet reads, notebook 0's image downloads, and OpenAI calls.

## Notes

- Notebook 3 uses manual synonym groups plus per-topic TF-IDF and universality
  scoring. The final named sub-topics require expert review.
- Keep the `index` column as the row key when copying notebook results back into
  the source study tab.
- Notebook 1 contains optional keyword and image-analysis sections; use the
  execution guide in the notebook to select the relevant cells.
- Notebook 4 contains optional pivots, sentiment reports, top-k reports, and
   literature-factor analysis after its core compilation cells.
- The local CSV files are snapshots, not automatic two-way synchronizations with
  Google Sheets.
