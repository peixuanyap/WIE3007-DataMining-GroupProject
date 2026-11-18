"""
Shared utilities for the WIE3007 Data Mining Group Project.

EVERY member must use these functions so that all models are:
  * trained and tested on the SAME rows        -> load_split()
  * preprocessed the same way                  -> build_preprocessor()
  * scored with the SAME metrics               -> evaluate()

Typical use in a model notebook:
    from src.utils import load_split, build_preprocessor, evaluate, save_model
    X_train, X_test, y_train, y_test = load_split()
    pipe = Pipeline([("prep", build_preprocessor(X_train, scale=True)),
                     ("model", LogisticRegression(max_iter=1000))])
    pipe.fit(X_train, y_train)
    evaluate(pipe, X_test, y_test, model_name="Logistic Regression", owner="Member 4")
    save_model(pipe, "Logistic Regression")

Only the team leader runs make_split().
"""

import os
import re
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# ---------------------------------------------------------------------------
# Fixed settings - DO NOT change without telling the whole team
# ---------------------------------------------------------------------------
RANDOM_STATE = 42
TEST_SIZE = 0.2
TARGET = "default"                       # 1 = customer defaulted, 0 = did not

RAW_PATH = "data/raw/dataset_raw.csv"            # output of notebook 01
LLM_PATH = "data/processed/dataset_llm.csv"      # output of notebook 02
FINAL_PATH = "data/processed/dataset_final.csv"  # output of notebook 03
TRAIN_PATH = "data/processed/train.csv"
TEST_PATH = "data/processed/test.csv"
METRICS_DIR = "results/metrics"
FIGURES_DIR = "results/figures"
MODELS_DIR = "models"

# Columns that are never used directly as model features
ID_COLS = ["customer_id"]
TEXT_COLS = ["loan_purpose_text", "officer_notes"]   # replaced by LLM features
NON_FEATURE_COLS = ID_COLS + TEXT_COLS


def _slug(name):
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


# ---------------------------------------------------------------------------
# Train / test split
# ---------------------------------------------------------------------------
def make_split(data_path=FINAL_PATH, target=TARGET):
    """LEADER ONLY: create the fixed train/test files.

    Stratified, so train and test keep the same default rate.
    Run once on the draft dataset (so members can start), then once more
    on the final dataset after LLM + engineered features are added.
    """
    df = pd.read_csv(data_path)
    train_df, test_df = train_test_split(
        df, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=df[target]
    )
    os.makedirs(os.path.dirname(TRAIN_PATH), exist_ok=True)
    train_df.to_csv(TRAIN_PATH, index=False)
    test_df.to_csv(TEST_PATH, index=False)
    print(f"Source: {data_path}")
    print(f"Train: {len(train_df)} rows | Test: {len(test_df)} rows")
    print(f"Default rate - train: {train_df[target].mean():.3f} | "
          f"test: {test_df[target].mean():.3f}")


def load_split(target=TARGET, drop_cols=None):
    """EVERYONE: load the fixed train/test sets.

    ID and raw text columns are dropped automatically.
    drop_cols: any extra columns you want to exclude.
    Returns X_train, X_test, y_train, y_test.
    """
    train_df = pd.read_csv(TRAIN_PATH)
    test_df = pd.read_csv(TEST_PATH)
    drop = [target] + NON_FEATURE_COLS + (drop_cols or [])
    X_train = train_df.drop(columns=drop, errors="ignore")
    X_test = test_df.drop(columns=drop, errors="ignore")
    return X_train, X_test, train_df[target], test_df[target]


