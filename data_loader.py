"""
Data loader — the single place that knows how to fetch a sheet/table.

Two ways to read the paired-comparison data (and any other tab):
  1. from the configured Google Sheets (``source="master"``, live)
  2. from a local snapshot under data_table/, falling back to the live tab

Use `load_paired_comparison()` for the study table, `load_workflow_sheet(gid)`
for any ResultsStepByStep tab, and `load_sheet(spreadsheet_id, gid)` for other
workbooks. The default source comes from `config.DATA_SOURCE`.
"""
import os
import pandas as pd

import config


def _google_export_url(spreadsheet_id: str, gid: str) -> str:
    return (
        f"https://docs.google.com/spreadsheets/d/{spreadsheet_id}"
        f"/export?gid={gid}&format=csv"
    )


def load_sheet(spreadsheet_id: str, gid, source: str | None = None) -> pd.DataFrame:
    """Load one worksheet as a DataFrame.

    Parameters
    ----------
    spreadsheet_id : Google Sheets workbook ID.
    gid : worksheet gid (int or str).
    source : "master" (Google) or "local" (data_table/ CSV). Defaults to
        ``config.DATA_SOURCE``.
    """
    gid = str(gid)
    source = source or config.DATA_SOURCE

    if source == "local":
        fname = config.LOCAL_SHEET_MAP.get((spreadsheet_id, gid))
        if fname:
            path = os.path.join(config.DATA_TABLE, fname)
            if os.path.exists(path):
                return pd.read_csv(path)
        # No local copy registered/found -> fall back to the live sheet.
        print(f"[data_loader] no local copy for {spreadsheet_id}, gid={gid}; reading the live tab")

    return pd.read_csv(_google_export_url(spreadsheet_id, gid))


def load_workflow_sheet(gid: str | int, source: str | None = None) -> pd.DataFrame:
    """Load a tab from the ResultsStepByStep workbook."""
    return load_sheet(config.MASTER_SHEET_ID, gid, source=source)


def load_paired_comparison(source: str | None = None) -> pd.DataFrame:
    """Load ResultsStepByStep / 0.postquestionare_all without applying ToRemove."""
    return load_workflow_sheet(config.PAIRED_GID, source=source)


def image_vistype_lookup(pairs: pd.DataFrame, canonical: pd.DataFrame) -> dict[str, str]:
    """Use the canonical image types, filling gaps from the paired-comparison rows."""
    types: dict[str, str] = {}
    sources = (
        (canonical, "imageName", "VisType"),
        (pairs, "MoreComplexImageName", "VisTypesMoreComplexImageType"),
        (pairs, "LessComplexImageName", "VisTypesLessComplexImageType"),
    )
    for frame, image_col, type_col in sources:
        for image, vis_type in frame[[image_col, type_col]].dropna().itertuples(index=False, name=None):
            image, vis_type = image.strip(), vis_type.strip()
            if image and image != "." and vis_type:
                types.setdefault(image, vis_type)
    return types


def original_phrase_column(columns: pd.Index, topic: str) -> str:
    """Resolve the original-phrase header used by the mapping sheets and snapshot."""
    for header in (f"{topic}\n(CuratePhrasesMore/LessComplex)", topic):
        if header in columns:
            return header
    raise KeyError(f"No original-phrase column for topic {topic!r}.")
