"""Weeks 2: train, tune and compare models with cross-validation.

Run:  python src/train.py
Fill in the TODOs yourself. That is the point of the project.
"""
import joblib
from sklearn.model_selection import StratifiedKFold, train_test_split

from data import load

SEED = 42


def main():
    X, y = load()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=SEED
    )
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)

    # TODO 1: Build your feature pipeline (reuse the ColumnTransformer idea from baseline.py).
    #         Add at least 2 engineered features from your EDA, e.g. a tenure bucket,
    #         number of add-on services, or charges per month of tenure.

    # TODO 2: Score 3 models with cross_val_score(..., cv=cv, scoring="roc_auc") on X_train only:
    #         logistic regression, random forest, XGBoost (or LightGBM).
    #         Print mean and std for each.

    # TODO 3: Tune the best one with RandomizedSearchCV (n_iter ~30, same cv).

    # TODO 4: Only now, evaluate the tuned model ONCE on X_test, y_test.
    #         Report ROC-AUC, PR-AUC, and precision/recall at your chosen threshold.

    # TODO 5: Save the fitted pipeline so the API can load it:
    # joblib.dump(best_model, "models/churn_model.joblib")


if __name__ == "__main__":
    main()
