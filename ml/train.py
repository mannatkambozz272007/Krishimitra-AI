"""ml/train.py - Model training, hyperparameter configuration, evaluation, and serialization.
Trains:
  1. Decision Tree Classifier
  2. Random Forest Classifier
  3. XGBoost Classifier
"""
import json
import logging
from pathlib import Path
from typing import Dict, Any
import joblib
import numpy as np
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

from config import MODEL_DIR, DATASET_PATH
from ml.preprocessing import load_and_validate_dataset, prepare_data

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def train_all_models() -> Dict[str, Any]:
    """Train Decision Tree, Random Forest, and XGBoost models on the Kaggle Crop Recommendation dataset.
    Saves models and comprehensive evaluation metrics to disk.
    """
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    
    logging.info(f"Loading dataset from: {DATASET_PATH}")
    df = load_and_validate_dataset(DATASET_PATH)
    logging.info(f"Dataset shape: {df.shape}, Classes: {df['label'].nunique()}")
    
    X_train, X_test, y_train, y_test, scaler, le = prepare_data(df)
    classes = le.classes_.tolist()
    
    # Model candidates with tuned hyperparameters
    models = {
        "decision_tree": {
            "name": "Decision Tree Classifier",
            "estimator": DecisionTreeClassifier(
                criterion="gini",
                max_depth=14,
                min_samples_split=4,
                random_state=42
            )
        },
        "random_forest": {
            "name": "Random Forest Classifier",
            "estimator": RandomForestClassifier(
                n_estimators=150,
                max_depth=16,
                min_samples_split=3,
                random_state=42,
                n_jobs=-1
            )
        },
        "xgboost_model": {
            "name": "XGBoost Classifier",
            "estimator": XGBClassifier(
                n_estimators=120,
                max_depth=6,
                learning_rate=0.08,
                eval_metric="mlogloss",
                random_state=42,
                n_jobs=-1
            )
        }
    }
    
    evaluation_results = {}
    best_model_key = None
    best_f1_score = -1.0
    
    for key, spec in models.items():
        logging.info(f"--- Training {spec['name']} ---")
        clf = spec["estimator"]
        clf.fit(X_train, y_train)
        
        # Test predictions
        y_pred = clf.predict(X_test)
        
        acc = float(accuracy_score(y_test, y_pred))
        prec = float(precision_score(y_test, y_pred, average="weighted", zero_division=0))
        rec = float(recall_score(y_test, y_pred, average="weighted", zero_division=0))
        f1 = float(f1_score(y_test, y_pred, average="weighted", zero_division=0))
        cm = confusion_matrix(y_test, y_pred).tolist()
        report = classification_report(
            y_test, y_pred,
            target_names=classes,
            output_dict=True,
            zero_division=0
        )
        
        metrics = {
            "key": key,
            "name": spec["name"],
            "accuracy": round(acc, 4),
            "precision": round(prec, 4),
            "recall": round(rec, 4),
            "f1_score": round(f1, 4),
            "confusion_matrix": cm,
            "classification_report": report,
            "classes": classes
        }
        evaluation_results[key] = metrics
        
        logging.info(
            f"{spec['name']} => Accuracy: {acc * 100:.2f}%, "
            f"F1-Score: {f1 * 100:.2f}%, Precision: {prec * 100:.2f}%"
        )
        
        # Save model package (model, scaler, label_encoder, classes)
        package = {
            "model": clf,
            "scaler": scaler,
            "label_encoder": le,
            "classes": classes,
            "metrics": {
                "accuracy": acc,
                "f1_score": f1,
                "precision": prec,
                "recall": rec
            }
        }
        model_save_path = MODEL_DIR / f"{key}.pkl"
        joblib.dump(package, model_save_path)
        logging.info(f"Model saved to: {model_save_path}")
        
        # Track best model based on F1-score
        if f1 > best_f1_score:
            best_f1_score = f1
            best_model_key = key
            
    logging.info(f"Best performing model: {models[best_model_key]['name']} (F1: {best_f1_score:.4f})")
    
    # Save the best model as best_model.pkl
    best_package = joblib.load(MODEL_DIR / f"{best_model_key}.pkl")
    joblib.dump(best_package, MODEL_DIR / "best_model.pkl")
    
    # Save comprehensive evaluation summary
    summary_data = {
        "best_model_key": best_model_key,
        "best_model_name": models[best_model_key]["name"],
        "models": evaluation_results,
        "classes": classes,
        "features": df.columns.tolist()[:-1],
        "test_samples_count": len(y_test),
        "train_samples_count": len(y_train),
    }
    
    summary_file = MODEL_DIR / "evaluation_summary.json"
    with open(summary_file, "w", encoding="utf-8") as f:
        json.dump(summary_data, f, indent=2)
        
    logging.info(f"Evaluation summary written to: {summary_file}")
    return summary_data

if __name__ == "__main__":
    train_all_models()
