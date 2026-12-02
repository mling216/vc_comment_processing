"""
Central configuration for the VC comment-processing pipeline.

Everything that varies between environments (data source, sheet IDs, folder
locations, the canonical topic/VisType vocabulary) lives here so the notebooks
stay clean and portable.
"""
import os

# ---------------------------------------------------------------------------
# Repository layout
# ---------------------------------------------------------------------------
REPO_ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(REPO_ROOT, "data_processing")   # notebook outputs
DATA_TABLE = os.path.join(REPO_ROOT, "data_table")      # local sheet copies
os.makedirs(DATA_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# Where to read the input tables from
#   "master" -> live Google Sheet (needs internet; always current)
#   "local"  -> historical CSVs under data_table/ where available; otherwise live
# Override per-call with load_sheet(..., source="master"|"local").
# ---------------------------------------------------------------------------
DATA_SOURCE = os.environ.get("VC_DATA_SOURCE", "master")

# ResultsStepByStep: canonical workbook for the comment-to-dictionary pipeline.
MASTER_SHEET_ID = "1cVCOfBjHmcvsyrn7U0CbXoBSksF4JDRqWYm-ZJPbL4k"
PAIRED_GID = "1540814304"           # 0.postquestionare_all
PHRASE_CURATION_GID = "1455332435"  # 1.phraseCuration
CURATED_PHRASES_GID = "517808299"   # 2.curatedPhrases
IMAGE_DATA_GID = "483858074"        # 4.0.imageDataCompiled

VC_SCORE_SHEET_ID = "1N6nK03QiPAM6AELb9kC3beETnKmG6u23"
VC_SCORE_GID = "67202923"          # Optional scores outside the canonical image list

# Schema-compatible study snapshots; historical values are preserved.
LOCAL_SHEET_MAP = {
    (MASTER_SHEET_ID, PAIRED_GID): "paired_comparison.csv",
    (MASTER_SHEET_ID, PHRASE_CURATION_GID): "phrase_curation.csv",
    (MASTER_SHEET_ID, CURATED_PHRASES_GID): "curated_phrases.csv",
}

# ---------------------------------------------------------------------------
# Canonical vocabulary shared across the whole pipeline
# ---------------------------------------------------------------------------
TOPICS = [
    "Data Density / Image Clutter",
    "Visual Encoding Clarity",
    "Semantics / Text Legibility",
    "Schema",
    "Color, Symbol, and Texture Details",
    "Aesthetics Uncertainty",
    "Immediacy / Cognitive Load",
]

TOPIC_ABBREV = {
    "Data Density / Image Clutter": "DDIC",
    "Visual Encoding Clarity": "VEC",
    "Semantics / Text Legibility": "STL",
    "Schema": "SCH",
    "Color, Symbol, and Texture Details": "CSTD",
    "Aesthetics Uncertainty": "AU",
    "Immediacy / Cognitive Load": "ICL",
}

VIS_TYPES = [
    "Area", "Bar", "Cont.-ColorPatn", "Glyph", "Grid",
    "Line", "Node-link", "Point", "Text",
]
