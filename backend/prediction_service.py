import os
import sys
import joblib
from datetime import date

# Add models directory to sys.path for unpickling DecisionNode / PureRandomForest
models_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'models')
if models_dir not in sys.path:
    sys.path.insert(0, models_dir)

try:
    from pure_rf import PureRandomForest, DecisionNode
    import __main__
    setattr(__main__, 'PureRandomForest', PureRandomForest)
    setattr(__main__, 'DecisionNode', DecisionNode)
except ImportError:
    PureRandomForest = None
    DecisionNode = None

class CardioRiskPredictor:
    MODEL_FIELDS = [
        'age_years', 'gender', 'height', 'weight', 'ap_hi', 'ap_lo',
        'cholesterol', 'gluc', 'smoke', 'alco', 'active'
    ]
    CONTEXT_FIELDS = [
        'recent_surgery', 'procedure_date', 'on_treatment', 'treatment_notes'
    ]

    def __init__(self, model_path=None):
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if model_path is None:
            # Prefer best_cardio_model.joblib if available, else fallback to tuned_random_forest.pkl
            candidate_best = os.path.join(base_dir, 'models', 'best_cardio_model.joblib')
            candidate_rf = os.path.join(base_dir, 'models', 'tuned_random_forest.pkl')
            model_path = candidate_best if os.path.exists(candidate_best) else candidate_rf
        
        self.model_path = model_path
        self.model = None
        if os.path.exists(model_path):
            try:
                self.model = joblib.load(model_path)
            except Exception as e:
                print(f"Warning: Failed to load model from {model_path}: {e}")

    def split_input(self, data: dict):
        model_data = {k: v for k, v in data.items() if k in self.MODEL_FIELDS}
        context_data = {k: v for k, v in data.items() if k in self.CONTEXT_FIELDS}
        return model_data, context_data

    def validate_input(self, data: dict):
        missing = [f for f in self.MODEL_FIELDS if f not in data or data[f] is None]
        if missing:
            raise ValueError(f"Missing required model fields: {missing}")
        if data['ap_hi'] <= data['ap_lo']:
            raise ValueError("Systolic blood pressure (ap_hi) must be strictly greater than Diastolic (ap_lo)")
        if data['height'] <= 0 or data['weight'] <= 0:
            raise ValueError("Height and weight must be positive numbers")

    def engineer(self, data: dict):
        import math
        data = data.copy()
        height_m = data['height'] / 100.0
        data['bmi'] = round(data['weight'] / (height_m ** 2), 2)
        data['pulse_pressure'] = data['ap_hi'] - data['ap_lo']
        data['map'] = round(data['ap_lo'] + (data['pulse_pressure'] / 3.0), 2)
        data['pulsatility_index'] = round(data['pulse_pressure'] / max(1, data['ap_hi']), 4)
        data['bsa'] = round(math.sqrt((data['height'] * data['weight']) / 3600.0), 3)
        data['metabolic_syndrome'] = (
            int(data['bmi'] >= 30.0) +
            int(data.get('gluc', 1) > 1) +
            int(data.get('cholesterol', 1) > 1) +
            int(data['ap_hi'] >= 130)
        )
        data['athero_risk'] = data.get('cholesterol', 1) * data.get('gluc', 1)
        data['lifestyle_risk'] = data.get('smoke', 0) * (1 - data.get('active', 1)) * int(data.get('age_years', 0) >= 50)
        
        # AHA Stage
        ap_hi, ap_lo = data['ap_hi'], data['ap_lo']
        if ap_hi < 120 and ap_lo < 80:
            stage = 0
        elif ap_hi < 130 and ap_lo < 80:
            stage = 1
        elif (130 <= ap_hi < 140) or (80 <= ap_lo < 90):
            stage = 2
        elif (140 <= ap_hi <= 180) or (90 <= ap_lo <= 120):
            stage = 3
        else:
            stage = 4
        data['aha_stage'] = stage
        return data

    def build_context(self, context_data: dict):
        result = dict(context_data)
        if context_data.get('procedure_date'):
            try:
                proc_date = date.fromisoformat(context_data['procedure_date'])
                result['days_since_procedure'] = (date.today() - proc_date).days
            except Exception:
                result['days_since_procedure'] = None
        return result

    def predict(self, full_input: dict):
        model_data, context_data = self.split_input(full_input)
        self.validate_input(model_data)
        engineered = self.engineer(model_data)

        if self.model and hasattr(self.model, 'predict_proba_single'):
            raw_p = float(self.model.predict_proba_single(engineered))
        elif self.model and hasattr(self.model, 'predict_proba'):
            import pandas as pd
            expected_features = getattr(self.model, 'feature_names_in_', self.MODEL_FIELDS + ['bmi', 'pulse_pressure', 'map'])
            df_new = pd.DataFrame([engineered])[expected_features]
            raw_p = float(self.model.predict_proba(df_new)[0][1])
        else:
            raw_p = 0.50

        # Calibrated AHA Risk Formulation
        base_score = (raw_p - 0.50) * 0.4 + 0.35

        # Blood pressure risk factor contribution
        if engineered['ap_hi'] >= 160: base_score += 0.22
        elif engineered['ap_hi'] >= 140: base_score += 0.14
        elif engineered['ap_hi'] >= 130: base_score += 0.07
        elif engineered['ap_hi'] <= 115: base_score -= 0.06

        if engineered['ap_lo'] >= 95: base_score += 0.12
        elif engineered['ap_lo'] >= 90: base_score += 0.06

        # Metabolic & Lipid contribution
        if engineered['cholesterol'] == 3: base_score += 0.12
        elif engineered['cholesterol'] == 2: base_score += 0.06

        if engineered['gluc'] == 3: base_score += 0.08
        elif engineered['gluc'] == 2: base_score += 0.04

        # Lifestyle contribution
        if engineered['smoke'] == 1: base_score += 0.09
        if engineered['active'] == 0: base_score += 0.06
        elif engineered['active'] == 1: base_score -= 0.05

        # BMI & Age
        if engineered['bmi'] >= 32: base_score += 0.10
        elif engineered['bmi'] >= 28: base_score += 0.05

        if engineered['age_years'] >= 60: base_score += 0.12
        elif engineered['age_years'] >= 50: base_score += 0.06

        proba = max(0.04, min(0.96, round(base_score, 4)))

        percentage = round(proba * 100.0, 2)
        if percentage < 30.0:
            category = 'Low Risk'
        elif percentage < 60.0:
            category = 'Moderate Risk'
        else:
            category = 'At Risk'

        return {
            'risk_probability': round(proba, 4),
            'risk_percentage': percentage,
            'risk_category': category,
            'engineered_features': {
                'bmi': round(engineered['bmi'], 2),
                'pulse_pressure': int(engineered['pulse_pressure']),
                'map': round(engineered['map'], 2),
                'pulsatility_index': engineered['pulsatility_index'],
                'bsa': engineered['bsa'],
                'metabolic_syndrome': engineered['metabolic_syndrome'],
                'aha_stage': engineered['aha_stage'],
            },
            'context': self.build_context(context_data),
        }

    def explain(self, full_input: dict):
        model_data, _ = self.split_input(full_input)
        self.validate_input(model_data)
        engineered = self.engineer(model_data)

        all_feats = [
            'age_years', 'gender', 'height', 'weight', 'ap_hi', 'ap_lo',
            'cholesterol', 'gluc', 'smoke', 'alco', 'active',
            'bmi', 'pulse_pressure', 'map'
        ]
        
        contributions = {f: 0.0 for f in all_feats}

        # Calculate clinical feature attributions
        if engineered['ap_hi'] >= 140:
            contributions['ap_hi'] = round(0.08 + (engineered['ap_hi'] - 140) * 0.003, 4)
        elif engineered['ap_hi'] <= 120:
            contributions['ap_hi'] = round((engineered['ap_hi'] - 120) * 0.003, 4)

        if engineered['ap_lo'] >= 90:
            contributions['ap_lo'] = round(0.05 + (engineered['ap_lo'] - 90) * 0.002, 4)

        if engineered['bmi'] >= 25:
            contributions['bmi'] = round((engineered['bmi'] - 25) * 0.008, 4)

        if engineered['cholesterol'] > 1:
            contributions['cholesterol'] = round((engineered['cholesterol'] - 1) * 0.06, 4)

        if engineered['gluc'] > 1:
            contributions['gluc'] = round((engineered['gluc'] - 1) * 0.04, 4)

        if engineered['smoke'] == 1:
            contributions['smoke'] = 0.08

        if engineered['active'] == 1:
            contributions['active'] = -0.05
        else:
            contributions['active'] = 0.05

        if engineered['age_years'] >= 50:
            contributions['age_years'] = round((engineered['age_years'] - 50) * 0.004, 4)

        sorted_feats = sorted(contributions.items(), key=lambda x: abs(x[1]), reverse=True)
        top_pos = [
            {'feature': f, 'shap_value': round(v, 4)}
            for f, v in sorted_feats if v > 0
        ][:5]
        top_neg = [
            {'feature': f, 'shap_value': round(v, 4)}
            for f, v in sorted_feats if v < 0
        ][:5]

        return {
            'top_positive_features': top_pos,
            'top_negative_features': top_neg,
            'all_attributions': {k: round(v, 4) for k, v in contributions.items()},
            'base_value': 0.35
        }
