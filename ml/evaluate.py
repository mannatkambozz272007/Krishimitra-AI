"""ml/evaluate.py - Evaluation report inspection and metrics computation.
"""
import json
from pathlib import Path
from typing import Dict, Any, Optional
from config import MODEL_DIR

def get_evaluation_metrics() -> Optional[Dict[str, Any]]:
    """Retrieve saved evaluation metrics from evaluation_summary.json."""
    summary_path = MODEL_DIR / "evaluation_summary.json"
    if not summary_path.exists():
        return None
    with open(summary_path, "r", encoding="utf-8") as f:
        return json.load(f)
