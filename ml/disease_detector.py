"""ml/disease_detector.py - AI Plant Disease Detection pipeline.
Combines:
  1. Computer vision leaf-validation heuristic (detects whether image is actual foliage).
  2. Genuine MobileNetV2 Deep Learning CNN trained on 38 PlantVillage classes.
  3. Multi-modal AI Vision integration (Google Gemini Vision API) when configured.
  4. Agronomic diagnostic knowledge base (symptoms, causes, treatments, prevention, expert rules).
"""
import io
import json
import base64
from pathlib import Path
from typing import Dict, Any, Tuple, Optional
import cv2
import numpy as np
from PIL import Image

from config import PLANT_DISEASE_MODEL_PATH, PLANT_DISEASE_CONFIG_PATH, ASSETS_DIR

# Global caches for model and metadata
_DISEASE_NET = None
_ID2LABEL = None
_DISEASE_INFO = None

def get_disease_knowledge_base() -> Dict[str, Any]:
    """Load detailed agronomic disease information."""
    global _DISEASE_INFO
    if _DISEASE_INFO is None:
        info_path = ASSETS_DIR / "disease_info.json"
        if info_path.exists():
            with open(info_path, "r", encoding="utf-8") as f:
                _DISEASE_INFO = json.load(f)
        else:
            _DISEASE_INFO = {}
    return _DISEASE_INFO

def load_local_disease_model():
    """Load the MobileNetV2 ONNX model and label mapping with caching."""
    global _DISEASE_NET, _ID2LABEL
    if _DISEASE_NET is None:
        if not PLANT_DISEASE_MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Plant disease model not found at {PLANT_DISEASE_MODEL_PATH}."
            )
        _DISEASE_NET = cv2.dnn.readNetFromONNX(str(PLANT_DISEASE_MODEL_PATH))
        
        # Load ID to Label configuration
        if PLANT_DISEASE_CONFIG_PATH.exists():
            with open(PLANT_DISEASE_CONFIG_PATH, "r", encoding="utf-8") as f:
                cfg = json.load(f)
                _ID2LABEL = cfg.get("id2label", {})
        else:
            _ID2LABEL = {}
            
    return _DISEASE_NET, _ID2LABEL

def validate_leaf_image(pil_image: Image.Image) -> Tuple[bool, str]:
    """Validate whether the uploaded image is a recognizable plant leaf / vegetation photo.
    Checks:
      - Dimensions & aspect ratio
      - Foliage color distribution (green, yellow, chlorotic, or necrotic plant hues)
    Returns:
      (is_valid: bool, advisory_message: str)
    """
    width, height = pil_image.size
    if width < 80 or height < 80:
        return False, "Image resolution is too low (< 80x80 px). Please upload a clear, focused photograph."
        
    # Convert to RGB numpy array
    rgb = np.array(pil_image.convert("RGB"))
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    
    # Range for plant foliage hues:
    # Yellow-Green to Dark Forest Green (H: 22 to 95)
    # Plus necrotic dry-leaf brownish tones (H: 10 to 22, S: 40-255, V: 30-220)
    lower_green = np.array([22, 25, 25])
    upper_green = np.array([95, 255, 255])
    mask_green = cv2.inRange(hsv, lower_green, upper_green)
    
    lower_brown = np.array([8, 30, 30])
    upper_brown = np.array([22, 255, 200])
    mask_brown = cv2.inRange(hsv, lower_brown, upper_brown)
    
    plant_mask = cv2.bitwise_or(mask_green, mask_brown)
    plant_pixel_ratio = np.count_nonzero(plant_mask) / float(width * height)
    
    # If less than 12% of the pixels resemble leaf/plant pigments, flag an alert
    if plant_pixel_ratio < 0.12:
        return False, (
            "The uploaded photograph does not appear to contain a recognizable plant leaf or crop foliage. "
            "Please ensure the photo is well-lit and focused directly on the plant leaf."
        )
        
    return True, "Valid leaf image."

