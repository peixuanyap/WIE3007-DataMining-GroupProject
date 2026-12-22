# AI Usage Log

Required for the report's **AI Usage Disclosure**. Add a row every time GenAI / an LLM / an SLM is used, both inside the pipeline and as a helper (code, writing, debugging).

| Date | Member | Tool / model | Used for | Where (file / section) | Prompt summary or link | Human check done |
|---|---|---|---|---|---|---|
| | Yap Pei Xuan | Gemini (API) | Generate `loan_purpose_text` and `officer_notes` for 1,200 records | `notebooks/01_data_simulation.ipynb` | Full prompt in notebook, cell "GenAI prompt" | Spot-checked 30 rows for realism and consistency with profile |
| | Yap Pei Xuan | Claude | Project structure, code review | `src/utils.py`, notebooks 01, 05 | Repo setup and simulation design | Code reviewed and tested |
| 2026-11-23 | Chen Ruo Qian | OpenAI Codex | Feature-engineering code review | `notebooks/03_feature_engineering.ipynb` | Suggested derived features and checks using correlations and default rates by feature bins | Code checked and tested |
| 2026-11-23 | Chen Ruo Qian | OpenAI Codex | Random Forest implementation | `notebooks/06_model_random_forest.ipynb` | Guided untuned baseline, 5-fold grid search, metric comparison, plots, and artifact saving | Best parameters, metrics, CSV files, figures, and model artifact checked |
| | Tey Zi Ying | FinBERT (ProsusAI/finbert) | Sentiment score of officer notes (-1 to +1) | `notebooks/02_llm_feature_extraction.ipynb` | Local SLM, no prompt; score = P(positive) - P(negative) | Checked score range and that negative notes get low scores |
| | Tey Zi Ying | Gemini (API) | Classify loan_purpose_text into 7 categories and officer_notes into Low/Medium/High risk | `notebooks/02_llm_feature_extraction.ipynb`, cell "GenAI prompt" | Credit-analyst prompt, JSON output, temperature 0, 100 rows per request; the default column was never sent | Spot-checked labels by keyword, default rate rises Low 11% to High 53% |
| | Yap Rou Yi | ChatGPT | EDA explanations and interpretation | `notebooks/04_eda_preprocessing.ipynb` | EDA findings and outlier analysis | Reviewed findings and checked outputs |
| | Yap Rou Yi | ChatGPT | Logistic Regression guidance and result interpretation | `notebooks/08_model_logistic_regression.ipynb` | Model evaluation and coefficient interpretation | Ran code and checked model results |
| 2026-12-22 | Tang Yong Chun | Gemini (Antigravity) | Drafted MLP model and evaluation/SHAP/LLM-interpretation notebooks | `notebooks/09_model_mlp.ipynb`, `notebooks/10_evaluation_interpretation.ipynb` | Guided pipeline, hyperparameter grid, permutation importance, ROC/PR/SHAP plots, and Gemini prompt template | Pending Colab execution and human verification |
| 2026-12-22 | Tang Yong Chun | Gemini (Antigravity) | Business interpretation of model comparison and SHAP drivers | `results/llm_interpretation.md` (from `notebooks/10_evaluation_interpretation.ipynb` prompt) | Grounded prompt saved in `results/llm_interpretation_prompt.txt`; no PII sent; used exact metrics only | Checked every metric, delta, SHAP value, and feature-group share against `results/model_comparison_summary.csv` and `results/best_model_shap.csv` |
