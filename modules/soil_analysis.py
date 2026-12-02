"""modules/soil_analysis.py - Soil macronutrient diagnostics, pH classification, and radar/bar charts.
"""
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from typing import Dict, Any, Tuple
from config import SOIL_NUTRIENT_RANGES, THEME
from utils.translations import t

def evaluate_nutrient_level(param: str, value: float) -> Tuple[str, str, str]:
    """Evaluate nutrient value against ICAR reference ranges.
    Returns:
        (status_key, badge_color, advice)
    """
    ranges = SOIL_NUTRIENT_RANGES.get(param, {})
    low_max = ranges.get("low", (0, 50))[1]
    med_max = ranges.get("medium", (50, 100))[1]
    
    if value < low_max:
        return (
            "soil_status_low",
            "#D9534F",
            f"{param} is below the critical threshold. Supplemental fertilization or organic enrichment required."
        )
    elif value <= med_max:
        return (
            "soil_status_medium",
            "#4F8A5B",
            f"{param} is in the optimum agronomic range for standard field crops."
        )
    else:
        return (
            "soil_status_high",
            "#D5A84B",
            f"{param} is in luxury/excess. Reduce fertilizer input to avoid leaching, toxicity, and unnecessary costs."
        )

def evaluate_ph_level(ph: float) -> Tuple[str, str, str]:
    """Evaluate soil pH and classify acidity/alkalinity."""
    if ph < 5.5:
        return (
            "Strongly Acidic",
            "#D9534F",
            "High acidity restricts Phosphorus, Calcium, and Magnesium uptake. Agricultural lime (CaCO3) application is recommended."
        )
    elif ph <= 6.5:
        return (
            "Moderately Acidic",
            "#F0AD4E",
            "Slightly acidic. Well-suited for pulses, tea, and potatoes. Monitor micronutrient availability."
        )
    elif ph <= 7.5:
        return (
            "Neutral / Ideal",
            "#4F8A5B",
            "Ideal soil reaction for most cereals, pulses, and commercial crops. Maximum nutrient availability index."
        )
    elif ph <= 8.5:
        return (
            "Moderately Alkaline",
            "#F0AD4E",
            "Alkaline tendencies common in semi-arid Punjab tracts. Risk of Zinc and Iron chlorosis. Apply Gypsum if ESP is elevated."
        )
    else:
        return (
            "Strongly Alkaline / Saline",
            "#D9534F",
            "Severe sodicity/salinity. Micronutrient lockup. Incorporate Gypsum, green manuring (Dhaincha), and ensure proper flushing drainage."
        )

