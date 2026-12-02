"""modules/fertilizer_advisor.py - Scientific fertilizer recommendations, nutrient gap analysis, and split scheduling.
"""
import streamlit as st
import plotly.graph_objects as go
from typing import Dict, Any
from ml.predict import get_crop_info
from utils.translations import t

def calculate_fertilizer_requirements(crop_name: str, n_soil: float, p_soil: float, k_soil: float, ph_soil: float) -> Dict[str, Any]:
    """Calculate nutrient deficit and estimate commercial fertilizer dosage
    based on Punjab Agricultural University (PAU) and ICAR agronomic principles.
    Commercial Fertilizer nutrient contents:
      - Urea: 46% N
      - DAP (Diammonium Phosphate): 18% N, 46% P2O5
      - MOP (Muriate of Potash): 60% K2O
      - SSP (Single Super Phosphate): 16% P2O5
    """
    crop_info_dict = get_crop_info()
    crop_data = crop_info_dict.get(crop_name.lower(), {})
    
    target_n = crop_data.get("optimal_n", 80)
    target_p = crop_data.get("optimal_p", 40)
    target_k = crop_data.get("optimal_k", 40)
    
    # Calculate deficits (positive means soil is deficient; 0 means adequate)
    gap_n = max(0.0, target_n - n_soil)
    gap_p = max(0.0, target_p - p_soil)
    gap_k = max(0.0, target_k - k_soil)
    
    # Fertilizer calculations
    # Option 1: DAP for P + Urea for remaining N + MOP for K
    dap_needed = (gap_p / 0.46) if gap_p > 0 else 0.0
    n_from_dap = dap_needed * 0.18
    remaining_n_needed = max(0.0, gap_n - n_from_dap)
    urea_needed = (remaining_n_needed / 0.46) if remaining_n_needed > 0 else 0.0
    mop_needed = (gap_k / 0.60) if gap_k > 0 else 0.0
    
    # Option 2: SSP for P (if preferred for alkaline soils with sulfur need)
    ssp_needed = (gap_p / 0.16) if gap_p > 0 else 0.0
    urea_with_ssp = (gap_n / 0.46) if gap_n > 0 else 0.0
    
    return {
        "crop_name": crop_name,
        "target_n": target_n,
        "target_p": target_p,
        "target_k": target_k,
        "soil_n": n_soil,
        "soil_p": p_soil,
        "soil_k": k_soil,
        "gap_n": round(gap_n, 1),
        "gap_p": round(gap_p, 1),
        "gap_k": round(gap_k, 1),
        "dap_kg_ha": round(dap_needed, 1),
        "urea_kg_ha": round(urea_needed, 1),
        "mop_kg_ha": round(mop_needed, 1),
        "ssp_kg_ha": round(ssp_needed, 1),
        "urea_with_ssp_kg_ha": round(urea_with_ssp, 1),
        "crop_guidance": crop_data.get("fertilizer_guidance", "Apply balanced fertilizers.")
    }

