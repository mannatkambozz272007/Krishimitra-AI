"""modules/recommendation.py - Core ML Crop Recommendation module, interactive form, results view, and PDF export.
"""
import streamlit as st
import pandas as pd
from ml.predict import predict_crop, get_crop_info
from database.db import save_prediction
from modules.report_generator import generate_pdf_report
from utils.translations import t

# Sample presets for quick testing and demonstrations
PRESETS = {
    "none": {
        "N": 50.0, "P": 50.0, "K": 50.0,
        "temperature": 25.0, "humidity": 70.0, "ph": 6.5, "rainfall": 100.0
    },
    "punjab_paddy": {
        "N": 90.0, "P": 42.0, "K": 43.0,
        "temperature": 23.5, "humidity": 82.0, "ph": 6.6, "rainfall": 210.0
    },
    "malwa_cotton": {
        "N": 120.0, "P": 60.0, "K": 55.0,
        "temperature": 29.5, "humidity": 65.0, "ph": 7.4, "rainfall": 75.0
    },
    "kandi_maize": {
        "N": 80.0, "P": 45.0, "K": 40.0,
        "temperature": 24.0, "humidity": 62.0, "ph": 6.8, "rainfall": 95.0
    },
    "arid_chickpea": {
        "N": 25.0, "P": 60.0, "K": 40.0,
        "temperature": 19.5, "humidity": 52.0, "ph": 7.2, "rainfall": 45.0
    }
}

