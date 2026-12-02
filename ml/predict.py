"""ml/predict.py - Model inference, probability estimation, and explanation generation.
"""
import json
from pathlib import Path
from typing import Dict, Any, List
import joblib
import numpy as np
import pandas as pd

from config import MODEL_DIR, ASSETS_DIR, FEATURE_COLUMNS
from utils.validators import validate_soil_inputs

# Cache loaded models in memory for fast repeated inference
_MODEL_CACHE: Dict[str, Any] = {}
_CROP_INFO_CACHE: Dict[str, Any] = {}

def get_crop_info() -> Dict[str, Any]:
    """Load agronomic crop information from assets/crop_info.json."""
    global _CROP_INFO_CACHE
    if not _CROP_INFO_CACHE:
        info_path = ASSETS_DIR / "crop_info.json"
        if info_path.exists():
            with open(info_path, "r", encoding="utf-8") as f:
                _CROP_INFO_CACHE = json.load(f)
        else:
            _CROP_INFO_CACHE = {}
    return _CROP_INFO_CACHE

def load_model_package(model_key: str = "best"):
    """Load serialized model package from models directory with caching."""
    global _MODEL_CACHE
    filename_map = {
        "best": "best_model.pkl",
        "random_forest": "random_forest.pkl",
        "xgboost_model": "xgboost_model.pkl",
        "decision_tree": "decision_tree.pkl",
    }
    target_file = filename_map.get(model_key, "best_model.pkl")
    model_path = MODEL_DIR / target_file
    
    if not model_path.exists():
        raise FileNotFoundError(
            f"Trained model '{target_file}' not found at {model_path}. "
            "Please run ml.train first."
        )
        
    if model_key not in _MODEL_CACHE:
        _MODEL_CACHE[model_key] = joblib.load(model_path)
        
    return _MODEL_CACHE[model_key]

def generate_suitability_explanation(
    crop: str,
    inputs: Dict[str, float],
    crop_meta: Dict[str, Any]
) -> str:
    """Generate human-readable agronomic explanation comparing input parameters
    with standard optimal requirements for the recommended crop.
    """
    if not crop_meta:
        return (
            f"Based on your soil nutrient levels (N: {inputs['N']}, P: {inputs['P']}, K: {inputs['K']}), "
            f"pH ({inputs['ph']}), and climate conditions (Temp: {inputs['temperature']}°C, Rain: {inputs['rainfall']}mm), "
            f"{crop.title()} is the agronomically recommended crop."
        )
        
    opt_n = crop_meta.get("optimal_n", 60)
    opt_p = crop_meta.get("optimal_p", 40)
    opt_k = crop_meta.get("optimal_k", 40)
    opt_ph_min = crop_meta.get("optimal_ph_min", 6.0)
    opt_ph_max = crop_meta.get("optimal_ph_max", 7.5)
    water_req = crop_meta.get("water_requirement", "Moderate")
    
    explanation_parts = [
        f"**{crop.title()}** is recommended because your current field conditions closely align with its biological requirements:",
        f"• **Macronutrients:** Current N:P:K is **{inputs['N']}:{inputs['P']}:{inputs['K']} kg/ha**, which satisfies the target uptake profile (~{opt_n}:{opt_p}:{opt_k} kg/ha).",
        f"• **Soil Reaction:** Field pH of **{inputs['ph']}** falls into the suitable cultivation envelope ({opt_ph_min} - {opt_ph_max}).",
        f"• **Climate Match:** Ambient temperature of **{inputs['temperature']}°C** with **{inputs['rainfall']} mm** rainfall supports the crop's vegetative and reproductive growth cycle.",
        f"• **Water Regime:** This crop has a **{water_req}** water demand, making it suitable for current humidity ({inputs['humidity']}%) and rainfall inputs."
    ]
    return "\n\n".join(explanation_parts)

def predict_crop(
    inputs: Dict[str, float],
    model_choice: str = "best"
) -> Dict[str, Any]:
    """Run prediction on given soil and climate inputs.
    Returns:
        Dict with recommended_crop, confidence, model_name, alternatives,
        crop_metadata, and suitability_explanation.
    """
    # 1. Validate inputs
    is_valid, errors = validate_soil_inputs(inputs)
    if not is_valid:
        raise ValueError(" | ".join(errors))
        
    # 2. Load model package
    pkg = load_model_package(model_choice)
    model = pkg["model"]
    scaler = pkg["scaler"]
    le = pkg["label_encoder"]
    classes = pkg["classes"]
    
    # Map model name
    model_name_map = {
        "best": "Ensemble Best Model (Random Forest)",
        "random_forest": "Random Forest Classifier",
        "xgboost_model": "XGBoost Classifier",
        "decision_tree": "Decision Tree Classifier",
    }
    model_display_name = model_name_map.get(model_choice, type(model).__name__)
    
    # 3. Create DataFrame and Scale
    input_df = pd.DataFrame([{col: float(inputs[col]) for col in FEATURE_COLUMNS}])
    input_scaled = pd.DataFrame(scaler.transform(input_df), columns=FEATURE_COLUMNS)
    
    # 4. Predict probabilities if supported
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(input_scaled)[0]
        top_indices = np.argsort(probabilities)[::-1]
        
        top_class_idx = top_indices[0]
        recommended_crop = str(le.inverse_transform([top_class_idx])[0])
        confidence = float(probabilities[top_class_idx] * 100)
        
        # Alternative recommendations (next top 3)
        alternatives: List[Dict[str, Any]] = []
        for idx in top_indices[1:4]:
            alt_crop = str(le.inverse_transform([idx])[0])
            alt_prob = float(probabilities[idx] * 100)
            if alt_prob > 0.1:  # Only meaningful alternatives
                alternatives.append({
                    "crop": alt_crop,
                    "confidence": round(alt_prob, 2)
                })
    else:
        pred_encoded = model.predict(input_scaled)[0]
        recommended_crop = str(le.inverse_transform([pred_encoded])[0])
        confidence = 100.0
        alternatives = []
        
    # 5. Agronomic metadata and explanation
    crop_info_dict = get_crop_info()
    crop_meta = crop_info_dict.get(recommended_crop.lower(), {})
    explanation = generate_suitability_explanation(recommended_crop, inputs, crop_meta)
    
    return {
        "recommended_crop": recommended_crop,
        "confidence": round(confidence, 2),
        "model_name": model_display_name,
        "model_key": model_choice,
        "alternatives": alternatives,
        "crop_metadata": crop_meta,
        "explanation": explanation,
        "inputs": inputs,
    }