def render_fertilizer_advisor_module(lang: str = "en", default_crop: str = "rice", default_inputs: Dict[str, float] = None):
    """Render the Fertilizer Advisor UI view."""
    st.markdown(f"## {t('fert_title', lang)}")
    st.markdown(f"*{t('fert_desc', lang)}*")
    st.markdown("---")
    
    crop_info_dict = get_crop_info()
    crop_list = sorted([k.title() for k in crop_info_dict.keys()])
    
    # Select crop and parameters
    col_c, col_n, col_p, col_k = st.columns(4)
    
    default_crop_title = default_crop.title()
    idx = crop_list.index(default_crop_title) if default_crop_title in crop_list else 0
    
    if default_inputs is None:
        default_inputs = {"N": 60.0, "P": 35.0, "K": 35.0, "ph": 7.0}
        
    with col_c:
        selected_crop = st.selectbox(t("fert_select_crop", lang), crop_list, index=idx)
    with col_n:
        curr_n = st.number_input(f"Soil {t('label_n', lang)}", value=float(default_inputs.get("N", 60.0)), step=1.0)
    with col_p:
        curr_p = st.number_input(f"Soil {t('label_p', lang)}", value=float(default_inputs.get("P", 35.0)), step=1.0)
    with col_k:
        curr_k = st.number_input(f"Soil {t('label_k', lang)}", value=float(default_inputs.get("K", 35.0)), step=1.0)

    # Compute requirements
    res = calculate_fertilizer_requirements(selected_crop.lower(), curr_n, curr_p, curr_k, default_inputs.get("ph", 7.0))
    
    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown(f"### {t('fert_gap_title', lang)}")
    
    # Comparison chart: Target vs Soil
    fig = go.Figure()
    fig.add_trace(go.Bar(
        name="Target Crop Requirement",
        x=["Nitrogen (N)", "Phosphorus (P2O5)", "Potassium (K2O)"],
        y=[res["target_n"], res["target_p"], res["target_k"]],
        marker_color="#174C35"
    ))
    fig.add_trace(go.Bar(
        name="Current Available Soil Level",
        x=["Nitrogen (N)", "Phosphorus (P2O5)", "Potassium (K2O)"],
        y=[res["soil_n"], res["soil_p"], res["soil_k"]],
        marker_color="#4F8A5B"
    ))
    fig.add_trace(go.Bar(
        name="Calculated Deficit / Gap",
        x=["Nitrogen (N)", "Phosphorus (P2O5)", "Potassium (K2O)"],
        y=[res["gap_n"], res["gap_p"], res["gap_k"]],
        marker_color="#D5A84B"
    ))
    fig.update_layout(
        barmode="group",
        height=320,
        margin=dict(l=20, r=20, t=20, b=20),
        yaxis_title="kg / hectare",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Recommended Commercial Fertilizer Quantities
    st.markdown(f"### {t('fert_dosage_title', lang)}")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">Urea (46% N)</span>
            <span class="km-stat-value">{res['urea_kg_ha']} <font size="3">kg/ha</font></span>
            <span class="km-stat-desc">Supplies calculated net nitrogen deficit after DAP contribution.</span>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">DAP (18:46:0)</span>
            <span class="km-stat-value">{res['dap_kg_ha']} <font size="3">kg/ha</font></span>
            <span class="km-stat-desc">Fulfills primary phosphorus deficit plus starter nitrogen.</span>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">MOP (60% K2O)</span>
            <span class="km-stat-value">{res['mop_kg_ha']} <font size="3">kg/ha</font></span>
            <span class="km-stat-desc">Supplies potash for grain filling, disease resistance, and stem strength.</span>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<br/>", unsafe_allow_html=True)
    
    # Split application advice
    st.markdown(f"### {t('fert_split_application', lang)}")
    st.markdown(f"""
    <div class="km-card">
        <h4 style="margin-top:0;">Crop-Specific Best Practice for {selected_crop}:</h4>
        <p><b>{res['crop_guidance']}</b></p>
        <hr style="margin:12px 0; border:0; border-top:1px solid #E7EFE6;"/>
        <h4>General Agronomic Rules:</h4>
        <ul>
            <li><b>Basal Placement:</b> Apply all Phosphatic (DAP/SSP) and Potassic (MOP) fertilizers and 1/3 Nitrogen at time of sowing/transplanting 5 cm below seed depth.</li>
            <li><b>Vegetative Stage Split:</b> Top-dress 1/3 Urea at early vegetative / active tillering stage, preferably before irrigation.</li>
            <li><b>Reproductive Stage Split:</b> Apply the final 1/3 Urea at panicle initiation / flowering stage. Avoid excess late nitrogen to prevent sheath blight and lodging.</li>
            <li><b>Micronutrient Note:</b> In Punjab soils with intensive wheat-paddy rotation, apply 25 kg/ha Zinc Sulphate (21%) every 2-3 years.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Disclaimer
    st.markdown(f"""
    <div class="km-alert-warning">
        <b>{t('fert_disclaimer', lang)}</b>
    </div>
    """, unsafe_allow_html=True)
