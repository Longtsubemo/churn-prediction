"""Load and lightly clean the Telco churn data. Shared by every script."""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data" / "telco_churn.csv"
TARGET = "Churn"


def load() -> tuple[pd.DataFrame, pd.Series]:
    df = pd.read_csv(DATA)
    # TotalCharges is text with blanks for brand-new customers (tenure 0).
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0.0)
    y = (df[TARGET] == "Yes").astype(int)
    X = df.drop(columns=[TARGET, "customerID"])
    return X, y
