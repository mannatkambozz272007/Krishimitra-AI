"""app.py - Main entry point for KrishiMitra AI.
Intelligent Farming & Smart Crop Recommendation System with AI Assistant and Disease Detection.
"""
import streamlit as st
from pathlib import Path

from config import BASE_DIR, ASSETS_DIR
from database.db import init_db
from utils.translations import t, TRANSLATIONS

# Page Configuration
st.set_page_config(
    page_title="KrishiMitra AI | Intelligent Farming Platform",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load Custom CSS Styling
css_path = ASSETS_DIR / "styles.css"
if css_path.exists():
    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Initialize SQLite database
init_db()

# Initialize Session State
if "lang" not in st.session_state:
    st.session_state["lang"] = "en"

# Language Selector in Top / Sidebar
LANG_OPTIONS = {
    "English": "en",
    "हिन्दी (Hindi)": "hi",
    "ਪੰਜਾਬੀ (Punjabi)": "pa",
}

# Sidebar Layout
with st.sidebar:
    st.markdown("""
    <div style="display:flex; align-items:center; gap:12px; padding: 6px 0 16px 0;">
        <span style="font-size:2.4rem;">🌾</span>
        <div>
            <h2 style="margin:0; font-size:1.45rem; font-weight:800; color:#FFFFFF;">KrishiMitra AI</h2>
            <p style="margin:0; font-size:0.75rem; color:#E7EFE6;">Intelligent Farming Platform</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Language Switcher
    lang_labels = list(LANG_OPTIONS.keys())
    current_lang_code = st.session_state["lang"]
    current_lang_idx = [k for k, v in LANG_OPTIONS.items() if v == current_lang_code]
    default_idx = lang_labels.index(current_lang_idx[0]) if current_lang_idx else 0
    
    selected_lang_label = st.selectbox(
        t("select_language", current_lang_code),
        lang_labels,
        index=default_idx
    )
    st.session_state["lang"] = LANG_OPTIONS[selected_lang_label]
    lang = st.session_state["lang"]
    
    st.markdown("---")
    st.markdown(f"### {t('sidebar_heading', lang)}")
    
    # Navigation items strictly ordered per specifications:
    # 1. Dashboard
    # 2. Crop Recommendation
    # 3. Soil Analysis
    # 4. Fertilizer Advisor
    # 5. Weather Insights
    # 6. Crop Comparison
    # 7. AI Farming Assistant
    # 8. AI Disease Detection
    # 9. Prediction History
    NAV_ITEMS = [
        t("nav_dashboard", lang),
        t("nav_crop_recommendation", lang),
        t("nav_soil_analysis", lang),
        t("nav_fertilizer_advisor", lang),
        t("nav_weather_insights", lang),
        t("nav_crop_comparison", lang),
        t("nav_ai_assistant", lang),
        t("nav_disease_detection", lang),
        t("nav_prediction_history", lang),
    ]
    
    # Handle programmatic navigation (from quick action buttons)
    if "nav_selection" not in st.session_state or st.session_state["nav_selection"] not in NAV_ITEMS:
        st.session_state["nav_selection"] = NAV_ITEMS[0]
        
    current_index = NAV_ITEMS.index(st.session_state["nav_selection"])
    
    selected_nav = st.radio(
        "Navigation",
        NAV_ITEMS,
        index=current_index,
        label_visibility="collapsed"
    )
    st.session_state["nav_selection"] = selected_nav
    
    st.markdown("---")
    st.markdown(f"""
    <div style="font-size:0.78rem; color:#E7EFE6; padding: 6px 0;">
        <b>{t('current_system_status', lang)}</b><br/>
        🎯 Region: Punjab Agro-Zones<br/>
        🧠 ML Models: RF (99.5%), XGB, DT<br/>
        🍃 Vision CNN: MobileNetV2 (38 Classes)<br/>
        🤖 AI Chatbot: Active
    </div>
    """, unsafe_allow_html=True)

# Top Bar Header
top_col1, top_col2 = st.columns([3, 1])
with top_col1:
    st.markdown(f"""
    <div style="display:flex; align-items:center; gap:8px;">
        <span style="font-size:1.15rem; color:#174C35; font-weight:800;">🌱 KrishiMitra AI</span>
        <span style="color:#5A6D63;">/</span>
        <span style="color:#5A6D63; font-size:0.95rem; font-weight:600;">{selected_nav}</span>
    </div>
    """, unsafe_allow_html=True)

with top_col2:
    st.markdown("""
    <div style="text-align:right; font-size:0.85rem; color:#174C35;">
        👤 <b>Punjab Agro Advisory Node</b> &nbsp;|&nbsp; 🟢 Active
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br/>", unsafe_allow_html=True)

# Route to active module
if selected_nav in [t("nav_dashboard", lang), "Dashboard", "nav_dashboard", "Overview", "nav_overview"]:
    from modules.overview import render_overview_module
    render_overview_module(lang=lang)

elif selected_nav in [t("nav_crop_recommendation", lang), "Crop Recommendation", "nav_crop_recommendation"]:
    from modules.recommendation import render_recommendation_module
    render_recommendation_module(lang=lang)

elif selected_nav in [t("nav_soil_analysis", lang), "Soil Analysis", "nav_soil_analysis"]:
    from modules.soil_analysis import render_soil_analysis_module
    last_inputs = st.session_state.get("last_prediction", {}).get("inputs", None)
    render_soil_analysis_module(lang=lang, default_inputs=last_inputs)

elif selected_nav in [t("nav_fertilizer_advisor", lang), "Fertilizer Advisor", "nav_fertilizer_advisor"]:
    from modules.fertilizer_advisor import render_fertilizer_advisor_module
    last_pred = st.session_state.get("last_prediction", {})
    last_crop = last_pred.get("recommended_crop", "rice")
    last_inputs = last_pred.get("inputs", None)
    render_fertilizer_advisor_module(lang=lang, default_crop=last_crop, default_inputs=last_inputs)

elif selected_nav in [t("nav_weather_insights", lang), "Weather Insights", "nav_weather_insights"]:
    from modules.weather import render_weather_module
    render_weather_module(lang=lang)

elif selected_nav in [t("nav_crop_comparison", lang), "Crop Comparison", "nav_crop_comparison"]:
    from modules.crop_comparison import render_crop_comparison_module
    last_pred = st.session_state.get("last_prediction", {})
    recommended = last_pred.get("recommended_crop", "rice")
    alts = [a["crop"] for a in last_pred.get("alternatives", [])]
    comp_defaults = [recommended] + alts
    render_crop_comparison_module(lang=lang, default_crops=comp_defaults)

elif selected_nav in [t("nav_ai_assistant", lang), "AI Farming Assistant", "nav_ai_assistant", "AI Assistant"]:
    from modules.chatbot import render_chatbot_module
    render_chatbot_module(lang=lang)

elif selected_nav in [t("nav_disease_detection", lang), "AI Disease Detection", "nav_disease_detection", "Disease Detection"]:
    from modules.disease_detection import render_disease_detection_module
    render_disease_detection_module(lang=lang)

elif selected_nav in [t("nav_prediction_history", lang), "Prediction History", "nav_prediction_history"]:
    from modules.history import render_history_module
    render_history_module(lang=lang)

# Footer
st.markdown("""
<div class="km-footer">
    <b>KrishiMitra AI</b> &bull; Intelligent Farming Platform &bull; Smart Crop Recommendation, AI Chatbot & Disease Detection<br/>
    Built for Farmers, Agricultural Students, Researchers, and Extension Advisors &bull; Punjab, India<br/>
    &copy; 2026 KrishiMitra AI. All rights reserved.
</div>
""", unsafe_allow_html=True)
