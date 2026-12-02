"""modules/about.py - Project documentation, methodology, data lineage, and developer information.
"""
import streamlit as st
from utils.translations import t

def render_about_module(lang: str = "en"):
    """Render the About Project UI view."""
    st.markdown(f"## {t('about_title', lang)}")
    st.markdown(f"*{t('about_sub', lang)}*")
    st.markdown("---")
    
    st.markdown("""
    ### 🌾 Project Objective & Scope
    **KrishiMitra AI** is a decision-support platform designed to empower farmers, agricultural scientists, university students, and extension officers (particularly across the agro-climatic zones of Punjab, India).
    
    Rather than merely offering static crop predictions, KrishiMitra AI integrates:
    1. **Soil Nutrient Diagnostics:** Benchmarked against Indian Council of Agricultural Research (ICAR) critical levels.
    2. **Multi-Model Machine Learning Engine:** Incorporating Decision Trees, Random Forests, and XGBoost trained on real agricultural datasets.
    3. **Scientific Fertilizer Advisor:** Formulating custom NPK gap analysis with split application schedules (Urea, DAP, MOP) following Punjab Agricultural University (PAU) guidelines.
    4. **Weather Risk Intelligence:** Providing actionable spraying and irrigation advisories.
    5. **Persistent Farm Record-Keeping:** Storing assessment histories in an SQLite database with dynamic, publication-grade PDF report exports.
    
    ---
    
    ### 🔬 Machine Learning Pipeline & Data Provenance
    - **Dataset Source:** Authentic public Kaggle Crop Recommendation Dataset comprising **2,200 observation instances** across **22 distinct crop cultivars**.
    - **Features Recorded:**
      - Soil Macronutrients: Nitrogen (N), Phosphorus (P), Potassium (K) in kg/ha.
      - Edaphic Reaction: Soil pH (acidity/alkalinity scale).
      - Atmospheric Parameters: Temperature (°C), Relative Humidity (%), and Rainfall (mm).
    - **Validation Strategy:** Stratified 80/20 train/test splitting to prevent label leakage and ensure balanced representation across all 22 classes.
    - **Algorithms Implemented:**
      - **Decision Tree Classifier:** Fast, interpretable baseline (98.18% Accuracy).
      - **Random Forest Classifier:** Ensemble bagging with 150 estimators (99.55% Accuracy, Selected Best Model).
      - **XGBoost Classifier:** Gradient boosted decision trees (98.86% Accuracy).
    - **Model Persistence:** Serialized with `joblib` into reproducible pipeline packages containing trained weights, feature scalers, and label encoders.
    
    ---
    
    ### 📍 Focus Region: Punjab Agriculture
    The state of Punjab ("The Granary of India") faces pressing agronomic challenges:
    - **Groundwater Depletion:** Over-reliance on intensive Paddy cultivation has severely drawn down the water table.
    - **Soil Health Imbalance:** Widespread over-application of subsidized Urea relative to Phosphorus and Potash has disrupted the ideal 4:2:1 NPK stoichiometry.
    - **Crop Diversification:** Promoting viable alternative crops such as **Maize, Cotton, Moong, Basmati, and Horticulture (Kinnow/Vegetables)** is essential for sustainable agriculture.
    
    KrishiMitra AI specifically accounts for these regional priorities in its recommendation ranking, alternative matching, and fertilizer guidance.
    
    ---
    
    ### ⚖️ Agricultural Advisory Disclaimer
    KrishiMitra AI is intended strictly as an **educational and advisory decision-support tool**. Model predictions and confidence levels reflect mathematical pattern recognition over historical trial datasets. Farmers must always verify localized conditions, water salinity, seed certification, and consult their local **Krishi Vigyan Kendra (KVK)** or agricultural officer before committing financial investments.
    """)
