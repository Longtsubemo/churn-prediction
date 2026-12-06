"""Download the IBM Telco Customer Churn dataset into data/telco_churn.csv."""
from pathlib import Path
import urllib.request

URL = (
    "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/"
    "master/data/Telco-Customer-Churn.csv"
)
OUT = Path(__file__).resolve().parents[1] / "data" / "telco_churn.csv"


def main() -> None:
    OUT.parent.mkdir(exist_ok=True)
    urllib.request.urlretrieve(URL, OUT)
    print(f"Saved {OUT} ({OUT.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
