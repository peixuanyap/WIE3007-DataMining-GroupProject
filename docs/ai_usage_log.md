# AI Usage Log

Required for the report's **AI Usage Disclosure**. Add a row every time
GenAI / an LLM / an SLM is used, both inside the pipeline and as a helper
(code, writing, debugging).

| Date | Member | Tool / model | Used for | Where (file / section) | Prompt summary or link | Human check done |
|---|---|---|---|---|---|---|
| | Yap Pei Xuan | Gemini (API) | Generate `loan_purpose_text` and `officer_notes` for 1,200 records | `notebooks/01_data_simulation.ipynb` | Full prompt in notebook, cell "GenAI prompt" | Spot-checked 30 rows for realism and consistency with profile |
| | Yap Pei Xuan | Claude | Project structure, shared `utils.py`, data simulation code | `src/utils.py`, notebooks 01, 05 | Repo setup and simulation design | Code reviewed and tested |
| | Yap Rou Yi | ChatGPT | EDA explanations and interpretation | `notebooks/04_eda_preprocessing.ipynb` | EDA findings and outlier analysis | Reviewed findings and checked outputs |
| | Yap Rou Yi | ChatGPT | Logistic Regression guidance and result interpretation | `notebooks/08_model_logistic_regression.ipynb` | Model evaluation and coefficient interpretation | Ran code and checked model results |
| | | | | | | |
