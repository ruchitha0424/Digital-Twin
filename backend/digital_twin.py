from datetime import datetime, timezone

def build_digital_twin_state(prediction_result: dict, shap_explanation: dict = None, simulation_state: str = "baseline"):
    """
    Builds the standardized Digital Twin State Object.
    """
    top_pos = shap_explanation.get('top_positive_features', []) if shap_explanation else []
    top_neg = shap_explanation.get('top_negative_features', []) if shap_explanation else []

    return {
        "risk_probability": prediction_result["risk_probability"],
        "risk_percentage": prediction_result["risk_percentage"],
        "risk_category": prediction_result["risk_category"],
        "engineered_features": prediction_result["engineered_features"],
        "context": prediction_result.get("context", {}),
        "top_positive_features": top_pos,
        "top_negative_features": top_neg,
        "model_used": "Tuned Random Forest",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "simulation_state": simulation_state,
        "disclaimer": (
            "This tool provides a general, lifestyle-factor-based cardiovascular risk estimate. "
            "It is not validated for postoperative monitoring, complication detection, or assessment of "
            "recovery following cardiac surgery or treatment, and does not replace clinical follow-up. "
            "Any information about recent surgery or treatment entered by the user is shown for personal "
            "context only and is not used by the underlying prediction model."
        )
    }
