"""Week 1 baselines: the numbers every later model has to beat.

Run:  python src/baseline.py
"""
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, f1_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from data import load

SEED = 42


def evaluate(name, model, X_test, y_test):
    proba = model.predict_proba(X_test)[:, 1]
    pred = (proba >= 0.5).astype(int)
    print(
        f"{name:<22} ROC-AUC {roc_auc_score(y_test, proba):.3f}  "
        f"PR-AUC {average_precision_score(y_test, proba):.3f}  "
        f"F1 {f1_score(y_test, pred):.3f}"
    )


def main():
    X, y = load()
    # Hold out 20% as a test set you look at ONCE, at the very end of the project.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=SEED
    )
    print(f"Train {len(X_train)} rows, test {len(X_test)} rows, churn rate {y.mean():.1%}\n")

    numeric = ["tenure", "MonthlyCharges", "TotalCharges", "SeniorCitizen"]
    categorical = [c for c in X.columns if c not in numeric]
    prep = ColumnTransformer([
        ("num", StandardScaler(), numeric),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
    ])

    dummy = DummyClassifier(strategy="prior").fit(X_train, y_train)
    logreg = Pipeline([
        ("prep", prep),
        ("clf", LogisticRegression(max_iter=1000)),
    ]).fit(X_train, y_train)

    evaluate("Always 'no churn'", dummy, X_test, y_test)
    evaluate("Logistic regression", logreg, X_test, y_test)


if __name__ == "__main__":
    main()
