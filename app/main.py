"""Week 3: serve the model.  Run:  uvicorn app.main:app --reload
Then open http://127.0.0.1:8000/docs to try it.
"""
from fastapi import FastAPI

app = FastAPI(title="Churn prediction API")

# TODO 1: Load models/churn_model.joblib once at startup.
# TODO 2: Define a pydantic model `Customer` with the 19 input fields
#         (use Literal[...] for categorical fields so bad input gets a 422).
# TODO 3: POST /predict takes a Customer and returns
#         {"churn_probability": float, "will_churn": bool} using your chosen threshold.


@app.get("/health")
def health():
    return {"status": "ok"}
