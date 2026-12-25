# Loan Default Prediction with AI-Enhanced Data Mining

**WIE3007 Data Mining – Group Project (2026/2027 Semester 1)**
Faculty of Computer Science and Information Technology, Universiti Malaya

We simulate a Malaysian personal-loan dataset with Generative AI, extract
features from free-text fields using LLMs/SLMs, and compare six
classification models for predicting loan default, with a Decision Tree as
the baseline.

## Team

| Member | Matric No. | GitHub | Branch | Pipeline section | Model |
|---|---|---|---|---|---|
| Yap Pei Xuan (Leader) | 23005028 | @peixuanyap | `peixuan` | Dataset simulation, integration | Decision Tree (baseline) |
| Chen Ruo Qian | 23056238 | @roxifromnowon | `member2` | Feature engineering | Random Forest |
| Tey Zi Ying | 23004929 | @ziyingtey | `member3` | LLM/SLM feature extraction | XGBoost / Gradient Boosting |
| Yap Rou Yi | 23005004 | @ryyap8 | `member4` | EDA & preprocessing | Logistic Regression |
| Tang Yong Chun | 24004601 | @tangyongchun | `member5` | Evaluation & LLM interpretation | Neural Network (MLP) |

## Repository structure

```
├── data/
│   ├── README.md                 # data dictionary
│   ├── raw/dataset_raw.csv       # simulated dataset (notebook 01)
│   └── processed/
│       ├── dataset_llm.csv       # + LLM/SLM features (notebook 02)
│       ├── dataset_final.csv     # + engineered features (notebook 03)
│       ├── train.csv             # fixed 80% split - everyone trains on this
│       └── test.csv              # fixed 20% split - everyone tests on this
├── notebooks/
│   ├── 01_data_simulation.ipynb           # Leader
│   ├── 02_llm_feature_extraction.ipynb    # Member 3
│   ├── 03_feature_engineering.ipynb       # Member 2
│   ├── 04_eda_preprocessing.ipynb         # Member 4
│   ├── 05_model_decision_tree.ipynb       # Leader
│   ├── 06_model_random_forest.ipynb       # Member 2
│   ├── 07_model_xgboost.ipynb             # Member 3
│   ├── 08_model_logistic_regression.ipynb # Member 4
│   ├── 09_model_mlp.ipynb                 # Member 5
│   ├── 10_evaluation_interpretation.ipynb # Member 5
│   └── main.ipynb                         # Leader - final combined notebook
├── src/utils.py                  # shared split, preprocessing, evaluation
├── models/                       # saved trained models (.joblib)
├── results/
│   ├── metrics/                  # one CSV per model (used for comparison)
│   ├── feature_importance/       # one CSV per model
│   └── figures/
├── docs/
│   ├── contribution_tracker.md
│   └── ai_usage_log.md
└── report/                       # final report (PDF/DOCX)
```

## Pipeline

```
01 simulate data ─► 02 LLM/SLM features ─► 03 feature engineering ─► dataset_final.csv
                                                                          │
                                                                    make_split()
                                                                          │
                  04 EDA & preprocessing (build_preprocessor) ◄───────────┤
                                                                          ▼
     05 Decision Tree │ 06 Random Forest │ 07 XGBoost │ 08 LogReg │ 09 MLP
                                                                          │
                                        10 evaluation & LLM interpretation
```

## How to run

All notebooks run on **Google Colab**. Each notebook's first cell clones this
repo and switches to your own branch. See [CONTRIBUTING.md](CONTRIBUTING.md)
for the full team workflow.

Local alternative:

```bash
pip install -r requirements.txt
jupyter notebook   # run notebooks from the repo root
```

## Results

All models use the same stratified 80/20 split (240 test applicants, ~27% default).

| Model | Owner | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|---|
| Logistic Regression | Yap Rou Yi | 0.708 | 0.471 | **0.631** | **0.540** | **0.731** |
| Random Forest | Chen Ruo Qian | **0.763** | 0.569 | 0.508 | 0.537 | 0.726 |
| XGBoost | Tey Zi Ying | 0.717 | 0.481 | 0.585 | 0.528 | 0.730 |
| Decision Tree (baseline) | Yap Pei Xuan | **0.763** | **0.577** | 0.462 | 0.513 | 0.674 |
| Neural Network (MLP) | Tang Yong Chun | 0.729 | 0.500 | 0.415 | 0.454 | 0.672 |

Bold = best in each column. Full details: `results/model_comparison_summary.csv` and `notebooks/10_evaluation_interpretation.ipynb`.