def render_recommendation_module(lang: str = "en"):
    """Render the Crop Recommendation form and results UI view."""
    st.markdown(f"## {t('rec_title', lang)}")
    st.markdown(f"*{t('rec_desc', lang)}*")
    st.markdown("---")
    
    # Preset selection for fast testing
    preset_choice = st.selectbox(
        t("sample_preset_label", lang),
        [
            t("sample_preset_none", lang),
            t("sample_preset_punjab_wheat_rice", lang),
            t("sample_preset_southwest_cotton", lang),
            t("sample_preset_submountain_maize", lang),
            t("sample_preset_semiarid_pulses", lang),
        ]
    )
    
    # Determine preset values
    selected_vals = PRESETS["none"]
    if preset_choice == t("sample_preset_punjab_wheat_rice", lang):
        selected_vals = PRESETS["punjab_paddy"]
    elif preset_choice == t("sample_preset_southwest_cotton", lang):
        selected_vals = PRESETS["malwa_cotton"]
    elif preset_choice == t("sample_preset_submountain_maize", lang):
        selected_vals = PRESETS["kandi_maize"]
    elif preset_choice == t("sample_preset_semiarid_pulses", lang):
        selected_vals = PRESETS["arid_chickpea"]

    # Model selector
    col_model, col_blank = st.columns([2, 1])
    with col_model:
        model_selection = st.selectbox(
            t("model_selector_label", lang),
            [
                ("best", t("model_best_auto", lang)),
                ("random_forest", t("model_rf", lang)),
                ("xgboost_model", t("model_xgb", lang)),
                ("decision_tree", t("model_dt", lang)),
            ],
            format_func=lambda x: x[1]
        )
        selected_model_key = model_selection[0]

    # Form with 7 agronomic inputs
    with st.form("crop_recommendation_form"):
        st.markdown("### Soil Macronutrients & Climatic Parameters")
        
        c1, c2, c3 = st.columns(3)
        with c1:
            n_val = st.number_input(
                f"{t('label_n', lang)} (kg/ha)",
                min_value=0.0, max_value=140.0,
                value=float(selected_vals["N"]),
                step=1.0,
                help=t("desc_n", lang)
            )
        with c2:
            p_val = st.number_input(
                f"{t('label_p', lang)} (kg/ha)",
                min_value=5.0, max_value=145.0,
                value=float(selected_vals["P"]),
                step=1.0,
                help=t("desc_p", lang)
            )
        with c3:
            k_val = st.number_input(
                f"{t('label_k', lang)} (kg/ha)",
                min_value=5.0, max_value=205.0,
                value=float(selected_vals["K"]),
                step=1.0,
                help=t("desc_k", lang)
            )
            
        c4, c5, c6, c7 = st.columns(4)
        with c4:
            temp_val = st.number_input(
                f"{t('label_temp', lang)}",
                min_value=8.0, max_value=45.0,
                value=float(selected_vals["temperature"]),
                step=0.5,
                help=t("desc_temp", lang)
            )
        with c5:
            humidity_val = st.number_input(
                f"{t('label_humidity', lang)}",
                min_value=14.0, max_value=100.0,
                value=float(selected_vals["humidity"]),
                step=1.0,
                help=t("desc_humidity", lang)
            )
        with c6:
            ph_val = st.number_input(
                f"{t('label_ph', lang)}",
                min_value=3.5, max_value=9.9,
                value=float(selected_vals["ph"]),
                step=0.1,
                help=t("desc_ph", lang)
            )
        with c7:
            rainfall_val = st.number_input(
                f"{t('label_rainfall', lang)}",
                min_value=20.0, max_value=300.0,
                value=float(selected_vals["rainfall"]),
                step=1.0,
                help=t("desc_rainfall", lang)
            )
            
        btn_submit = st.form_submit_button(t("btn_predict", lang), use_container_width=True)

    # Process prediction on submit
    if btn_submit:
        user_inputs = {
            "N": n_val,
            "P": p_val,
            "K": k_val,
            "temperature": temp_val,
            "humidity": humidity_val,
            "ph": ph_val,
            "rainfall": rainfall_val,
        }
        
        with st.spinner("Analyzing soil nutrients and running machine learning models..."):
            try:
                prediction_result = predict_crop(user_inputs, model_choice=selected_model_key)
                st.session_state["last_prediction"] = prediction_result
                
                # Persist to SQLite Database
                record_id = save_prediction(
                    n=n_val,
                    p=p_val,
                    k=k_val,
                    temperature=temp_val,
                    humidity=humidity_val,
                    ph=ph_val,
                    rainfall=rainfall_val,
                    recommended_crop=prediction_result["recommended_crop"],
                    model_name=prediction_result["model_name"],
                    confidence=prediction_result["confidence"],
                    alternatives=prediction_result["alternatives"],
                    soil_status_summary=f"N:{n_val}, P:{p_val}, K:{k_val}, pH:{ph_val}",
                    notes="User inquiry"
                )
                st.session_state["last_record_id"] = record_id
                st.success(t("btn_save_success", lang))
            except Exception as e:
                st.error(f"Inference error: {str(e)}")
                return

    # Render results if available in session state
    if "last_prediction" in st.session_state:
        pred = st.session_state["last_prediction"]
        crop_raw = pred["recommended_crop"]
        crop_title = crop_raw.title()
        crop_meta = pred.get("crop_metadata", {})
        
        # Multilingual crop names
        crop_hi = crop_meta.get("name_hi", crop_title)
        crop_pa = crop_meta.get("name_pa", crop_title)
        
        st.markdown("<br/>", unsafe_allow_html=True)
        st.markdown(f"## {t('results_heading', lang)}")
        
        # Primary Recommendation Card
        st.markdown(f"""
        <div class="km-rec-box">
            <span class="km-badge km-badge-green">{crop_meta.get('category', 'Agricultural Crop')}</span>
            <div class="km-rec-crop-name">
                🌾 {crop_title} 
                <span style="font-size:1.2rem; font-weight:500; color:#4F8A5B;">(ਪੰਜਾਬੀ: {crop_pa} | हिन्दी: {crop_hi})</span>
            </div>
            <div class="km-rec-conf">
                {t('model_confidence_label', lang)}: <b>{pred['confidence']}%</b> &nbsp;|&nbsp; {t('model_used_label', lang)}: <b>{pred['model_name']}</b>
            </div>
            <div style="font-size:0.85rem; color:#7D5C14; margin-top:8px;">
                ⚠️ <i>{t('confidence_disclaimer', lang)}</i>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Agronomic explanation and Alternative Crops
        col_exp, col_alt = st.columns([1.6, 1.2])
        
        with col_exp:
            st.markdown(f"### {t('why_recommended_title', lang)}")
            st.markdown(pred["explanation"])
            
            st.markdown("#### Agronomic Highlights:")
            st.markdown(f"• **Growing Season:** {crop_meta.get('season', 'Standard')}")
            st.markdown(f"• **Water Demand:** {crop_meta.get('water_requirement', 'Moderate')}")
            st.markdown(f"• **Crop Duration:** {crop_meta.get('growing_duration', '100-130 days')}")
            st.markdown(f"• **Key Benefit:** {crop_meta.get('advantages', 'Reliable cultivation.')}")

        with col_alt:
            st.markdown(f"### {t('alternative_crops_title', lang)}")
            alts = pred.get("alternatives", [])
            if alts:
                crop_info_dict = get_crop_info()
                for alt in alts:
                    alt_name = alt["crop"].title()
                    alt_conf = alt["confidence"]
                    alt_meta = crop_info_dict.get(alt["crop"].lower(), {})
                    st.markdown(f"""
                    <div class="km-card" style="margin-bottom:10px; padding:12px;">
                        <div style="display:flex; justify-content:space-between; align-items:center;">
                            <b style="font-size:1.05rem; color:#174C35;">🌱 {alt_name}</b>
                            <span class="km-badge km-badge-gold">{alt_conf}% Match</span>
                        </div>
                        <div style="font-size:0.8rem; color:#5A6D63; margin-top:4px;">
                            Category: {alt_meta.get('category', 'Crop')} | Season: {alt_meta.get('season', 'Kharif/Rabi')}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("No close secondary alternatives found; single clear dominant recommendation.")

        # Download Official Report Button
        st.markdown("<br/>", unsafe_allow_html=True)
        col_pdf, col_spacer = st.columns([2, 2])
        with col_pdf:
            pdf_bytes = generate_pdf_report(pred)
            st.download_button(
                label=f"📄 {t('btn_download_pdf', lang)}",
                data=pdf_bytes,
                file_name=f"KrishiMitra_Report_{crop_title}_{st.session_state.get('last_record_id', 'new')}.pdf",
                mime="application/pdf",
                use_container_width=True
            )
