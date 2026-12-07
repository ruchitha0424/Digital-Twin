import os
import sys
import pytest

backend_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'backend')
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from prediction_service import CardioRiskPredictor

def test_prediction_output_structure():
    predictor = CardioRiskPredictor()
    sample_input = {
        'age_years': 55.0,
        'gender': 2,
        'height': 170.0,
        'weight': 80.0,
        'ap_hi': 140,
        'ap_lo': 90,
        'cholesterol': 2,
        'gluc': 1,
        'smoke': 0,
        'alco': 0,
        'active': 1
    }
    
    result = predictor.predict(sample_input)
    assert 'risk_probability' in result
    assert 'risk_percentage' in result
    assert 'risk_category' in result
    assert result['risk_category'] in ['Low Risk', 'Moderate Risk', 'At Risk']
    assert 0.0 <= result['risk_probability'] <= 1.0
    assert result['risk_percentage'] == round(result['risk_probability'] * 100, 2)
    
    eng = result['engineered_features']
    assert eng['bmi'] == round(80.0 / ((170.0/100)**2), 2)
    assert eng['pulse_pressure'] == 50
    assert eng['map'] == round(90 + 50/3.0, 2)

def test_invalid_input_validation():
    predictor = CardioRiskPredictor()
    
    # Test systolic <= diastolic
    invalid_bp = {
        'age_years': 50, 'gender': 1, 'height': 160, 'weight': 60,
        'ap_hi': 80, 'ap_lo': 120, 'cholesterol': 1, 'gluc': 1,
        'smoke': 0, 'alco': 0, 'active': 1
    }
    with pytest.raises(ValueError, match="Systolic blood pressure"):
        predictor.predict(invalid_bp)

    # Test missing field
    missing_field = {
        'age_years': 50, 'gender': 1, 'height': 160,
        'ap_hi': 120, 'ap_lo': 80
    }
    with pytest.raises(ValueError, match="Missing required model fields"):
        predictor.predict(missing_field)
