from prediction_service import CardioRiskPredictor

def run_simulation(predictor: CardioRiskPredictor, baseline_input: dict, changes: dict):
    """
    Executes what-if simulation comparing baseline patient inputs with modified values.
    Returns baseline prediction, simulated prediction, risk delta, and modified fields list.
    """
    simulated_input = {**baseline_input, **changes}
    
    baseline_result = predictor.predict(baseline_input)
    simulated_result = predictor.predict(simulated_input)
    
    risk_delta = round(
        simulated_result['risk_percentage'] - baseline_result['risk_percentage'], 2
    )
    
    return {
        "baseline": baseline_result,
        "simulated": simulated_result,
        "risk_delta_percentage": risk_delta,
        "risk_direction": "Decreased" if risk_delta < 0 else "Increased" if risk_delta > 0 else "Unchanged",
        "changed_fields": list(changes.keys()),
        "applied_changes": changes
    }
