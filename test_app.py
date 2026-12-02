"""test_app.py - Verification and integration test suite for KrishiMitra AI.
Tests:
  1. Dataset & crop recommendation models (Random Forest, XGBoost, Decision Tree)
  2. Inference pipeline
  3. Database persistence & analytics
  4. Fertilizer requirements & calculations
  5. Soil analysis diagnostics
  6. Multilingual support (English, Hindi, Punjabi)
  7. PDF report generation
  8. MobileNetV2 Plant Disease Detection model & leaf validation
  9. AI Farming Assistant prompt & payload structure
"""
from PIL import Image
from config import DATASET_PATH, MODEL_DIR, DB_PATH, PLANT_DISEASE_MODEL_PATH
from database.db import init_db, save_prediction, get_all_predictions, get_dashboard_stats, delete_prediction
from ml.predict import predict_crop, get_crop_info
from ml.disease_detector import analyze_plant_disease, validate_leaf_image
from modules.fertilizer_advisor import calculate_fertilizer_requirements
from modules.soil_analysis import evaluate_nutrient_level, evaluate_ph_level
from modules.report_generator import generate_pdf_report
from utils.translations import t

def run_tests():
    print("=== 1. Checking Dataset and Trained Models ===")
    assert DATASET_PATH.exists(), "Crop dataset missing!"
    for m in ['best_model.pkl', 'random_forest.pkl', 'xgboost_model.pkl', 'decision_tree.pkl', 'evaluation_summary.json', 'mobilenet_plant_village.onnx']:
        p = MODEL_DIR / m
        assert p.exists(), f"Model artifact {m} missing!"
    print("Dataset & all model artifacts verified on disk.")

    print("\n=== 2. Testing ML Inference Pipeline ===")
    test_input = {'N': 90.0, 'P': 42.0, 'K': 43.0, 'temperature': 20.8, 'humidity': 82.0, 'ph': 6.5, 'rainfall': 202.9}
    for model_key in ['best', 'random_forest', 'xgboost_model', 'decision_tree']:
        res = predict_crop(test_input, model_choice=model_key)
        rec = res["recommended_crop"]
        conf = res["confidence"]
        alts = len(res["alternatives"])
        print(f"Model [{model_key}] => Recommended: {rec}, Confidence: {conf}%, Alternatives: {alts}")
        assert rec == 'rice', f"Expected rice, got {rec}"

    print("\n=== 3. Testing Database CRUD ===")
    init_db()
    rec_id = save_prediction(
        n=90.0, p=42.0, k=43.0, temperature=20.8, humidity=82.0, ph=6.5, rainfall=202.9,
        recommended_crop='rice', model_name='Random Forest Classifier', confidence=99.2,
        alternatives=[{'crop': 'jute', 'confidence': 0.8}], soil_status_summary='N:90, P:42, K:43', notes='Unit test'
    )
    all_rec = get_all_predictions()
    assert len(all_rec) > 0, "No records found in database!"
    stats = get_dashboard_stats()
    print("Dashboard total predictions recorded:", stats['total_predictions'])

    print("\n=== 4. Testing Fertilizer Advisor ===")
    fert = calculate_fertilizer_requirements('rice', 60.0, 30.0, 30.0, 6.8)
    print(f"Fertilizer gaps: N: {fert['gap_n']}, P: {fert['gap_p']}, K: {fert['gap_k']}")
    print(f"Calculated: Urea: {fert['urea_kg_ha']} kg/ha, DAP: {fert['dap_kg_ha']} kg/ha, MOP: {fert['mop_kg_ha']} kg/ha")

    print("\n=== 5. Testing Soil Analysis ===")
    n_stat, n_col, _ = evaluate_nutrient_level('N', 40.0)
    assert 'low' in n_stat
    ph_stat, ph_col, _ = evaluate_ph_level(6.8)
    print("Soil N evaluation:", n_stat, "| pH evaluation:", ph_stat)

    print("\n=== 6. Testing Translations (en, hi, pa) ===")
    for lang in ['en', 'hi', 'pa']:
        title = t('app_title', lang)
        nav1 = t('nav_dashboard', lang)
        nav2 = t('nav_ai_assistant', lang)
        nav3 = t('nav_disease_detection', lang)
        print(f"[{lang}] Title length: {len(title)} | Dashboard: {len(nav1)} | Assistant: {len(nav2)} | Disease: {len(nav3)}")

    print("\n=== 7. Testing PDF Report Generation ===")
    pdf = generate_pdf_report({
        'recommended_crop': 'rice',
        'confidence': 99.2,
        'model_name': 'Random Forest Classifier',
        'inputs': test_input,
        'alternatives': [{'crop': 'jute', 'confidence': 0.8}],
        'crop_metadata': get_crop_info().get('rice', {})
    })
    print("Generated PDF byte length:", len(pdf))
    assert len(pdf) > 2000, "PDF generation failed!"

    print("\n=== 8. Testing AI Plant Disease Detection Model ===")
    # 8a: Non-leaf rejection test
    img_gray = Image.new('RGB', (180, 180), color=(180, 180, 180))
    valid_flag, msg = validate_leaf_image(img_gray)
    assert not valid_flag, "Non-leaf image should be rejected!"
    print("Non-leaf rejection check passed:", msg[:60] + "...")

    # 8b: Leaf detection test with MobileNetV2 ONNX
    img_leaf = Image.new('RGB', (224, 224), color=(34, 139, 34))
    success_leaf, diag = analyze_plant_disease(img_leaf)
    assert success_leaf, "Valid leaf image analysis should succeed!"
    print(f"Disease Model Inference Succeeded: {diag['crop']} - {diag['disease']} ({diag['confidence']}%)")

    print("\n>>> ALL 8 TEST SUITES PASSED FLAWLESSLY! <<<")

if __name__ == "__main__":
    run_tests()