def render_soil_analysis_module(lang: str = "en", default_inputs: Dict[str, float] = None):
    """Render the Soil Analysis UI view."""
    st.markdown(f"## {t('soil_title', lang)}")
    st.markdown(f"*{t('soil_desc', lang)}*")
    st.markdown("---")
    
    # Input section (pre-populated if coming from crop recommendation)
    if default_inputs is None:
        default_inputs = {"N": 65.0, "P": 45.0, "K": 50.0, "ph": 6.8}
        
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        n_val = st.number_input(f"{t('label_n', lang)} (kg/ha)", min_value=0.0, max_value=200.0, value=float(default_inputs.get("N", 65.0)), step=1.0)
    with c2:
        p_val = st.number_input(f"{t('label_p', lang)} (kg/ha)", min_value=0.0, max_value=200.0, value=float(default_inputs.get("P", 45.0)), step=1.0)
    with c3:
        k_val = st.number_input(f"{t('label_k', lang)} (kg/ha)", min_value=0.0, max_value=250.0, value=float(default_inputs.get("K", 50.0)), step=1.0)
    with c4:
        ph_val = st.number_input(f"{t('label_ph', lang)}", min_value=3.5, max_value=11.0, value=float(default_inputs.get("ph", 6.8)), step=0.1)

    # Status Cards
    st.markdown("<br/>", unsafe_allow_html=True)
    col_n, col_p, col_k, col_ph = st.columns(4)
    
    n_status, n_col, n_adv = evaluate_nutrient_level("N", n_val)
    p_status, p_col, p_adv = evaluate_nutrient_level("P", p_val)
    k_status, k_col, k_adv = evaluate_nutrient_level("K", k_val)
    ph_status, ph_col, ph_adv = evaluate_ph_level(ph_val)
    
    with col_n:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">Nitrogen (N)</span>
            <span class="km-stat-value">{n_val} <font size="3">kg/ha</font></span>
            <span class="km-badge" style="background:{n_col}22; color:{n_col}; border:1px solid {n_col}; margin-top:8px;">
                {t(n_status, lang)}
            </span>
        </div>
        """, unsafe_allow_html=True)

    with col_p:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">Phosphorus (P)</span>
            <span class="km-stat-value">{p_val} <font size="3">kg/ha</font></span>
            <span class="km-badge" style="background:{p_col}22; color:{p_col}; border:1px solid {p_col}; margin-top:8px;">
                {t(p_status, lang)}
            </span>
        </div>
        """, unsafe_allow_html=True)

    with col_k:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">Potassium (K)</span>
            <span class="km-stat-value">{k_val} <font size="3">kg/ha</font></span>
            <span class="km-badge" style="background:{k_col}22; color:{k_col}; border:1px solid {k_col}; margin-top:8px;">
                {t(k_status, lang)}
            </span>
        </div>
        """, unsafe_allow_html=True)

    with col_ph:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">Soil pH Reaction</span>
            <span class="km-stat-value">{ph_val}</span>
            <span class="km-badge" style="background:{ph_col}22; color:{ph_col}; border:1px solid {ph_col}; margin-top:8px;">
                {ph_status}
            </span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br/>", unsafe_allow_html=True)
    
    # Visualizations: Radar Chart & Benchmark Bar Chart
    chart_col1, chart_col2 = st.columns(2)
    
    with chart_col1:
        st.markdown(f"#### {t('soil_radar_title', lang)}")
        # Normalize NPK on 0-100 scale for radar visualization
        categories = ['Nitrogen (N)', 'Phosphorus (P)', 'Potassium (K)']
        # Typical ICAR targets are roughly N:75, P:45, K:60
        r_current = [min(n_val, 150) / 1.5, min(p_val, 100), min(k_val, 120) / 1.2]
        r_optimal = [50, 45, 50]
        
        fig_radar = go.Figure()
        fig_radar.add_trace(go.Scatterpolar(
            r=r_current + [r_current[0]],
            theta=categories + [categories[0]],
            fill='toself',
            name='Current Soil Level',
            line_color='#174C35',
            fillcolor='rgba(79, 138, 91, 0.35)'
        ))
        fig_radar.add_trace(go.Scatterpolar(
            r=r_optimal + [r_optimal[0]],
            theta=categories + [categories[0]],
            name='ICAR Benchmark Mean',
            line_color='#D5A84B',
            line_dash='dash'
        ))
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 100])
            ),
            showlegend=True,
            margin=dict(l=30, r=30, t=20, b=20),
            height=320,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig_radar, use_container_width=True)

    with chart_col2:
        st.markdown("#### Soil Nutrient vs Standard Thresholds")
        df_bars = {
            "Nutrient": ["Nitrogen", "Phosphorus", "Potassium"],
            "Current Value": [n_val, p_val, k_val],
            "ICAR Low Threshold": [50, 30, 35],
            "ICAR Optimum Ceiling": [100, 60, 80]
        }
        fig_bar = go.Figure()
        fig_bar.add_trace(go.Bar(
            name='Current Test Value',
            x=df_bars["Nutrient"],
            y=df_bars["Current Value"],
            marker_color=['#174C35' if v >= 50 else '#D9534F' for v in [n_val, p_val, k_val]]
        ))
        fig_bar.add_trace(go.Bar(
            name='Optimum Ceiling',
            x=df_bars["Nutrient"],
            y=df_bars["ICAR Optimum Ceiling"],
            marker_color='#E7EFE6'
        ))
        fig_bar.update_layout(
            barmode='group',
            margin=dict(l=20, r=20, t=20, b=20),
            height=320,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            yaxis_title="kg / hectare",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    # Soil Health Action Items
    st.markdown(f"#### {t('soil_action_items', lang)}")
    action_items = []
    if "low" in n_status:
        action_items.append("• **Nitrogen Deficit:** Plan organic manure incorporation (FYM @ 10 tons/ha) and green manuring before crop sowing.")
    if "low" in p_status:
        action_items.append("• **Phosphorus Deficit:** Apply Single Super Phosphate (SSP) or DAP as basal band placement. Ensure proper mycorrhiza inoculation.")
    if "low" in k_status:
        action_items.append("• **Potassium Deficit:** Supplement with Muriate of Potash (MOP) to improve plant disease resistance and drought tolerance.")
    if "high" in n_status:
        action_items.append("• **Nitrogen Excess:** Avoid unnecessary urea application. High nitrate levels promote lodging and vegetative pest infestation.")
    if ph_val > 8.0:
        action_items.append("• **Alkalinity Mitigation:** Incorporate agricultural gypsum according to soil gypsum requirement (GR) tests and apply Zinc Sulphate (21%) @ 25 kg/ha.")
    elif ph_val < 6.0:
        action_items.append("• **Acidity Correction:** Broadcast agricultural slaked lime or dolomite limestone to restore neutral pH.")
        
    if not action_items:
        action_items.append("• **All Primary Macronutrients in Balance:** Soil condition is in healthy equilibrium. Maintain regular crop rotation with legumes.")

    for item in action_items:
        st.markdown(item)

    # Agronomic Disclaimer
    st.markdown(f"""
    <div class="km-alert-info">
        <b>{t('soil_disclaimer', lang)}</b><br/>
        Primary N-P-K and pH provide a directional baseline, but complete soil health requires laboratory analysis of organic carbon (OC), electrical conductivity (EC), and secondary micronutrients (Zinc, Iron, Boron, Sulphur).
    </div>
    """, unsafe_allow_html=True)
