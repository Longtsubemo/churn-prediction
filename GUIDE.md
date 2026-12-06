# Project 1 guide: customer churn, 3 weeks

You write the code; the skeleton files have TODOs in the order you meet them. About 15 hours a week. Commit to GitHub at the end of every session, even if it is messy.

## Day 1 setup (1 hour)
1. Copy this folder somewhere, `git init`, create a public GitHub repo called `churn-prediction`.
2. Create a virtual env and `pip install -r requirements.txt`.
3. `python src/download_data.py`, then `python src/baseline.py`. You should see:
   ```
   Always 'no churn'      ROC-AUC 0.500  PR-AUC 0.265  F1 0.000
   Logistic regression    ROC-AUC 0.842  PR-AUC 0.634  F1 0.604
   ```
   These are the numbers to beat. Read `baseline.py` line by line until you can explain every line.

## Week 1: understand the data
- Work through `notebooks/01_eda.ipynb`. Write a one-line takeaway under every plot.
- Learn alongside: scikit-learn's "Getting started" and "Common pitfalls" pages; StatQuest videos on logistic regression and ROC/AUC.
- **Checkpoint:** you can explain, without notes, why accuracy is misleading at 26.5% churn, and what ROC-AUC and PR-AUC measure.

## Week 2: model properly
- Fill in `src/train.py` TODOs 1 to 4: engineered features, 5-fold CV on 3 models, randomized search, one final test evaluation.
- Expect a surprise: default XGBoost scores about 0.81 here, *below* logistic regression. With tuning (shallow trees, low learning rate, ~300 trees) it reaches about 0.85. Understanding why is the lesson: small, mostly linear data favours simple models, and boosting needs tuning.
- Pick a decision threshold from a cost: e.g. a retention offer costs 500 INR and a lost customer costs 5,000 INR. Plot expected cost vs threshold and choose the minimum.
- Add a SHAP summary plot to `reports/`.
- Learn alongside: Hands-On Machine Learning (Géron), chapters 2 and 7; the XGBoost "Notes on parameter tuning" page.
- **Checkpoint:** a results table in the README with CV mean ± std for each model, and a written reason for your threshold.

## Week 3: ship it
- Save the model (TODO 5), then fill in `app/main.py`: load once, validated `Customer` input, `POST /predict`.
- Add the two tests in `tests/test_api.py` and run `pytest`.
- Build and run the Docker image.
- Finish the README: result in the first line, "What didn't work", run instructions that work on a clean clone.
- **Checkpoint (project done):** a stranger can clone the repo, follow the README, and get a prediction from the API in under 10 minutes.

## Resume bullet to aim for
"Built a churn prediction pipeline (scikit-learn, XGBoost) on 7K telecom customers; tuned gradient boosting to ROC-AUC 0.85 with 5-fold CV, chose a cost-based decision threshold, explained predictions with SHAP, and served the model via a tested FastAPI + Docker endpoint."

Only write the numbers you actually get.
