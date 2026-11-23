# AI Usage Log

Required for the report's **AI Usage Disclosure**. Add a row every time
GenAI / an LLM / an SLM is used, both inside the pipeline and as a helper
(code, writing, debugging).

| Date | Member | Tool / model | Used for | Where (file / section) | Prompt summary or link | Human check done |
|---|---|---|---|---|---|---|
| | Yap Pei Xuan | Gemini (API) | Generate `loan_purpose_text` and `officer_notes` for 1,200 records | `notebooks/01_data_simulation.ipynb` | Full prompt in notebook, cell "GenAI prompt" | Spot-checked 30 rows for realism and consistency with profile |
| | Yap Pei Xuan | Claude | Project structure, shared `utils.py`, data simulation code | `src/utils.py`, notebooks 01, 05 | Repo setup and simulation design | Code reviewed and tested |

| 2026-11-23 | Chen Ruo Qian | OpenAI Codex | Feature-engineering code review | `notebooks/03_feature_engineering.ipynb` | Suggested derived features and checks using correlations and default rates by feature bins | Code checked and tested|
| 2026-11-23 | Chen Ruo Qian | OpenAI Codex | Random Forest implementation | `notebooks/06_model_random_forest.ipynb` | Guided untuned baseline, 5-fold grid search, metric comparison, plots, and artifact saving | Best parameters, metrics, CSV files, figures, and model artifact checked|
