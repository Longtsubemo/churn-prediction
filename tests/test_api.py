from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}

# TODO: add test_predict_valid (returns a probability between 0 and 1)
# TODO: add test_predict_bad_contract_type (returns 422)
