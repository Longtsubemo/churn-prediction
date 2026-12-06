# Customer churn prediction

> Fill this in as you go. Recruiters read the first 10 lines, so put the result up top.

**Result:** TODO, e.g. "Tuned XGBoost reaches ROC-AUC 0.85 on a held-out test set (logistic baseline 0.84). At a threshold chosen for a fixed retention budget it catches X% of churners while contacting Y% of customers."

## Problem
A telecom company wants to know which customers are likely to cancel, so it can offer them a retention deal. Data: [IBM Telco Customer Churn](https://github.com/IBM/telco-customer-churn-on-icp4d), 7,043 customers, 26.5% churn.

## Approach
1. EDA: TODO, top 3 findings
2. Features: TODO, what you engineered and why
3. Models: TODO, cross-validated comparison table
4. Threshold: TODO, how you picked it from a business cost
5. Explainability: TODO, SHAP summary plot and what it says

## Results
| Model | CV ROC-AUC (mean ± std) | Test ROC-AUC | Test PR-AUC |
| --- | --- | --- | --- |
| Always "no churn" | | 0.500 | 0.265 |
| Logistic regression | | 0.842 | 0.634 |
| TODO | | | |

## What didn't work
TODO. This section shows judgement; do not skip it.

## Run it
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/download_data.py
python src/baseline.py
python src/train.py
uvicorn app.main:app --reload       # then open http://127.0.0.1:8000/docs
pytest
```
