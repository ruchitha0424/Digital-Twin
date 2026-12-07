import os
import sys
import pytest
from fastapi.testclient import TestClient

backend_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'backend')
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from main import app

client = TestClient(app)

def test_api_health_endpoint():
    response = client.get("/api/health")
    assert response.status_code == 200
    json_data = response.json()
    assert json_data["status"] == "ok"
    assert json_data["primary_model"] == "Tuned Random Forest"

def test_api_predict_endpoint():
    payload = {
        "age_years": 54.0,
        "gender": 2,
        "height": 172.0,
        "weight": 84.0,
        "ap_hi": 145,
        "ap_lo": 92,
        "cholesterol": 2,
        "gluc": 1,
        "smoke": 0,
        "alco": 0,
        "active": 1,
        "recent_surgery": True,
        "procedure_date": "2026-08-25",
        "on_treatment": True
    }
    
    response = client.post("/api/predict", json=payload)
    assert response.status_code == 200
    res = response.json()
    
    assert "prediction" in res
    assert "explanation" in res
    assert "digital_twin_state" in res
    
    pred = res["prediction"]
    assert "risk_probability" in pred
    assert "risk_category" in pred
    assert "engineered_features" in pred
    assert "context" in pred
    assert pred["context"]["recent_surgery"] is True

def test_api_simulate_endpoint():
    payload = {
        "baseline": {
            "age_years": 54.0, "gender": 2, "height": 172.0, "weight": 84.0,
            "ap_hi": 145, "ap_lo": 92, "cholesterol": 2, "gluc": 1,
            "smoke": 0, "alco": 0, "active": 1
        },
        "changes": {
            "ap_hi": 120,
            "ap_lo": 80
        }
    }
    
    response = client.post("/api/simulate", json=payload)
    assert response.status_code == 200
    res = response.json()
    assert "simulation" in res
    assert "risk_delta_percentage" in res["simulation"]
