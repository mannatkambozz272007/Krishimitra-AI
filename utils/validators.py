"""utils/validators.py - Input validation and sanitation for KrishiMitra AI.
Ensures agricultural inputs conform to sensible physiological and soil chemistry limits.
"""
from typing import Dict, Tuple, List
from config import PARAM_RANGES

def validate_soil_inputs(data: Dict[str, float]) -> Tuple[bool, List[str]]:
    """Validate user inputs against sensible agronomic ranges.
    Returns:
        (is_valid: bool, error_messages: List[str])
    """
    errors = []
    
    for key, spec in PARAM_RANGES.items():
        if key not in data or data[key] is None:
            errors.append(f"Missing required parameter: {key}")
            continue
        
        val = data[key]
        try:
            val_float = float(val)
        except (ValueError, TypeError):
            errors.append(f"Parameter '{key}' must be a valid numeric value.")
            continue
            
        if val_float < spec["min"] or val_float > spec["max"]:
            errors.append(
                f"{key.upper()} value ({val_float} {spec['unit']}) is outside the acceptable range "
                f"[{spec['min']} - {spec['max']} {spec['unit']}]."
            )
            
    return (len(errors) == 0, errors)
