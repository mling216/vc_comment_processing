# From Participant Comments to a Visual-Complexity Vocabulary

Participants compared pairs of visualization images and explained why one looked more or less complex. Their comments describe what they noticed, such as overlapping marks, unfamiliar layouts, or labels that took time to read. The analysis turns these explanations into a vocabulary while keeping the link to the original comments and images. The notebooks and saved study tables are available in the [VC Comment Processing repository](https://github.com/mling216/vc_comment_processing).

## Workflow and key results

The source comments are in **PostquestionareAnalysisGPT5 / 0.postquestionare_all**. The mapping and vocabulary checkpoints are split between **PostquestionareAnalysisGPT5** and **ResultsStepByStep**. The latter also has a tab called **0.postquestionare_all**; it is a separate table used for image-level analysis.

| Stage | What happens | Key result |
| --- | --- | --- |
| **1. Prepare comparisons and split comments by image** | Apply the study's exclusions. GPT-5 mini sees the paired comment and both images, labeled by which was judged more complex. It assigns observations to each image without assuming that “left” or “image 1” corresponds to the order in which the images are sent. | **685 of 698** nonempty comparison records were retained. Two lacked image names, leaving **683 eligible for splitting** in the saved snapshot. |
| **2. Extract topics and supporting phrases** | A language model classifies the paired comment using seven coding topics and quotes supporting phrases from each image's split comment. It marks whether the participant says a feature increases (+) or decreases (-) complexity. | Each extracted phrase is linked to an image and a topic. A phrase can support more than one topic. |
| **3. Review phrases in context** | Researchers check the wording, topic, image, and complexity direction against the original comment and add relevant wording the model missed. | Among **2,082** comparable reviewed phrase occurrences, **635 (30.5%)** kept AI-selected wording and **1,447 (69.5%)** used wording absent from the paired AI output. |
| **4. Standardize the vocabulary** | Researchers bring different expressions of the same idea under a common label. The original wording remains linked to that label in **PostquestionareAnalysisGPT5 / 1.keyword.S&Y(AI+humanCuration)**. | Of **1,774** entries with labels, **350 (19.7%)** kept the AI suggestion and **1,424 (80.3%)** received a human replacement label. |
| **5. Construct the sub-topics** | Starting from **ResultsStepByStep / 2.curatedPhrases**, researchers use synonym groups and renames to consolidate labels. Text similarity suggests matches for remaining rare phrases. Researchers define the sub-topics. | **404 topic–phrase entries** represent **399 distinct phrases**. Initial rules merged or renamed **333**; **21** went to similarity matching and **45** stayed unchanged at that point. The taxonomy has **19 sub-topics**. |
| **6. Link the vocabulary to images and summarize it** | Link curated phrases and sub-topics back to images using **ResultsStepByStep / 1.phraseCuration**. Summarize the vocabulary across nine standard visualization types and group related word forms (such as “color” and “colored”) into stems. | Image-level results are aligned to the **520-image** reference in **ResultsStepByStep / 4.0.imageDataCompiled**. The reported combined dictionary has **689 stems**: **668** from comments and **21** from the literature. |

These are different counts: 685 counts comparisons, not participants; 683 counts comparisons with the inputs needed for splitting, not completed splits; and 520 is the size of the reference list, not the number of images with usable annotations. The complete historical dictionary inputs are not included in the repository, so the 689-stem total is reported rather than independently reconstructed.

The [curation tally](./CURATION_TALLY.md) documents the saved records, the breakdown by topic, and the counting rules. A phrase or label that researchers kept still counts as AI-selected. The wording tally does not distinguish individual rewrites from additions or removals, and human review is not an estimate of agreement between coders. The vocabulary tells us what participants noticed, not what caused their complexity judgments.

## The seven topics and 19 sub-topics

The coding scheme covers six visual-complexity dimensions and one viewer-response topic, **Immediacy / Cognitive Load**. The sub-topics organize the curated phrases, not the full stem dictionary.

| Coding topic | Sub-topics |
| --- | --- |
| Data Density / Image Clutter | Information Volume; Element Quantity; Visual Clutter & Overlap |
| Visual Encoding Clarity | Graphical Forms & Primitives; Position, Scale & Organization; Encoding Interpretability |
| Semantics / Text Legibility | Annotations & Labels; Text Volume & Content; Typography & Readability |
| Schema | Domain Familiarity; Dimensionality & Structure; Abstraction Level |
| Color, Symbol, and Texture Details | Color Palette & Contrast; Symbols & Texture |
| Aesthetics Uncertainty | Visual Disorganization; Perceptual Ambiguity |
| Immediacy / Cognitive Load (viewer response) | Interpretive Difficulty; Semantic Clarity; Processing Time & Effort |

## A worked example

In comparison **380**, a participant described **VisC.251.7.png** by writing, “There is more information to process in the first image.” GPT-5 mini selected *more information to process* under both clutter and cognitive load. Review kept the wording under Data Density / Image Clutter only, so it counts as AI-selected wording. Researchers replaced the suggested vocabulary label with *much/more data/info/info spread*. The reduction rules then renamed it *much/little data/info* and placed it under **Information Volume**.

The [comparison snapshot](https://github.com/mling216/vc_comment_processing/blob/c7c3b70d50b908bcab4b5b560b36022721cf8065/data_table/paired_comparison.csv) and [mapping snapshot](https://github.com/mling216/vc_comment_processing/blob/c7c3b70d50b908bcab4b5b560b36022721cf8065/data_table/phrase_curation.csv) record the annotation and the human label. The final name and sub-topic come from the [reduction rules](https://github.com/mling216/vc_comment_processing/blob/c7c3b70d50b908bcab4b5b560b36022721cf8065/notebooks/3_phrase_reduction.ipynb), not a saved image-level result. The original comment still tells us *how* information volume mattered here: it increased perceived complexity.

---

## Supplement: Sources and reproduction

![Six stages, from selecting comparisons and splitting comments by image to compiling vocabulary and word/stem tables](./docs/vc_comment_pipeline.svg)

**Figure S1.** From paired comments to an image-linked vocabulary.

### Spreadsheet checkpoints

| Spreadsheet | Tab | Role |
| --- | --- | --- |
| PostquestionareAnalysisGPT5 | [0.postquestionare_all](https://docs.google.com/spreadsheets/d/1gfeYdT-RxLq9tvNpfv_P8AIKg2eSz6-8bSv5zUJsWEc/edit#gid=1103808983) | Source comparisons, split comments, extractions, and reviewed phrases |
| PostquestionareAnalysisGPT5 | [1.keyword.S&Y(AI+humanCuration)](https://docs.google.com/spreadsheets/d/1gfeYdT-RxLq9tvNpfv_P8AIKg2eSz6-8bSv5zUJsWEc/edit#gid=1166121277) | AI suggestions and human-curated labels |
| ResultsStepByStep | [0.postquestionare_all](https://docs.google.com/spreadsheets/d/1cVCOfBjHmcvsyrn7U0CbXoBSksF4JDRqWYm-ZJPbL4k/edit#gid=1540814304) | Separate table with comparison, split-comment, and review fields for downstream image-level work |
| ResultsStepByStep | [1.phraseCuration](https://docs.google.com/spreadsheets/d/1cVCOfBjHmcvsyrn7U0CbXoBSksF4JDRqWYm-ZJPbL4k/edit#gid=1455332435) | Original-to-curated phrase mappings for image-level analysis |
| ResultsStepByStep | [2.curatedPhrases](https://docs.google.com/spreadsheets/d/1cVCOfBjHmcvsyrn7U0CbXoBSksF4JDRqWYm-ZJPbL4k/edit#gid=517808299) | Curated phrases and their image counts |
| ResultsStepByStep | [4.0.imageDataCompiled](https://docs.google.com/spreadsheets/d/1cVCOfBjHmcvsyrn7U0CbXoBSksF4JDRqWYm-ZJPbL4k/edit#gid=483858074) | Canonical image list used to align the phrase mappings |

### Code and handoffs

- **Prepare and extract:** [Notebook 0](./notebooks/0_split_comments.ipynb) adapts the original `ParseCommentsForEachImageGPT5.ipynb` Colab code. It reads `commentCollected` and both image names and writes `data_processing/parsed_comments_results_gpt5mini.csv`. Review and merge `CommentCollectedOnMoreComplexFig` and `CommentCollectedOnLessComplexFig` back into the input table by `index` before running [notebook 1](./notebooks/1_llm_extraction.ipynb). If the split comments are already available, skip notebook 0.
- **Review and group:** [Notebook 2](./notebooks/2_phrase_curation.ipynb) reads the human-reviewed spreadsheet fields and reconstructs the mappings. [Notebook 3](./notebooks/3_phrase_reduction.ipynb) exports the taxonomy, the phrase-tracking table, and the image-linked vocabulary. It matches remaining rare phrases using word overlap (TF-IDF and cosine similarity); check weak matches and unmapped phrases in the tracking table.
- **Summarize:** [Notebook 4](./notebooks/4_image_compilation.ipynb) compiles image-level data. [Notebook 5](./notebooks/5_keyword_extraction.ipynb) extracts words, and [notebook 6](./notebooks/6_keyword_stems.ipynb) groups word forms using Snowball stemming.

For Step 0 column names, metadata sources, and the files required to run the downstream notebooks, see the [technical README](./README.md). The [saved tables](./data_table) can be used in place of supported live worksheets. The notebooks write local files; they do not synchronize either spreadsheet.
