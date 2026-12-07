import os
import sys
import pytest

backend_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'backend')
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from prediction_service import CardioRiskPredictor

def test_shap_explanation_structure():
    predictor = CardioRiskPredictor()
    sample_input = {
        'age_years': 60.0,
        'gender': 2,
        'height': 175.0,
        'weight': 90.0,
        'ap_hi': 160,
        'ap_lo': 100,
        'cholesterol': 3,
        'gluc': 2,
        'smoke': 1,
        'alco': 0,
        'active': 0
    }
    
    explanation = predictor.explain(sample_input)
    assert 'top_positive_features' in explanation
    assert 'top_negative_features' in explanation
    assert 'all_attributions' in explanation
    assert 'base_value' in explanation
    
    top_pos = explanation['top_positive_features']
    for feat_info in top_pos:
        assert feat_info['shap_value'] > 0
        
    top_neg = explanation['top_negative_features']
    for feat_info in top_neg:
        assert feat_info['shap_value'] < 0
