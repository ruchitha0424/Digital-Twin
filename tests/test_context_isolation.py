import os
import sys
import pytest

backend_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'backend')
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from prediction_service import CardioRiskPredictor

def test_context_isolation_strict_split():
    predictor = CardioRiskPredictor()
    
    full_input = {
        'age_years': 58.0,
        'gender': 2,
        'height': 175.0,
        'weight': 82.0,
        'ap_hi': 140,
        'ap_lo': 90,
        'cholesterol': 2,
        'gluc': 1,
        'smoke': 0,
        'alco': 0,
        'active': 1,
        
        # Context parameters
        'recent_surgery': True,
        'procedure_date': '2026-08-01',
        'on_treatment': True,
        'treatment_notes': 'Post-CABG surgery follow-up'
    }
    
    model_data, context_data = predictor.split_input(full_input)
    
    # Assert model_data contains EXACTLY the 11 trained features and NO context fields
    for field in ['recent_surgery', 'procedure_date', 'on_treatment', 'treatment_notes']:
        assert field not in model_data, f"CRITICAL SECURITY/SCIENCE VIOLATION: Context field '{field}' leaked into model input vector!"
        
    for field in predictor.MODEL_FIELDS:
        assert field in model_data, f"Missing required model feature: '{field}'"
        
    # Assert context_data contains the context fields
    assert context_data.get('recent_surgery') is True
    assert context_data.get('on_treatment') is True
    assert context_data.get('procedure_date') == '2026-08-01'

def test_prediction_output_context_separation():
    predictor = CardioRiskPredictor()
    
    full_input = {
        'age_years': 50.0,
        'gender': 1,
        'height': 165.0,
        'weight': 68.0,
        'ap_hi': 120,
        'ap_lo': 80,
        'cholesterol': 1,
        'gluc': 1,
        'smoke': 0,
        'alco': 0,
        'active': 1,
        'recent_surgery': True,
        'procedure_date': '2026-09-01',
        'on_treatment': True
    }
    
    res = predictor.predict(full_input)
    
    # Check that context is reported separately in prediction output dictionary
    assert 'context' in res
    assert res['context'].get('recent_surgery') is True
    assert 'days_since_procedure' in res['context']
    
    # Check that context features are not in engineered_features
    eng = res['engineered_features']
    assert {'bmi', 'pulse_pressure', 'map'}.issubset(set(eng.keys()))
    for ctx_key in ['recent_surgery', 'procedure_date', 'on_treatment', 'treatment_notes', 'days_since_procedure']:
        assert ctx_key not in eng, f"Context key {ctx_key} leaked into engineered features!"
