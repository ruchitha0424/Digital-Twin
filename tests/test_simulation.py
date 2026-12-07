import os
import sys
import pytest

backend_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'backend')
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from prediction_service import CardioRiskPredictor
from simulation import run_simulation

def test_whatif_simulation_risk_delta():
    predictor = CardioRiskPredictor()
    
    baseline_input = {
        'age_years': 55.0,
        'gender': 2,
        'height': 170.0,
        'weight': 90.0,
        'ap_hi': 150,
        'ap_lo': 95,
        'cholesterol': 2,
        'gluc': 1,
        'smoke': 1,
        'alco': 0,
        'active': 0
    }
    
    # Simulate lifestyle improvement: Lower BP, quit smoking, active
    changes = {
        'ap_hi': 120,
        'ap_lo': 80,
        'smoke': 0,
        'active': 1
    }
    
    result = run_simulation(predictor, baseline_input, changes)
    
    assert 'baseline' in result
    assert 'simulated' in result
    assert 'risk_delta_percentage' in result
    assert 'changed_fields' in result
    
    assert set(result['changed_fields']) == {'ap_hi', 'ap_lo', 'smoke', 'active'}
    assert result['simulated']['risk_percentage'] <= result['baseline']['risk_percentage']
    assert result['risk_delta_percentage'] <= 0
