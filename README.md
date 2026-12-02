# KrishiMitra AI: Intelligent Farming Platform
> *"Smarter Farming. Better Decisions. Sustainable Future."*

KrishiMitra AI is a full-stack agronomic intelligence and decision-support platform engineered for farmers, agricultural students, researchers, and extension advisors (especially across the agro-climatic zones of Punjab, India).

The platform integrates Machine Learning crop recommendation, deep learning plant disease detection, bilingual conversational AI assistance, soil diagnostics, fertilizer calculation, weather intelligence, persistent farm records, and publication-ready PDF reports.

---

## 🌟 Upgraded Core Features

### 1. 🤖 AI Farming Assistant (Conversational Chatbot)
- **ChatGPT-Style Agronomic Chat Interface:** Interactive conversational AI trained specifically for Indian and Punjab agriculture.
- **Multilingual Support:** Converses fluently in **English**, **ਪੰਜਾਬੀ (Punjabi Gurmukhi)**, and **हिन्दी (Hindi Devanagari)**.
- **Agricultural Capabilities:** Answers complex queries on crop selection, pest & disease identification, fertilizer management (Urea/DAP/MOP), irrigation cycles, frost protection, and government schemes.
- **Configurable LLM Backend:** Connects to state-of-the-art LLM APIs (**Google Gemini 1.5/2.0 Flash**, **OpenAI**, or **Groq**) with clean environment variable isolation (`GEMINI_API_KEY`).
- **Integrity First:** Clear setup guidance when keys are absent — strictly no fake mock responses.

### 2. 🍃 AI Plant Disease Detection (Neural Network Vision)
- **Computer Vision Leaf Verification:** Built-in heuristic validates uploaded images to ensure they contain recognizable plant leaves before inference (rejecting random non-plant photos).
- **MobileNetV2 Deep Learning CNN:** Genuine ONNX neural network trained on the benchmark **PlantVillage 38-class dataset**, performing inference locally in under 30 milliseconds.
- **Dual Engine Option:** Toggle between local deep learning inference and cloud multi-modal vision AI.
- **Comprehensive Pathology Reports:**
  1. Identified Crop Name
  2. Detected Disease / Pathology
  3. Diagnostic Confidence with certainty alerts for low-confidence images (< 45%)
  4. Symptoms Observed
  5. Causal Organisms & Weather Drivers
  6. Cultural, Biological & Standard Chemical Treatments
  7. Preventative Farming Practices
  8. Specific Expert Consultation Thresholds

### 3. 🌾 Intelligent Crop Recommendation Engine
- Evaluates soil macronutrients (Nitrogen, Phosphorus, Potassium), edaphic reaction (pH), and atmospheric factors (Temperature, Humidity, Rainfall).
- Trained on the benchmark 2,200-sample Kaggle Crop Recommendation dataset.
- Provides primary recommendations, algorithmic prediction confidence, comprehensive agronomic justifications, and viable alternative crop options.

### 4. 🧠 Multi-Model Machine Learning Engine
- **Random Forest Classifier (Selected Best Model - 99.55% Accuracy & F1-Score)**
- **XGBoost Classifier (98.86% Accuracy & F1-Score)**
- **Decision Tree Classifier (98.18% Accuracy & F1-Score)**
- In-app model evaluation dashboard with confusion matrices and one-click retraining.

### 5. 🌱 Soil Health & Nutrient Diagnostics
- Evaluates N-P-K and pH levels against Indian Council of Agricultural Research (ICAR) reference benchmarks.
- Interactive Plotly Macronutrient Balance Radar and comparative threshold bar charts.

### 6. 🧪 Fertilizer Advisor & Split Scheduling
- Calculates crop-specific NPK nutrient deficits based on soil test inputs.
- Formulates commercial fertilizer combinations (Urea, DAP, MOP, SSP) with transparent mathematical derivations and Punjab Agricultural University (PAU) split scheduling.

### 7. 🌦️ Weather Insights & Agro-Meteorology
- Real-time weather via OpenWeatherMap API + regional agro-climatic presets for Punjab districts (Ludhiana, Bathinda, Amritsar, Jalandhar, Patiala, Fazilka).
- Actionable advisories for field irrigation, spraying windows, and humidity-driven fungal disease risks.

