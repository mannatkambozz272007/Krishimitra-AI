"""utils/translations.py - Comprehensive Multilingual Dictionary for KrishiMitra AI.
Supports English (en), Hindi (hi), and Punjabi (pa).
"""

TRANSLATIONS = {
    "en": {
        # App Meta
        "app_title": "KrishiMitra AI",
        "app_tagline": "Smarter Farming. Better Decisions. Sustainable Future.",
        "welcome_hero_title": "Welcome to KrishiMitra AI",
        "welcome_hero_sub": "Your intelligent agronomic decision-support companion for precision farming, soil health diagnostics, and smart crop recommendations in Punjab and beyond.",
        
        # Navigation
        "nav_dashboard": "Dashboard",
        "nav_overview": "Dashboard",
        "nav_crop_recommendation": "Crop Recommendation",
        "nav_soil_analysis": "Soil Analysis",
        "nav_fertilizer_advisor": "Fertilizer Advisor",
        "nav_weather_insights": "Weather Insights",
        "nav_crop_comparison": "Crop Comparison",
        "nav_ai_assistant": "AI Farming Assistant",
        "nav_disease_detection": "AI Disease Detection",
        "nav_prediction_history": "Prediction History",
        "nav_model_performance": "Model Performance",
        "sidebar_heading": "Navigation Menu",
        "select_language": "Choose Language / ਭਾਸ਼ਾ / भाषा",
        "current_system_status": "System Status: Active & Operational",

        # Metrics / Overview
        "stat_total_predictions": "Total Predictions",
        "stat_top_crop": "Most Recommended Crop",
        "stat_crop_categories": "Crop Categories Supported",
        "stat_saved_reports": "Saved Agronomic Records",
        "no_predictions_yet": "No predictions recorded yet. Run your first soil assessment to generate insights!",
        "quick_actions_title": "Platform Action Center",
        "quick_action_soil": "Analyze My Soil",
        "quick_action_soil_desc": "Assess NPK ratios, soil pH, and nutrient adequacy according to ICAR benchmarks.",
        "quick_action_crop": "Recommend a Crop",
        "quick_action_crop_desc": "Harness trained ML models (Decision Tree, Random Forest, XGBoost) for crop prediction.",
        "quick_action_fert": "Check Fertilizer Needs",
        "quick_action_fert_desc": "Calculate crop-specific NPK deficits and receive balanced fertilizer application splits.",
        "quick_action_weather": "Weather Insights",
        "quick_action_weather_desc": "Inspect real-time weather observations, monsoon suitability, and spraying advisories.",
        "quick_action_ai_assistant": "AI Farming Assistant",
        "quick_action_ai_assistant_desc": "Chat with our bilingual AI Agronomist on crop diseases, pests, and farm management.",
        "quick_action_disease": "AI Disease Detection",
        "quick_action_disease_desc": "Upload leaf photos for instant neural-network disease diagnosis and treatment guidance.",
        "charts_distribution_title": "Crop Recommendation Distribution",
        "charts_history_trend": "Soil Parameter Trends Across Recent Assessments",

        # AI Farming Assistant Chatbot
        "ai_assistant_sub": "Your bilingual agronomic chatbot for crop diseases, pests, fertilizers, and field operations.",
        "chat_welcome_title": "How can I assist your farm today?",
        "chat_welcome_sub": "Ask me anything in English, ਪੰਜਾਬੀ (Gurmukhi), or हिन्दी (Devanagari).",
        "chat_suggested_heading": "Suggested Questions to Get Started",
        "chat_input_placeholder": "Ask your farming question (e.g., 'How to treat Yellow Rust in Wheat?')...",
        "chat_setup_required_title": "AI Assistant API Key Setup Required",
        "chat_setup_required_desc": "To engage in natural language conversations, KrishiMitra AI requires a valid LLM API key (Google Gemini, OpenAI, or Groq). No fake responses are displayed to preserve scientific credibility.",

        # AI Disease Detection
        "disease_module_desc": "Upload crop leaf photographs for instant neural network disease classification, symptoms, and treatment protocols.",
        "upload_leaf_title": "Upload or Drag Crop Leaf Photograph",
        "upload_leaf_sub": "Ensure the leaf is in focus and well-lit with clear view of any spots or lesions.",

        # Crop Recommendation Form
        "rec_title": "Intelligent Crop Recommendation Engine",
        "rec_desc": "Enter your soil test values and prevailing agro-climatic conditions below to receive scientific crop suggestions.",
        "label_n": "Nitrogen (N)",
        "desc_n": "Ratio of available Nitrogen in soil (kg/ha)",
        "label_p": "Phosphorus (P)",
        "desc_p": "Ratio of available Phosphorus in soil (kg/ha)",
        "label_k": "Potassium (K)",
        "desc_k": "Ratio of available Potassium in soil (kg/ha)",
        "label_temp": "Temperature (°C)",
        "desc_temp": "Average ambient temperature in Celsius",
        "label_humidity": "Relative Humidity (%)",
        "desc_humidity": "Atmospheric relative humidity percentage",
        "label_ph": "Soil pH",
        "desc_ph": "Soil acidity or alkalinity measure (0 to 14)",
        "label_rainfall": "Rainfall (mm)",
        "desc_rainfall": "Seasonal / expected rainfall in millimeters",
        "sample_preset_label": "Select Preset Sample (Testing)",
        "sample_preset_none": "-- Select a Sample Preset --",
        "sample_preset_punjab_wheat_rice": "Punjab Central Zone (Rice / High Moisture)",
        "sample_preset_southwest_cotton": "Southwest Punjab (Cotton / High NPK)",
        "sample_preset_submountain_maize": "Kandi / Sub-Mountain (Maize / Moderate Rain)",
        "sample_preset_semiarid_pulses": "Semi-Arid Tract (Pulses / Low Rain & N)",
        "btn_predict": "Analyze Soil & Recommend Crop",
        "btn_reset": "Reset Form",
        "model_selector_label": "Select Machine Learning Model",
        "model_best_auto": "Auto Best Model (Evaluated Highest F1)",
        "model_rf": "Random Forest Classifier",
        "model_xgb": "XGBoost Classifier",
        "model_dt": "Decision Tree Classifier",

        # Recommendation Results
        "results_heading": "Agronomic Recommendation Results",
        "recommended_crop_label": "Primary Recommended Crop",
        "model_used_label": "Inference Model Used",
        "model_confidence_label": "Model Prediction Confidence",
        "confidence_disclaimer": "Note: Model confidence represents algorithm classification certainty based on historical training data. Real-world crop success depends on local field drainage, seed quality, and pest pressures.",
        "why_recommended_title": "Agronomic Suitability Explanation",
        "alternative_crops_title": "Alternative Viable Crop Options",
        "input_summary_title": "Input Soil & Climatic Parameters Summary",
        "btn_download_pdf": "Download Official PDF Report",
        "btn_save_success": "Assessment successfully saved to local persistent database!",

        # Soil Analysis
        "soil_title": "Soil Health & Nutrient Diagnostics",
        "soil_desc": "Benchmark your soil's macronutrients (N-P-K) and pH against Indian Council of Agricultural Research (ICAR) reference standards.",
        "soil_status_low": "Deficient / Low",
        "soil_status_medium": "Optimum / Medium",
        "soil_status_high": "Excess / High",
        "soil_radar_title": "Macronutrient Balance Radar",
        "soil_ph_status_title": "Soil Reaction (pH) Evaluation",
        "soil_action_items": "Key Soil Management Recommendations",
        "soil_disclaimer": "Agricultural Disclaimer: This digital diagnostic is intended for general guidance. Always verify with an accredited soil testing laboratory before large-scale fertilizer purchases.",

        # Fertilizer Advisor
        "fert_title": "Fertilizer Requirement & Advisory Engine",
        "fert_desc": "Calculate crop-specific nutrient gaps based on your soil test inputs and receive scientifically sound fertilizer dosage guidelines.",
        "fert_select_crop": "Target Crop for Fertilizer Planning",
        "fert_gap_title": "Crop Nutrient Gap Analysis (Target vs Current Soil)",
        "fert_dosage_title": "Suggested Fertilizer Combinations",
        "fert_split_application": "Scientific Split Application Schedule",
        "fert_disclaimer": "Fertilizer quantities are benchmark estimates. Final applications should account for organic manure (FYM), green manuring, and regional recommendations from Punjab Agricultural University (PAU).",

        # Weather Insights
        "weather_title": "Weather Insights & Agro-Meteorology",
        "weather_desc": "Check live meteorological parameters or select regional Punjab agro-climatic zones for farming advisories.",
        "weather_mode": "Weather Data Source",
        "weather_mode_manual": "Manual Input / Regional Presets",
        "weather_mode_api": "Live OpenWeatherMap API",
        "weather_city_select": "Select Punjab Agricultural Region",
        "weather_temp": "Temperature",
        "weather_humidity": "Humidity",
        "weather_rain": "Rainfall / Forecast",
        "weather_advisory": "Farming Operations Weather Advisory",

        # Crop Comparison
        "comp_title": "Multi-Crop Agronomic Comparison",
        "comp_desc": "Compare ecological, nutritional, and financial requirements between recommended and alternative crops side-by-side.",
        "comp_select_crops": "Select Crops to Compare (2 to 4 crops)",
        "comp_table_header": "Detailed Comparative Breakdown",

        # Prediction History
        "hist_title": "Farm Prediction History & Record Book",
        "hist_desc": "Search, filter, review, and export all historical soil assessments stored securely in your local SQLite database.",
        "hist_search_placeholder": "Search by crop name or model...",
        "hist_btn_delete": "Delete Selected Record",
        "hist_btn_export_csv": "Export History as CSV",
        "hist_no_records": "No prediction history found. Submit a recommendation to create your first entry.",

        # Model Performance
        "model_perf_title": "Machine Learning Model Architecture & Performance",
        "model_perf_desc": "Evaluated on the authentic Kaggle Crop Recommendation Dataset using stratified 80/20 train/test split.",
        "model_btn_retrain": "Retrain All ML Models from Dataset",
        "model_retrain_success": "All models successfully retrained and updated on disk!",
    },

    "hi": {
        # App Meta
        "app_title": "कृषिमित्र AI",
        "app_tagline": "स्मार्ट खेती। बेहतर निर्णय। सतत भविष्य।",
        "welcome_hero_title": "कृषिमित्र AI में आपका स्वागत है",
        "welcome_hero_sub": "पंजाब और पूरे भारत के किसानों, छात्रों और कृषि सलाहकारों के लिए सटीक फसल सिफारिश और मिट्टी स्वास्थ्य विश्लेषण मंच।",
        
        # Navigation
        "nav_dashboard": "डैशबोर्ड (Dashboard)",
        "nav_overview": "डैशबोर्ड (Dashboard)",
        "nav_crop_recommendation": "फसल सिफारिश (Crop Recommendation)",
        "nav_soil_analysis": "मिट्टी विश्लेषण (Soil Analysis)",
        "nav_fertilizer_advisor": "उर्वरक सलाहकार (Fertilizer Advisor)",
        "nav_weather_insights": "मौसम जानकारी (Weather Insights)",
        "nav_crop_comparison": "फसल तुलना (Crop Comparison)",
        "nav_ai_assistant": "AI कृषि सहायक (AI Assistant)",
        "nav_disease_detection": "AI पादप रोग पहचान (Disease Detection)",
        "nav_prediction_history": "पूर्वानुमान इतिहास (Prediction History)",
        "nav_model_performance": "मॉडल प्रदर्शन (Model Performance)",
        "sidebar_heading": "नेविगेशन मेन्यू",
        "select_language": "भाषा चुनें / Choose Language",
        "current_system_status": "सिस्टम स्थिति: सक्रिय एवं कार्यरत",

        # Metrics / Overview
        "stat_total_predictions": "कुल पूर्वानुमान",
        "stat_top_crop": "सर्वाधिक अनुशंसित फसल",
        "stat_crop_categories": "समर्थित फसल श्रेणियां",
        "stat_saved_reports": "सहेजे गए कृषि रिकॉर्ड",
        "no_predictions_yet": "अभी तक कोई पूर्वानुमान रिकॉर्ड नहीं है। नई जानकारी के लिए मिट्टी का परीक्षण करें!",
        "quick_actions_title": "मुख्य कार्य केंद्र",
        "quick_action_soil": "मेरी मिट्टी का विश्लेषण करें",
        "quick_action_soil_desc": "ICAR मानकों के आधार पर NPK अनुपात और मिट्टी pH का आकलन करें।",
        "quick_action_crop": "फसल की सिफारिश प्राप्त करें",
        "quick_action_crop_desc": "प्रशिक्षित मशीन लर्निंग मॉडल द्वारा सर्वोत्तम फसल की सिफारिश पाएं।",
        "quick_action_fert": "उर्वरक की आवश्यकता जांचें",
        "quick_action_fert_desc": "फसल अनुसार पोषक तत्वों की कमी और संतुलित उर्वरक खुराक जानें।",
        "quick_action_weather": "मौसम सलाह देखें",
        "quick_action_weather_desc": "सटीक मौसम स्थिति, वर्षा पूर्वानुमान और छिड़काव सलाह प्राप्त करें।",
        "quick_action_ai_assistant": "AI कृषि सहायक चैट",
        "quick_action_ai_assistant_desc": "फसलों की बीमारी, कीटनाशक और खेती के सवालों पर AI से सीधे बात करें।",
        "quick_action_disease": "पत्तियों की बीमारी पहचानें",
        "quick_action_disease_desc": "पत्ते का फोटो अपलोड करें और तुरंत बीमारी, लक्षण और उपचार जानें।",
        "charts_distribution_title": "फसल सिफारिश वितरण",
        "charts_history_trend": "हाल के परीक्षणों में मिट्टी पोषक तत्व के रुझान",

        # AI Farming Assistant Chatbot
        "ai_assistant_sub": "फसलों की बीमारियों, कीटों, उर्वरकों और कृषि कार्यों पर बहुभाषी AI चैटबॉट।",
        "chat_welcome_title": "आज आपकी खेती में मैं कैसे सहायता कर सकता हूँ?",
        "chat_welcome_sub": "मुझसे हिन्दी, पंजाबी या अंग्रेजी में कोई भी कृषि सम्बन्धी प्रश्न पूछें।",
        "chat_suggested_heading": "शुरुआत के लिए सुझाए गए प्रश्न",
        "chat_input_placeholder": "अपना कृषि प्रश्न यहाँ लिखें (उदा. 'गेहूं में पीला रतुआ का इलाज क्या है?')...",
        "chat_setup_required_title": "AI सहायक के लिए API Key आवश्यक है",
        "chat_setup_required_desc": "प्राकृतिक भाषा में वास्तविक बातचीत करने के लिए Google Gemini या OpenAI API Key दर्ज करें। वैज्ञानिक विश्वसनीयता बनाए रखने के लिए कोई नकली उत्तर उत्पन्न नहीं किए जाते।",

        # AI Disease Detection
        "disease_module_desc": "पत्तियों की बीमारी की पहचान, लक्षण और सटीक उपचार के लिए फोटो अपलोड करें।",
        "upload_leaf_title": "फसल के पत्ते की फोटो अपलोड करें",
        "upload_leaf_sub": "सुनिश्चित करें कि पत्ता साफ, स्पष्ट और अच्छी रोशनी में केंद्रित हो।",

        # Crop Recommendation Form
        "rec_title": "बुद्धिमान फसल अनुशंसा प्रणाली",
        "rec_desc": "वैज्ञानिक फसल सुझाव प्राप्त करने के लिए अपनी मिट्टी के पोषक तत्व और जलवायु डेटा दर्ज करें।",
        "label_n": "नाइट्रोजन (N)",
        "desc_n": "मिट्टी में उपलब्ध नाइट्रोजन की मात्रा (kg/ha)",
        "label_p": "फास्फोरस (P)",
        "desc_p": "मिट्टी में उपलब्ध फास्फोरस की मात्रा (kg/ha)",
        "label_k": "पोटेशियम (K)",
        "desc_k": "मिट्टी में उपलब्ध पोटेशियम की मात्रा (kg/ha)",
        "label_temp": "तापमान (°C)",
        "desc_temp": "औसत वायुमंडलीय तापमान",
        "label_humidity": "सापेक्ष आर्द्रता (%)",
        "desc_humidity": "वातावरण में नमी का प्रतिशत",
        "label_ph": "मिट्टी pH मान",
        "desc_ph": "मिट्टी का अम्लीय या क्षारीय स्तर (0 से 14)",
        "label_rainfall": "वर्षा (मिमी)",
        "desc_rainfall": "अनुमानित / मौसमी वर्षा (मिमी में)",
        "sample_preset_label": "परीक्षण हेतु प्रीसेट डेटा चुनें",
        "sample_preset_none": "-- एक नमूना डेटा चुनें --",
        "sample_preset_punjab_wheat_rice": "मध्य पंजाब क्षेत्र (धान / अधिक नमी)",
        "sample_preset_southwest_cotton": "दक्षिण-पश्चिम पंजाब (कपास / उच्च NPK)",
        "sample_preset_submountain_maize": "कंडी / उप-पर्वतीय क्षेत्र (मक्का / मध्यम वर्षा)",
        "sample_preset_semiarid_pulses": "अर्ध-शुष्क क्षेत्र (दालें / कम वर्षा व नाइट्रोजन)",
        "btn_predict": "मिट्टी का विश्लेषण करें और फसल सुझाएं",
        "btn_reset": "फॉर्म रीसेट करें",
        "model_selector_label": "मशीन लर्निंग मॉडल चुनें",
        "model_best_auto": "सर्वश्रेष्ठ मॉडल (सर्वाधिक F1 स्कोर)",
        "model_rf": "रैंडम फॉरेस्ट क्लासिफायर (Random Forest)",
        "model_xgb": "XGBoost क्लासिफायर",
        "model_dt": "डिसीजन ट्री (Decision Tree)",

        # Recommendation Results
        "results_heading": "कृषि अनुशंसा परिणाम",
        "recommended_crop_label": "मुख्य अनुशंसित फसल",
        "model_used_label": "उपयोग किया गया ML मॉडल",
        "model_confidence_label": "मॉडल पूर्वानुमान विश्वसनीयता (Confidence)",
        "confidence_disclaimer": "ध्यान दें: मॉडल आत्मविश्वास ऐतिहासिक डेटा वर्गीकरण पर आधारित है। वास्तविक सफलता खेत के जल निकास और बीज गुणवत्ता पर निर्भर करती है।",
        "why_recommended_title": "यह फसल क्यों अनुशंसित है?",
        "alternative_crops_title": "वैकल्पिक उपयुक्त फसलें",
        "input_summary_title": "दर्ज किए गए मापदंडों का सारांश",
        "btn_download_pdf": "आधिकारिक PDF रिपोर्ट डाउनलोड करें",
        "btn_save_success": "रिकॉर्ड सफलतापूर्वक स्थानीय डेटाबेस में सहेजा गया!",

        # Soil Analysis
        "soil_title": "मिट्टी स्वास्थ्य और पोषक तत्व निदान",
        "soil_desc": "भारतीय कृषि अनुसंधान परिषद (ICAR) के मानकों पर अपनी मिट्टी के NPK और pH की जांच करें।",
        "soil_status_low": "कमी / निम्न (Low)",
        "soil_status_medium": "संतुलित / मध्यम (Medium)",
        "soil_status_high": "अधिक / उच्च (High)",
        "soil_radar_title": "पोषक तत्व संतुलन रडार",
        "soil_ph_status_title": "मिट्टी pH स्थिति विश्लेषण",
        "soil_action_items": "प्रमुख मिट्टी प्रबंधन सुझाव",
        "soil_disclaimer": "कृषि अस्वीकरण: यह डिजिटल विश्लेषण सामान्य मार्गदर्शन हेतु है। बड़े स्तर पर उर्वरक खरीदने से पहले प्रमाणित प्रयोगशाला से जांच अवश्य कराएं।",

        # Fertilizer Advisor
        "fert_title": "उर्वरक आवश्यकता एवं परामर्श प्रणाली",
        "fert_desc": "फसल अनुसार पोषक तत्वों की कमी की गणना करें और यूरिया, डीएपी और पोटाश का सटीक अनुपात जानें।",
        "fert_select_crop": "उर्वरक योजना हेतु लक्षित फसल",
        "fert_gap_title": "पोषक तत्व अंतर विश्लेषण (वर्तमान बनाम आवश्यक)",
        "fert_dosage_title": "सुझाए गए उर्वरक विकल्प",
        "fert_split_application": "वैज्ञानिक खुराक विभाजन अनुसूची",
        "fert_disclaimer": "उर्वरक मात्रा अनुमानित मानकों पर आधारित है। स्थानीय कृषि विज्ञान केंद्र या PAU की सिफारिशों के अनुसार उपयोग करें।",

        # Weather Insights
        "weather_title": "मौसम विश्लेषण और कृषि परामर्श",
        "weather_desc": "वास्तविक मौसम देखें या पंजाब के कृषि क्षेत्रों की मौसमी स्थिति के अनुसार खेती की योजना बनाएं।",
        "weather_mode": "मौसम डेटा स्रोत",
        "weather_mode_manual": "मैन्युअल इनपुट / क्षेत्रीय प्रीसेट",
        "weather_mode_api": "लाइव OpenWeatherMap API",
        "weather_city_select": "पंजाब कृषि क्षेत्र चुनें",
        "weather_temp": "तापमान",
        "weather_humidity": "नमी",
        "weather_rain": "वर्षा / पूर्वानुमान",
        "weather_advisory": "कृषि कार्यों के लिए मौसम सलाह",

        # Crop Comparison
        "comp_title": "बहु-फसल तुलनात्मक विश्लेषण",
        "comp_desc": "अनुशंसित और अन्य फसलों के बीच पानी, पोषक तत्व और आर्थिक लाभ की तुलना करें।",
        "comp_select_crops": "तुलना के लिए फसलें चुनें (2 से 4 फसलें)",
        "comp_table_header": "विस्तृत तुलना विवरण",

        # Prediction History
        "hist_title": "पूर्वानुमान इतिहास एवं रिकॉर्ड बुक",
        "hist_desc": "स्थानीय SQLite डेटाबेस में सुरक्षित अपने सभी पिछले परीक्षण खोजें, देखें और CSV में निर्यात करें।",
        "hist_search_placeholder": "फसल या मॉडल नाम से खोजें...",
        "hist_btn_delete": "चयनित रिकॉर्ड हटाएं",
        "hist_btn_export_csv": "इतिहास को CSV में निर्यात करें",
        "hist_no_records": "कोई पुराना रिकॉर्ड उपलब्ध नहीं है। पहली सिफारिश दर्ज करें।",

        # Model Performance
        "model_perf_title": "मशीन लर्निंग मॉडल संरचना एवं प्रदर्शन",
        "model_perf_desc": "वास्तविक 2,200 पंक्तियों वाले डेटासेट पर प्रशिक्षित तीनों मॉडलों के सटीक परिणाम।",
        "model_btn_retrain": "डेटासेट से सभी मॉडल पुनः प्रशिक्षित करें",
        "model_retrain_success": "सभी मॉडल सफलतापूर्वक पुनः प्रशिक्षित हो गए हैं!",
    },

    "pa": {
        # App Meta
        "app_title": "ਕ੍ਰਿਸ਼ੀਮਿੱਤਰ AI",
        "app_tagline": "ਚੰਗੀ ਖੇਤੀ। ਸੁਚੱਜੇ ਫੈਸਲੇ। ਟਿਕਾਊ ਭਵਿੱਖ।",
        "welcome_hero_title": "ਕ੍ਰਿਸ਼ੀਮਿੱਤਰ AI ਵਿੱਚ ਜੀ ਆਇਆਂ ਨੂੰ",
        "welcome_hero_sub": "ਪੰਜਾਬ ਅਤੇ ਦੇਸ਼ ਭਰ ਦੇ ਕਿਸਾਨ ਵੀਰਾਂ ਲਈ ਮਿੱਟੀ ਪਰਖ ਅਤੇ ਢੁਕਵੀਂ ਫਸਲ ਚੋਣ ਦਾ ਆਧੁਨਿਕ ਡਿਜੀਟਲ ਸਹਾਇਕ।",
        
        # Navigation
        "nav_dashboard": "ਡੈਸ਼ਬੋਰਡ (Dashboard)",
        "nav_overview": "ਡੈਸ਼ਬੋਰਡ (Dashboard)",
        "nav_crop_recommendation": "ਫਸਲ ਦੀ ਸਿਫਾਰਸ਼ (Crop Recommendation)",
        "nav_soil_analysis": "ਮਿੱਟੀ ਪਰਖ ਵਿਸ਼ਲੇਸ਼ਣ (Soil Analysis)",
        "nav_fertilizer_advisor": "ਖਾਦ ਸਲਾਹਕਾਰ (Fertilizer Advisor)",
        "nav_weather_insights": "ਮੌਸਮ ਜਾਣਕਾਰੀ (Weather Insights)",
        "nav_crop_comparison": "ਫਸਲਾਂ ਦੀ ਤੁਲਨਾ (Crop Comparison)",
        "nav_ai_assistant": "AI ਖੇਤੀ ਸਹਾਇਕ (AI Assistant)",
        "nav_disease_detection": "AI ਪੌਦਾ ਰੋਗ ਪਛਾਣ (Disease Detection)",
        "nav_prediction_history": "ਪਿਛਲਾ ਰਿਕਾਰਡ (Prediction History)",
        "nav_model_performance": "ਮਾਡਲ ਕਾਰਗੁਜ਼ਾਰੀ (Model Performance)",
        "sidebar_heading": "ਮੀਨੂ",
        "select_language": "ਭਾਸ਼ਾ ਚੁਣੋ / Select Language",
        "current_system_status": "ਸਿਸਟਮ ਸਥਿਤੀ: ਚਾਲੂ ਅਤੇ ਕਾਰਜਸ਼ੀਲ",

        # Metrics / Overview
        "stat_total_predictions": "ਕੁੱਲ ਭਵਿੱਖਬਾਣੀਆਂ",
        "stat_top_crop": "ਸਭ ਤੋਂ ਵੱਧ ਸਿਫਾਰਸ਼ ਕੀਤੀ ਫਸਲ",
        "stat_crop_categories": "ਕੁੱਲ ਫਸਲਾਂ ਦੀਆਂ ਕਿਸਮਾਂ",
        "stat_saved_reports": "ਸੰਭਾਲੇ ਗਏ ਖੇਤੀ ਰਿਕਾਰਡ",
        "no_predictions_yet": "ਅਜੇ ਤੱਕ ਕੋਈ ਰਿਕਾਰਡ ਦਰਜ ਨਹੀਂ ਹੈ। ਫਸਲ ਦੀ ਸਿਫਾਰਸ਼ ਲੈਣ ਲਈ ਮਿੱਟੀ ਦੇ ਅੰਕੜੇ ਭਰੋ!",
        "quick_actions_title": "ਮੁੱਖ ਕਾਰਜ ਕੇਂਦਰ",
        "quick_action_soil": "ਮੇਰੀ ਮਿੱਟੀ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ",
        "quick_action_soil_desc": "ICAR ਨਿਯਮਾਂ ਅਨੁਸਾਰ NPK ਅਨੁਪਾਤ ਅਤੇ ਮਿੱਟੀ ਦੀ pH ਪਰਖੋ।",
        "quick_action_crop": "ਫਸਲ ਦੀ ਸਿਫਾਰਸ਼ ਲਵੋ",
        "quick_action_crop_desc": "ਸਿੱਖਿਅਤ AI ਮਾਡਲਾਂ ਰਾਹੀਂ ਆਪਣੇ ਖੇਤ ਲਈ ਸਹੀ ਫਸਲ ਲੱਭੋ।",
        "quick_action_fert": "ਖਾਦ ਦੀ ਲੋੜ ਜਾਣੋ",
        "quick_action_fert_desc": "ਯੂਰੀਆ, ਡੀਏਪੀ ਅਤੇ ਪੋਟਾਸ਼ ਦੀ ਸਹੀ ਤੇ ਸੰਤੁਲਿਤ ਮਾਤਰਾ ਜਾਣੋ।",
        "quick_action_weather": "ਮੌਸਮ ਦੇਖੋ",
        "quick_action_weather_desc": "ਖੇਤੀ ਕੰਮਾਂ ਲਈ ਤਾਜ਼ਾ ਮੌਸਮ, ਬਾਰਿਸ਼ ਅਤੇ ਸਪਰੇਅ ਕਰਨ ਲਈ ਸਹੀ ਸਮਾਂ ਜਾਣੋ।",
        "quick_action_ai_assistant": "AI ਖੇਤੀ ਸਹਾਇਕ ਨਾਲ ਗੱਲਬਾਤ",
        "quick_action_ai_assistant_desc": "ਫਸਲਾਂ ਦੀਆਂ ਬਿਮਾਰੀਆਂ, ਕੀੜਿਆਂ ਅਤੇ ਖੇਤੀਬਾੜੀ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ AI ਤੋਂ ਪੁੱਛੋ।",
        "quick_action_disease": "ਪੱਤਿਆਂ ਦੀ ਬਿਮਾਰੀ ਪਰਖੋ",
        "quick_action_disease_desc": "ਬਿਮਾਰ ਪੱਤੇ ਦੀ ਫੋਟੋ ਅਪਲੋਡ ਕਰੋ ਅਤੇ ਤੁਰੰਤ ਬਿਮਾਰੀ ਤੇ ਇਲਾਜ ਜਾਣੋ।",
        "charts_distribution_title": "ਫਸਲ ਸਿਫਾਰਸ਼ ਵੰਡ",
        "charts_history_trend": "ਪਿਛਲੀਆਂ ਪਰਖਾਂ ਵਿੱਚ ਮਿੱਟੀ ਦੇ ਤੱਤਾਂ ਦਾ ਰੁਝਾਨ",

        # AI Farming Assistant Chatbot
        "ai_assistant_sub": "ਫਸਲਾਂ ਦੀਆਂ ਬਿਮਾਰੀਆਂ, ਕੀੜਿਆਂ, ਖਾਦਾਂ ਅਤੇ ਖੇਤ ਦੇ ਕੰਮਾਂ ਬਾਰੇ ਦੋਭਾਸ਼ੀ AI ਸਹਾਇਕ।",
        "chat_welcome_title": "ਅੱਜ ਮੈਂ ਤੁਹਾਡੀ ਖੇਤੀ ਵਿੱਚ ਕੀ ਮਦਦ ਕਰ ਸਕਦਾ ਹਾਂ?",
        "chat_welcome_sub": "ਪੰਜਾਬੀ (ਗੁਰਮੁਖੀ), ਹਿੰਦੀ ਜਾਂ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਕੋਈ ਵੀ ਸਵਾਲ ਪੁੱਛੋ।",
        "chat_suggested_heading": "ਸ਼ੁਰੂਆਤ ਲਈ ਸੁਝਾਏ ਗਏ ਸਵਾਲ",
        "chat_input_placeholder": "ਆਪਣਾ ਖੇਤੀ ਸਵਾਲ ਇੱਥੇ ਲਿਖੋ (ਜਿਵੇਂ ਕਿ 'ਕਣਕ ਵਿੱਚ ਪੀਲੀ ਕੁੰਗੀ ਦਾ ਕੀ ਇਲਾਜ ਹੈ?')...",
        "chat_setup_required_title": "AI ਸਹਾਇਕ ਲਈ API Key ਦੀ ਲੋੜ ਹੈ",
        "chat_setup_required_desc": "ਸਹੀ ਤੇ ਵਿਗਿਆਨਕ ਜਵਾਬ ਦੇਣ ਲਈ Google Gemini ਜਾਂ OpenAI ਦੀ API Key ਦਰਜ ਕਰੋ। ਵਿਗਿਆਨਕ ਭਰੋਸੇਯੋਗਤਾ ਬਣਾਏ ਰੱਖਣ ਲਈ ਕੋਈ ਨਕਲੀ ਜਵਾਬ ਨਹੀਂ ਦਿੱਤਾ ਜਾਂਦਾ।",

        # AI Disease Detection
        "disease_module_desc": "ਫਸਲਾਂ ਦੀਆਂ ਬਿਮਾਰੀਆਂ ਦੀ ਤੁਰੰਤ ਪਛਾਣ, ਲੱਛਣ ਅਤੇ ਇਲਾਜ ਲਈ ਪੱਤੇ ਦੀ ਫੋਟੋ ਅਪਲੋਡ ਕਰੋ।",
        "upload_leaf_title": "ਫਸਲ ਦੇ ਪੱਤੇ ਦੀ ਫੋਟੋ ਅਪਲੋਡ ਕਰੋ",
        "upload_leaf_sub": "ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਪੱਤਾ ਸਾਫ ਦਿਖਾਈ ਦੇਵੇ ਅਤੇ ਧੱਬੇ ਸਪੱਸ਼ਟ ਹੋਣ।",

        # Crop Recommendation Form
        "rec_title": "ਸਮਾਰਟ ਫਸਲ ਸਿਫਾਰਸ਼ ਪ੍ਰਣਾਲੀ",
        "rec_desc": "ਵਿਗਿਆਨਕ ਸਿਫਾਰਸ਼ ਲਈ ਆਪਣੀ ਮਿੱਟੀ ਦੇ ਤੱਤ ਅਤੇ ਮੌਸਮੀ ਜਾਣਕਾਰੀ ਹੇਠਾਂ ਭਰੋ।",
        "label_n": "ਨਾਈਟ੍ਰੋਜਨ (N)",
        "desc_n": "ਮਿੱਟੀ ਵਿੱਚ ਨਾਈਟ੍ਰੋਜਨ ਦੀ ਮਾਤਰਾ (ਕਿਲੋ/ਹੈਕਟੇਅਰ)",
        "label_p": "ਫਾਸਫੋਰਸ (P)",
        "desc_p": "ਮਿੱਟੀ ਵਿੱਚ ਫਾਸਫੋਰਸ ਦੀ ਮਾਤਰਾ (ਕਿਲੋ/ਹੈਕਟੇਅਰ)",
        "label_k": "ਪੋਟਾਸ਼ੀਅਮ (K)",
        "desc_k": "ਮਿੱਟੀ ਵਿੱਚ ਪੋਟਾਸ਼ ਦੀ ਮਾਤਰਾ (ਕਿਲੋ/ਹੈਕਟੇਅਰ)",
        "label_temp": "ਤਾਪਮਾਨ (°C)",
        "desc_temp": "ਔਸਤ ਤਾਪਮਾਨ (ਸੈਲਸੀਅਸ)",
        "label_humidity": "ਨਮੀ ਦੀ ਮਾਤਰਾ (%)",
        "desc_humidity": "ਹਵਾ ਵਿੱਚ ਨਮੀ ਦਾ ਫੀਸਦੀ",
        "label_ph": "ਮਿੱਟੀ ਦਾ pH ਮੁੱਲ",
        "desc_ph": "ਮਿੱਟੀ ਦਾ ਤੇਜ਼ਾਬੀ ਜਾਂ ਖਾਰਾਪਣ (0 ਤੋਂ 14)",
        "label_rainfall": "ਬਾਰਿਸ਼ (ਮਿਲੀਮੀਟਰ)",
        "desc_rainfall": "ਸਾਲਾਨਾ / ਮੌਸਮੀ ਬਾਰਿਸ਼ (ਮਿਮੀ ਵਿੱਚ)",
        "sample_preset_label": "ਨਮੂਨਾ ਖੇਤਰ ਚੁਣੋ (ਜਾਂਚ ਲਈ)",
        "sample_preset_none": "-- ਇੱਕ ਨਮੂਨਾ ਚੁਣੋ --",
        "sample_preset_punjab_wheat_rice": "ਕੇਂਦਰੀ ਪੰਜਾਬ (ਝੋਨਾ / ਵੱਧ ਪਾਣੀ)",
        "sample_preset_southwest_cotton": "ਮਾਲਵਾ ਪੱਟੀ (ਨਰਮਾ-ਕਪਾਹ / ਉੱਚ ਖਾਦ ਤੱਤ)",
        "sample_preset_submountain_maize": "ਕੰਢੀ ਇਲਾਕਾ (ਮੱਕੀ / ਦਰਮਿਆਨੀ ਬਾਰਿਸ਼)",
        "sample_preset_semiarid_pulses": "ਖੁਸ਼ਕ ਇਲਾਕਾ (ਦਾਲਾਂ / ਘੱਟ ਪਾਣੀ ਤੇ ਖਾਦ)",
        "btn_predict": "ਮਿੱਟੀ ਪਰਖੋ ਅਤੇ ਫਸਲ ਦੀ ਸਿਫਾਰਸ਼ ਲਵੋ",
        "btn_reset": "ਫਾਰਮ ਦੁਬਾਰਾ ਭਰੋ",
        "model_selector_label": "ਮਸ਼ੀਨ ਲਰਨਿੰਗ ਮਾਡਲ ਚੁਣੋ",
        "model_best_auto": "ਸਭ ਤੋਂ ਵਧੀਆ ਮਾਡਲ (ਉੱਚਤਮ F1 ਸਕੋਰ)",
        "model_rf": "ਰੈਂਡਮ ਫੌਰੈਸਟ (Random Forest)",
        "model_xgb": "XGBoost ਮਾਡਲ",
        "model_dt": "ਡਿਸੀਜ਼ਨ ਟ੍ਰੀ (Decision Tree)",

        # Recommendation Results
        "results_heading": "ਖੇਤੀ ਸਿਫਾਰਸ਼ ਨਤੀਜੇ",
        "recommended_crop_label": "ਮੁੱਖ ਸਿਫਾਰਸ਼ ਕੀਤੀ ਫਸਲ",
        "model_used_label": "ਵਰਤਿਆ ਗਿਆ ਮਾਡਲ",
        "model_confidence_label": "ਮਾਡਲ ਭਰੋਸੇਯੋਗਤਾ (Confidence)",
        "confidence_disclaimer": "ਧਿਆਨ ਦਿਓ: ਮਾਡਲ ਭਰੋਸੇਯੋਗਤਾ ਅੰਕੜਿਆਂ 'ਤੇ ਅਧਾਰਿਤ ਹੈ। ਅਸਲ ਝਾੜ ਖੇਤ ਦੇ ਨਿਕਾਸ, ਬੀਜ ਦੀ ਗੁਣਵੱਤਾ ਅਤੇ ਸਹੀ ਸਾਂਭ-ਸੰਭਾਲ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ।",
        "why_recommended_title": "ਇਹ ਫਸਲ ਕਿਉਂ ਢੁਕਵੀਂ ਹੈ?",
        "alternative_crops_title": "ਹੋਰ ਬਦਲਵੀਆਂ ਫਸਲਾਂ",
        "input_summary_title": "ਭਰੇ ਗਏ ਅੰਕੜਿਆਂ ਦਾ ਵੇਰਵਾ",
        "btn_download_pdf": "ਪੀਡੀਐਫ (PDF) ਰਿਪੋਰਟ ਡਾਊਨਲੋਡ ਕਰੋ",
        "btn_save_success": "ਰਿਕਾਰਡ ਤੁਹਾਡੇ ਡੇਟਾਬੇਸ ਵਿੱਚ ਸਫਲਤਾਪੂਰਵਕ ਦਰਜ ਕਰ ਲਿਆ ਗਿਆ ਹੈ!",

        # Soil Analysis
        "soil_title": "ਮਿੱਟੀ ਦੀ ਸਿਹਤ ਅਤੇ ਤੱਤਾਂ ਦੀ ਪਰਖ",
        "soil_desc": "ਭਾਰਤੀ ਖੇਤੀ ਖੋਜ ਕੌਂਸਲ (ICAR) ਦੇ ਪੈਮਾਨਿਆਂ ਅਨੁਸਾਰ ਆਪਣੀ ਮਿੱਟੀ ਦੇ NPK ਅਤੇ pH ਦੀ ਸਥਿਤੀ ਦੇਖੋ।",
        "soil_status_low": "ਘੱਟ / ਕਮੀ (Low)",
        "soil_status_medium": "ਦਰਮਿਆਨਾ / ਸਹੀ (Medium)",
        "soil_status_high": "ਵੱਧ / ਬਹੁਤਾਤ (High)",
        "soil_radar_title": "ਤੱਤਾਂ ਦਾ ਸੰਤੁਲਨ ਚਾਰਟ",
        "soil_ph_status_title": "ਮਿੱਟੀ ਦੀ pH ਸਥਿਤੀ",
        "soil_action_items": "ਮਿੱਟੀ ਸੁਧਾਰ ਲਈ ਮੁੱਖ ਸੁਝਾਅ",
        "soil_disclaimer": "ਖੇਤੀਬਾੜੀ ਸਲਾਹ: ਇਹ ਡਿਜੀਟਲ ਪਰਖ ਆਮ ਸੇਧ ਲਈ ਹੈ। ਵੱਡੇ ਪੱਧਰ 'ਤੇ ਖਾਦ ਪਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰਮਾਣਿਤ ਲੈਬਾਰਟਰੀ ਤੋਂ ਮਿੱਟੀ ਜ਼ਰੂਰ ਪਰਖਵਾਓ।",

        # Fertilizer Advisor
        "fert_title": "ਖਾਦ ਸਲਾਹਕਾਰ ਅਤੇ ਜ਼ਰੂਰਤ ਕੈਲਕੁਲੇਟਰ",
        "fert_desc": "ਫਸਲ ਮੁਤਾਬਕ ਖੁਰਾਕੀ ਤੱਤਾਂ ਦੀ ਘਾਟ ਕੱਢੋ ਅਤੇ ਯੂਰੀਆ, ਡੀਏਪੀ ਅਤੇ ਪੋਟਾਸ਼ ਦੀ ਸਹੀ ਵੰਡ ਜਾਣੋ।",
        "fert_select_crop": "ਖਾਦ ਯੋਜਨਾ ਲਈ ਫਸਲ ਚੁਣੋ",
        "fert_gap_title": "ਤੱਤਾਂ ਦੀ ਘਾਟ ਦਾ ਵੇਰਵਾ (ਲੋੜ ਬਨਾਮ ਮੌਜੂਦਾ)",
        "fert_dosage_title": "ਸਿਫਾਰਸ਼ ਕੀਤੀ ਖਾਦ ਮਾਤਰਾ",
        "fert_split_application": "ਖਾਦ ਪਾਉਣ ਦਾ ਸਹੀ ਸਮਾਂ ਅਤੇ ਤਰੀਕਾ",
        "fert_disclaimer": "ਖਾਦ ਦੀ ਮਾਤਰਾ ਆਮ ਮਾਪਦੰਡਾਂ 'ਤੇ ਅਧਾਰਿਤ ਹੈ। ਪੰਜਾਬ ਐਗਰੀਕਲਚਰਲ ਯੂਨੀਵਰਸਿਟੀ (PAU) ਲੁਧਿਆਣਾ ਦੀਆਂ ਸਿਫਾਰਸ਼ਾਂ ਅਨੁਸਾਰ ਹੀ ਵਰਤੋਂ ਕਰੋ।",

        # Weather Insights
        "weather_title": "ਮੌਸਮ ਵਿਸ਼ਲੇਸ਼ਣ ਅਤੇ ਖੇਤੀ ਸੁਝਾਅ",
        "weather_desc": "ਤਾਜ਼ਾ ਮੌਸਮ ਜਾਣੋ ਜਾਂ ਪੰਜਾਬ ਦੇ ਪ੍ਰਮੁੱਖ ਖੇਤਰਾਂ ਦੀ ਸਥਿਤੀ ਅਨੁਸਾਰ ਖੇਤੀ ਕੰਮਾਂ ਦੀ ਵਿਉਂਤਬੰਦੀ ਕਰੋ।",
        "weather_mode": "ਮੌਸਮ ਡੇਟਾ ਦਾ ਸਰੋਤ",
        "weather_mode_manual": "ਆਪਣੇ ਆਪ ਭਰੋ / ਖੇਤਰੀ ਨਮੂਨਾ",
        "weather_mode_api": "ਤਾਜ਼ਾ OpenWeatherMap API",
        "weather_city_select": "ਪੰਜਾਬ ਦਾ ਖੇਤਰ ਚੁਣੋ",
        "weather_temp": "ਤਾਪਮਾਨ",
        "weather_humidity": "ਨਮੀ",
        "weather_rain": "ਬਾਰਿਸ਼ / ਅੰਦਾਜ਼ਾ",
        "weather_advisory": "ਖੇਤੀਬਾੜੀ ਕੰਮਾਂ ਲਈ ਮੌਸਮੀ ਸਲਾਹ",

        # Crop Comparison
        "comp_title": "ਫਸਲਾਂ ਦੀ ਆਪਸੀ ਤੁਲਨਾ",
        "comp_desc": "ਸਿਫਾਰਸ਼ ਕੀਤੀ ਅਤੇ ਹੋਰ ਫਸਲਾਂ ਵਿਚਕਾਰ ਪਾਣੀ, ਖਾਦ ਅਤੇ ਮੁਨਾਫੇ ਦੀ ਤੁਲਨਾ ਕਰੋ।",
        "comp_select_crops": "ਤੁਲਨਾ ਲਈ ਫਸਲਾਂ ਚੁਣੋ (2 ਤੋਂ 4 ਫਸਲਾਂ)",
        "comp_table_header": "ਵਿਸਥਾਰਪੂਰਵਕ ਤੁਲਨਾ ਸਾਰਣੀ",

        # Prediction History
        "hist_title": "ਪਿਛਲਾ ਰਿਕਾਰਡ ਅਤੇ ਹਿਸਟਰੀ",
        "hist_desc": "ਸਥਾਨਕ SQLite ਡੇਟਾਬੇਸ ਵਿੱਚ ਸੰਭਾਲੇ ਗਏ ਸਾਰੇ ਰਿਕਾਰਡ ਦੇਖੋ, ਖੋਜੋ ਅਤੇ CSV ਫਾਈਲ ਵਿੱਚ ਸੇਵ ਕਰੋ।",
        "hist_search_placeholder": "ਫਸਲ ਜਾਂ ਮਾਡਲ ਦੇ ਨਾਮ ਨਾਲ ਖੋਜੋ...",
        "hist_btn_delete": "ਚੁਣਿਆ ਰਿਕਾਰਡ ਹਟਾਓ",
        "hist_btn_export_csv": "ਸਾਰਾ ਰਿਕਾਰਡ CSV ਵਿੱਚ ਡਾਊਨਲੋਡ ਕਰੋ",
        "hist_no_records": "ਅਜੇ ਕੋਈ ਪੁਰਾਣਾ ਰਿਕਾਰਡ ਨਹੀਂ ਹੈ।",

        # Model Performance
        "model_perf_title": "ਮਸ਼ੀਨ ਲਰਨਿੰਗ ਮਾਡਲਾਂ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ",
        "model_perf_desc": "ਅਸਲ 2,200 ਕਤਾਰਾਂ ਵਾਲੇ ਡੇਟਾਸੈਟ 'ਤੇ ਪਰਖੇ ਗਏ ਤਿੰਨਾਂ ਮਾਡਲਾਂ ਦੇ ਨਤੀਜੇ।",
        "model_btn_retrain": "ਡੇਟਾਸੈਟ ਤੋਂ ਮਾਡਲ ਦੁਬਾਰਾ ਤਿਆਰ ਕਰੋ",
        "model_retrain_success": "ਸਾਰੇ ਮਾਡਲ ਸਫਲਤਾਪੂਰਵਕ ਦੁਬਾਰਾ ਤਿਆਰ ਹੋ ਗਏ ਹਨ!",
    }
}

def t(key: str, lang: str = "en") -> str:
    """Return translation for a key given the language code ('en', 'hi', 'pa').
    Falls back to English if the key is missing.
    """
    if lang not in TRANSLATIONS:
        lang = "en"
    return TRANSLATIONS[lang].get(key, TRANSLATIONS["en"].get(key, key))
