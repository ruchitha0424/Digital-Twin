import os
from typing import Optional, Dict, Any
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from prediction_service import CardioRiskPredictor
from digital_twin import build_digital_twin_state
from simulation import run_simulation
from blender_service import update_blender_twin

app = FastAPI(
    title="Cardiovascular Digital Twin API",
    description="AI-Powered Healthcare Digital Twin for Cardiovascular Risk Monitoring Using Explainable AI",
    version="2.0.0"
)

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static folder for GLB 3D files
static_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'static')
os.makedirs(static_dir, exist_ok=True)
app.mount("/static", StaticFiles(directory=static_dir), name="static")

predictor = CardioRiskPredictor()

def to_dict(model_obj):
    return model_obj.model_dump() if hasattr(model_obj, "model_dump") else model_obj.dict()

class PatientInput(BaseModel):
    age_years: float = Field(..., json_schema_extra={"example": 55.0}, description="Age in years")
    gender: int = Field(..., json_schema_extra={"example": 2}, description="1=Female, 2=Male")
    height: float = Field(..., json_schema_extra={"example": 170.0}, description="Height in cm")
    weight: float = Field(..., json_schema_extra={"example": 80.0}, description="Weight in kg")
    ap_hi: int = Field(..., json_schema_extra={"example": 140}, description="Systolic Blood Pressure (mmHg)")
    ap_lo: int = Field(..., json_schema_extra={"example": 90}, description="Diastolic Blood Pressure (mmHg)")
    cholesterol: int = Field(..., json_schema_extra={"example": 2}, description="1=Normal, 2=Above Normal, 3=Well Above Normal")
    gluc: int = Field(..., json_schema_extra={"example": 1}, description="1=Normal, 2=Above Normal, 3=Well Above Normal")
    smoke: int = Field(..., json_schema_extra={"example": 0}, description="0=Non-smoker, 1=Smoker")
    alco: int = Field(..., json_schema_extra={"example": 0}, description="0=No alcohol, 1=Alcohol consumer")
    active: int = Field(..., json_schema_extra={"example": 1}, description="0=Inactive, 1=Active")
    
    # Context fields (Informational only — strictly excluded from model input)
    recent_surgery: Optional[bool] = Field(False, description="Informational context: recent cardiac procedure")
    procedure_date: Optional[str] = Field(None, description="Informational procedure date (YYYY-MM-DD)")
    on_treatment: Optional[bool] = Field(False, description="Informational context: ongoing heart treatment")
    treatment_notes: Optional[str] = Field(None, description="Informational treatment notes")

class SimulationInput(BaseModel):

    
    baseline: PatientInput
    changes: Dict[str, Any]

@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "model_loaded": predictor.model is not None,
        "primary_model": "Tuned Random Forest",
        "disclaimer_active": True
    }

@app.post("/api/predict")
def predict(patient: PatientInput):
    try:
        raw_dict = to_dict(patient)
        prediction = predictor.predict(raw_dict)
        explanation = predictor.explain(raw_dict)
        twin_state = build_digital_twin_state(prediction, explanation)
        
        # Trigger background 3D GLB export update
        update_blender_twin(twin_state)
        
        return {
            "prediction": prediction,
            "explanation": explanation,
            "digital_twin_state": twin_state
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")

@app.post("/api/explanation")
def explain(patient: PatientInput):
    try:
        return predictor.explain(to_dict(patient))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/api/simulate")
def simulate(sim: SimulationInput):
    try:
        baseline_dict = to_dict(sim.baseline)
        simulation_result = run_simulation(predictor, baseline_dict, sim.changes)
        
        # Also compute SHAP for simulated input
        simulated_input = {**baseline_dict, **sim.changes}
        sim_explanation = predictor.explain(simulated_input)
        
        return {
            "simulation": simulation_result,
            "simulated_explanation": sim_explanation
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