### 8. ⚖️ Multi-Crop Agronomic Comparison
- Side-by-side comparative analysis of 2 to 4 crops across water demand, duration, NPK uptake, economic advantages, and regional risks.

### 9. 📋 Farm Prediction History & Database
- Backed by persistent local SQLite database (`database/krishimitra.db`).
- Search, filter, delete records, and export to CSV.

### 10. 📄 Publication-Grade PDF Report Generator
- High-quality, printable agricultural assessment reports generated via ReportLab with branding, input summaries, and disclaimers.

---

## 🧭 Navigation Order
1. **Dashboard**
2. **Crop Recommendation**
3. **Soil Analysis**
4. **Fertilizer Advisor**
5. **Weather Insights**
6. **Crop Comparison**
7. **AI Farming Assistant**
8. **AI Disease Detection**
9. **Prediction History**

---

## 🏗️ Directory Structure

```
krishimitra_ai/
├── app.py                      # Streamlit application entry point & navigation routing
├── config.py                   # Central constants, ICAR ranges, theme palette, and paths
├── requirements.txt            # Python dependencies
├── README.md                   # Comprehensive documentation
├── test_app.py                 # Automated verification test suite
├── .env.example                # Environment variables template
│
├── data/
│   └── crop_recommendation.csv # Authentic Kaggle Crop Recommendation dataset (2,200 rows)
│
├── models/
│   ├── best_model.pkl          # Champion model pipeline (Random Forest)
│   ├── random_forest.pkl       # Trained Random Forest Classifier package
│   ├── xgboost_model.pkl       # Trained XGBoost Classifier package
│   ├── decision_tree.pkl       # Trained Decision Tree Classifier package
│   ├── mobilenet_plant_village.onnx # Trained MobileNetV2 PlantVillage CNN
│   ├── mobilenet_plant_config.json  # 38-class mapping configuration
│   └── evaluation_summary.json # Metrics, confusion matrices, and class reports
│
├── ml/
│   ├── __init__.py
│   ├── preprocessing.py        # Data ingestion, validation, scaling, and stratified split
│   ├── train.py                # Model training, hyperparameter tuning & serialization
│   ├── evaluate.py             # Evaluation loader and report generation
│   ├── predict.py              # Crop inference engine & agronomic explanations
│   └── disease_detector.py     # Plant leaf validation & MobileNetV2 disease classification
│
├── database/
│   ├── __init__.py
│   └── db.py                   # SQLite persistence layer (CRUD, history, CSV export)
│
├── modules/
│   ├── __init__.py
│   ├── overview.py             # SaaS dashboard, live statistics, and trend visualizations
│   ├── recommendation.py       # Core recommendation form, presets, and result cards
│   ├── soil_analysis.py        # Soil health diagnostics, radar & bar charts
│   ├── fertilizer_advisor.py   # Crop nutrient gap analysis & PAU fertilizer recommendations
│   ├── weather.py              # Live OpenWeatherMap API & Punjab regional presets
│   ├── crop_comparison.py      # Side-by-side multi-crop comparison
│   ├── chatbot.py              # AI Farming Assistant conversational interface
│   ├── disease_detection.py    # AI Plant Disease Detection leaf upload & diagnosis
│   ├── history.py              # Historical record table, search, delete & CSV export
│   └── report_generator.py     # ReportLab PDF report generation
│
├── assets/
│   ├── styles.css              # Custom agricultural SaaS CSS theme
│   ├── crop_info.json          # Agronomic metadata for all 22 crop cultivars
│   └── disease_info.json       # Pathology guide for all 38 PlantVillage classes
│
└── utils/
    ├── __init__.py
    ├── translations.py         # Complete translations (English, Hindi, Punjabi)
    └── validators.py           # Soil input validation and range checking
```

---

## 🚀 Running the Application

### 1. Navigate to Project Directory
```powershell
cd "c:\Users\Admin\Desktop\KrishiMantra AI\krishimitra_ai"
```

### 2. Run Test Suite
```powershell
python test_app.py
```
*(All 8 test suites pass).*

### 3. Start Web Server
```powershell
streamlit run app.py
```
Open **[http://localhost:8501](http://localhost:8501)** in your browser.