# ---------------------------------------------------------------------------
# Preprocessing (Member 4 owns improvements to this function)
# ---------------------------------------------------------------------------
def build_preprocessor(X, scale=False):
    """Shared preprocessing step to put at the start of every model Pipeline.

    * numeric columns  -> median imputation (+ standard scaling if scale=True)
    * text/categorical -> most-frequent imputation + one-hot encoding

    scale=True  for Logistic Regression, MLP, k-NN
    scale=False for tree models (Decision Tree, Random Forest, XGBoost)
    """
    num_cols = X.select_dtypes(include="number").columns.tolist()
    cat_cols = X.select_dtypes(exclude="number").columns.tolist()

    num_steps = [("impute", SimpleImputer(strategy="median"))]
    if scale:
        num_steps.append(("scale", StandardScaler()))

    cat_steps = [
        ("impute", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ]

    return ColumnTransformer(
        [("num", Pipeline(num_steps), num_cols),
         ("cat", Pipeline(cat_steps), cat_cols)],
        verbose_feature_names_out=False,
    )


# ---------------------------------------------------------------------------
# Evaluation
# ---------------------------------------------------------------------------
def evaluate(model, X_test, y_test, model_name, owner, save=True):
    """EVERYONE: score a trained model on the shared test set.

    Saves results/metrics/<model_name>.csv (one file per model, so members
    never overwrite each other). Returns a dict of metrics.
    """
    y_pred = model.predict(X_test)

    if hasattr(model, "predict_proba"):
        y_score = model.predict_proba(X_test)[:, 1]
    elif hasattr(model, "decision_function"):
        y_score = model.decision_function(X_test)
    else:
        y_score = None

    results = {
        "model": model_name,
        "owner": owner,
        "accuracy": round(accuracy_score(y_test, y_pred), 4),
        "precision": round(precision_score(y_test, y_pred, zero_division=0), 4),
        "recall": round(recall_score(y_test, y_pred, zero_division=0), 4),
        "f1": round(f1_score(y_test, y_pred, zero_division=0), 4),
        "roc_auc": round(roc_auc_score(y_test, y_score), 4) if y_score is not None else None,
    }

    print(f"=== {model_name} ({owner}) ===")
    for k, v in results.items():
        if k not in ("model", "owner"):
            print(f"{k:>10}: {v}")
    tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()
    print(f"Confusion matrix: TN={tn} FP={fp} FN={fn} TP={tp}")

    if save:
        os.makedirs(METRICS_DIR, exist_ok=True)
        path = os.path.join(METRICS_DIR, f"{_slug(model_name)}.csv")
        pd.DataFrame([results]).to_csv(path, index=False)
        print(f"Saved metrics to {path}")

    return results


def load_all_results():
    """Combine every model's metrics file into one comparison table."""
    if not os.path.isdir(METRICS_DIR):
        return pd.DataFrame()
    frames = [pd.read_csv(os.path.join(METRICS_DIR, f))
              for f in sorted(os.listdir(METRICS_DIR)) if f.endswith(".csv")]
    if not frames:
        return pd.DataFrame()
    return (pd.concat(frames, ignore_index=True)
            .sort_values("f1", ascending=False)
            .reset_index(drop=True))


# ---------------------------------------------------------------------------
# Saving models and figures
# ---------------------------------------------------------------------------
def save_model(model, model_name):
    """Save a fitted model/pipeline to models/<model_name>.joblib so the
    evaluation notebook can reload it for ROC curves and interpretation."""
    os.makedirs(MODELS_DIR, exist_ok=True)
    path = os.path.join(MODELS_DIR, f"{_slug(model_name)}.joblib")
    joblib.dump(model, path)
    print(f"Saved model to {path}")
    return path


def load_model(model_name):
    return joblib.load(os.path.join(MODELS_DIR, f"{_slug(model_name)}.joblib"))


def save_figure(fig, filename):
    """Save a matplotlib figure to results/figures/<filename>.png"""
    os.makedirs(FIGURES_DIR, exist_ok=True)
    path = os.path.join(FIGURES_DIR, f"{filename}.png")
    fig.savefig(path, dpi=150, bbox_inches="tight")
    print(f"Saved figure to {path}")
    return path