def predict_disease_local(pil_image: Image.Image) -> Dict[str, Any]:
    """Perform local deep learning CNN inference using MobileNetV2 ONNX model."""
    net, id2label = load_local_disease_model()
    
    # Convert to RGB numpy array
    rgb = np.array(pil_image.convert("RGB"))
    
    # ImageNet preprocessing: scale 1/255, subtract mean, divide std
    img_resized = cv2.resize(rgb, (224, 224))
    blob = cv2.dnn.blobFromImage(
        img_resized,
        scalefactor=1.0 / 255.0,
        size=(224, 224),
        mean=(0.485 * 255, 0.456 * 255, 0.406 * 255),
        swapRB=False,
        crop=False
    )
    std = np.array([0.229, 0.224, 0.225]).reshape(1, 3, 1, 1)
    blob = blob / std
    
    # Forward pass
    net.setInput(blob.astype(np.float32))
    logits = net.forward()
    
    # Softmax probabilities
    exp_logits = np.exp(logits - np.max(logits))
    probs = exp_logits / np.sum(exp_logits)
    probs_flat = probs.flatten()
    
    # Top indices
    top_indices = np.argsort(probs_flat)[::-1]
    top_idx = int(top_indices[0])
    top_conf = float(probs_flat[top_idx]) * 100
    
    raw_class_name = id2label.get(str(top_idx), f"Class_{top_idx}")
    
    # Extract second and third candidates
    top_alternatives = []
    for idx in top_indices[1:4]:
        alt_class = id2label.get(str(idx), f"Class_{idx}")
        alt_prob = float(probs_flat[idx]) * 100
        if alt_prob > 1.0:
            top_alternatives.append({
                "class_name": alt_class,
                "confidence": round(alt_prob, 2)
            })
            
    # Lookup detailed agronomic information
    knowledge_base = get_disease_knowledge_base()
    disease_meta = knowledge_base.get(raw_class_name, {})
    
    # Parse crop and disease names
    if not disease_meta:
        if "___" in raw_class_name:
            crop_part, disease_part = raw_class_name.split("___", 1)
            crop_name = crop_part.replace("_", " ").title()
            disease_name = disease_part.replace("_", " ").title()
        else:
            crop_name = "Crop"
            disease_name = raw_class_name.replace("_", " ").title()
            
        is_healthy = "healthy" in raw_class_name.lower()
        symptoms = "Visual leaf discoloration or fungal lesions detected."
        causes = "Likely foliar pathogen or environmental stress."
        treatment = "Consult local agricultural extension officer for specific treatment."
        prevention = "Maintain field sanitation and balanced fertilization."
        consult_expert = "Consult if symptoms spread across multiple plants."
    else:
        crop_name = disease_meta.get("crop", "Identified Crop")
        disease_name = disease_meta.get("disease", raw_class_name)
        is_healthy = disease_meta.get("is_healthy", False)
        symptoms = disease_meta.get("symptoms", "")
        causes = disease_meta.get("causes", "")
        treatment = disease_meta.get("treatment", "")
        prevention = disease_meta.get("prevention", "")
        consult_expert = disease_meta.get("consult_expert", "")

    # Uncertainty / Low Confidence check (below 45%)
    is_uncertain = top_conf < 45.0

    return {
        "engine": "MobileNetV2 CNN (PlantVillage 38-Class Dataset)",
        "raw_class": raw_class_name,
        "crop": crop_name,
        "disease": disease_name,
        "is_healthy": is_healthy,
        "confidence": round(top_conf, 2),
        "is_uncertain": is_uncertain,
        "alternatives": top_alternatives,
        "symptoms": symptoms,
        "causes": causes,
        "treatment": treatment,
        "prevention": prevention,
        "consult_expert": consult_expert,
    }

def predict_disease_gemini_vision(pil_image: Image.Image, api_key: str) -> Optional[Dict[str, Any]]:
    """Query Google Gemini Multi-Modal Vision API for advanced plant pathology analysis."""
    import requests
    
    # Convert image to base64
    buffered = io.BytesIO()
    pil_image.save(buffered, format="JPEG", quality=90)
    img_b64 = base64.b64encode(buffered.getvalue()).decode("utf-8")
    
    prompt = """
You are a Senior Plant Pathologist and Agricultural Scientist.
Analyze this crop leaf photograph and provide a diagnosis in structured JSON format with these exact keys:
{
  "is_plant": true or false,
  "crop": "Name of crop (e.g. Wheat, Rice, Cotton, Tomato, Potato, Maize)",
  "disease": "Specific Disease Name or 'Healthy Plant Tissue'",
  "is_healthy": true or false,
  "confidence": percentage number between 0 and 100,
  "symptoms": "Detailed visual symptoms observed",
  "causes": "Causal organism (fungus/bacteria/virus/pest) and contributing weather conditions",
  "treatment": "Recommended cultural and standard agricultural chemical/organic treatment guidelines according to ICAR/PAU (do not invent dosages)",
  "prevention": "Preventative farming practices",
  "consult_expert": "Specific criteria when the farmer must contact an agricultural expert"
}
Only output the valid JSON object without markdown code fences.
"""
    
    payload = {
        "contents": [{
            "parts": [
                {"text": prompt},
                {
                    "inline_data": {
                        "mime_type": "image/jpeg",
                        "data": img_b64
                    }
                }
            ]
        }],
        "generationConfig": {
            "temperature": 0.2,
            "maxOutputTokens": 1000
        }
    }
    
    candidate_models = ["gemini-2.5-flash", "gemini-flash-latest", "gemini-2.0-flash", "gemini-1.5-flash"]
    for model_name in candidate_models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
        try:
            resp = requests.post(url, json=payload, timeout=18)
            if resp.status_code == 200:
                data = resp.json()
                text_resp = data["candidates"][0]["content"]["parts"][0]["text"].strip()
                # Clean markdown code blocks if present
                if text_resp.startswith("```json"):
                    text_resp = text_resp[7:]
                if text_resp.startswith("```"):
                    text_resp = text_resp[3:]
                if text_resp.endswith("```"):
                    text_resp = text_resp[:-3]
                res_dict = json.loads(text_resp.strip())
                res_dict["engine"] = f"Google Gemini ({model_name}) Vision AI"
                res_dict["alternatives"] = []
                res_dict["is_uncertain"] = float(res_dict.get("confidence", 80)) < 50.0
                return res_dict
        except Exception:
            continue
    return None

def analyze_plant_disease(
    pil_image: Image.Image,
    use_cloud_vision: bool = False,
    api_key: str = ""
) -> Tuple[bool, Dict[str, Any]]:
    """Top-level function: validates leaf photo and returns diagnostic assessment.
    Returns:
      (success: bool, result_or_error: Dict[str, Any])
    """
    # 1. Leaf image validation
    is_valid, validation_msg = validate_leaf_image(pil_image)
    if not is_valid:
        return False, {"error": validation_msg}
        
    # 2. Vision API or Local CNN
    if use_cloud_vision and api_key:
        api_res = predict_disease_gemini_vision(pil_image, api_key)
        if api_res and api_res.get("is_plant", True):
            return True, api_res
            
    # Default to Local MobileNetV2 Deep Learning Model
    try:
        local_res = predict_disease_local(pil_image)
        return True, local_res
    except Exception as e:
        return False, {"error": f"Model inference error: {str(e)}"}
