"""
preprocess.py — Data preparation for the AI Architecture Maturity pipeline.
Loads survey_latam_2026.csv, applies encodings, drops AI-Native (n=1), and
returns X, y, and metadata needed for reproducible experiments.

Part of: 05_pipeline / Research Methods & Scientific Integrity in AI — UNMSM
Author:  Jorge M. Valenzuela P.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder


CATEGORICAL_FEATURES = [
    "sector",               # Q1 — also protected attribute for bias audit
    "ai_tech_type",         # Q2 — ai_technology_type dimension
    "business_capability",  # Q4
    "external_dependency",  # Q5
    "data_type",            # Q6
    "app_integration",      # Q7 — integration_with_existing_apps dimension
    "human_oversight",      # Q8 — human_oversight_mechanism dimension
    "reversibility",        # Q9 — reversibility dimension
]
ORDINAL_FEATURE  = "autonomy_level"   # Q3 — already numeric 1–6 after extraction
TARGET_COL       = "transformation_stage"   # Q10 — binary: Tradicional / AI-Augmented
PROTECTED_ATTR   = "sector"                 # Q1 — for Session 11 bias audit


def load_and_encode(csv_path: str, seed: int = 42):
    """
    Loads the survey CSV, removes the AI-Native class (n=1), encodes features,
    and returns X, y arrays plus a metadata dict.

    Returns
    -------
    X          : np.ndarray  (n_samples, n_features)
    y          : np.ndarray  (n_samples,) — 0=AI-Augmented, 1=Tradicional
    meta       : dict with encoders, feature names, protected-attribute index,
                 and the raw DataFrame for fairness analysis
    """
    df = pd.read_csv(csv_path)

    # ── AI-Native removal — design decision ──────────────────────────────────
    # AI-Native has n=1 in the LatAm 2026 sample.  A 3-class classifier with
    # n=1 in one class cannot be trained, split, or evaluated. The response is
    # retained in the documentation as a boundary-case finding: AI-Native
    # organisations exist in the LatAm ecosystem but are statistically absent
    # at the current sample size. When the English-language international survey
    # is deployed, this class will be revisited.
    ai_native_mask = df[TARGET_COL] == "AI-Native"
    n_removed = ai_native_mask.sum()
    df = df[~ai_native_mask].reset_index(drop=True)

    # ── Encode categoricals ───────────────────────────────────────────────────
    le_map = {}
    df_enc = df.copy()
    for col in CATEGORICAL_FEATURES:
        le = LabelEncoder()
        df_enc[col + "_enc"] = le.fit_transform(df_enc[col])
        le_map[col] = le

    feature_cols = [c + "_enc" for c in CATEGORICAL_FEATURES] + [ORDINAL_FEATURE]
    X = df_enc[feature_cols].values

    le_target = LabelEncoder()
    y = le_target.fit_transform(df_enc[TARGET_COL].values)

    protected_idx = feature_cols.index(PROTECTED_ATTR + "_enc")

    meta = {
        "feature_names":    feature_cols,
        "feature_names_clean": [c.replace("_enc", "") for c in feature_cols],
        "le_map":           le_map,
        "le_target":        le_target,
        "protected_attr":   PROTECTED_ATTR,
        "protected_idx":    protected_idx,
        "n_removed_ai_native": int(n_removed),
        "n_working":        len(df),
        "df_raw":           df,
        "df_enc":           df_enc,
    }
    return X, y, meta
