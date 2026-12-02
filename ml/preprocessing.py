"""ml/preprocessing.py - Data ingestion, validation, scaling, and train-test splitting.
"""
from pathlib import Path
from typing import Tuple
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from config import DATASET_PATH, FEATURE_COLUMNS, TARGET_COLUMN

def load_and_validate_dataset(csv_path: Path = DATASET_PATH) -> pd.DataFrame:
    """Load the dataset and validate column existence and cleanliness."""
    if not csv_path.exists():
        raise FileNotFoundError(
            f"Crop recommendation dataset not found at '{csv_path}'. "
            "Please ensure data/crop_recommendation.csv exists."
        )
    
    df = pd.read_csv(csv_path)
    
    # Ensure expected columns are present
    expected_cols = set(FEATURE_COLUMNS + [TARGET_COLUMN])
    actual_cols = set(df.columns)
    missing = expected_cols - actual_cols
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")
        
    # Drop any null values
    df = df.dropna(subset=FEATURE_COLUMNS + [TARGET_COLUMN]).copy()
    
    # Clean label strings
    df[TARGET_COLUMN] = df[TARGET_COLUMN].astype(str).str.strip().str.lower()
    
    return df

def prepare_data(
    df: pd.DataFrame,
    test_size: float = 0.2,
    random_state: int = 42
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series, StandardScaler, LabelEncoder]:
    """Preprocess dataset: encode target labels, scale features, and perform stratified split.
    Returns:
        X_train_scaled, X_test_scaled, y_train, y_test, scaler, label_encoder
    """
    X = df[FEATURE_COLUMNS].copy()
    y = df[TARGET_COLUMN].copy()
    
    # Encode target labels
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    
    # Stratified Train-Test Split (80% train, 20% test) to prevent data leakage
    X_train, X_test, y_train, y_test = train_test_split(
        X, y_encoded,
        test_size=test_size,
        random_state=random_state,
        stratify=y_encoded
    )
    
    # Standard Scaler fitted ONLY on training set to prevent data leakage
    scaler = StandardScaler()
    X_train_scaled = pd.DataFrame(
        scaler.fit_transform(X_train),
        columns=FEATURE_COLUMNS,
        index=X_train.index
    )
    X_test_scaled = pd.DataFrame(
        scaler.transform(X_test),
        columns=FEATURE_COLUMNS,
        index=X_test.index
    )
    
    return X_train_scaled, X_test_scaled, y_train, y_test, scaler, le
