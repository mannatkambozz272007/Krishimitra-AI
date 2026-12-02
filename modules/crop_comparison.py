"""modules/crop_comparison.py - Side-by-side multi-crop agronomic, nutritional, and financial comparison.
"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from ml.predict import get_crop_info
from utils.translations import t

def render_crop_comparison_module(lang: str = "en", default_crops: list = None):
    """Render the Crop Comparison UI view."""
    st.markdown(f"## {t('comp_title', lang)}")
    st.markdown(f"*{t('comp_desc', lang)}*")
    st.markdown("---")
    
    crop_info_dict = get_crop_info()
    available_crops = sorted([k.title() for k in crop_info_dict.keys()])
    
    # Defaults
    if not default_crops:
        default_crops = ["Rice", "Maize", "Cotton"]
    else:
        default_crops = [c.title() for c in default_crops if c.title() in available_crops]
        if len(default_crops) < 2:
            default_crops = ["Rice", "Maize", "Cotton"]
            
    selected_crops = st.multiselect(
        t("comp_select_crops", lang),
        available_crops,
        default=default_crops[:4]
    )
    
    if len(selected_crops) < 2:
        st.warning("Please select at least 2 crops to compare.")
        return
        
    # Build comparison data
    comp_records = []
    chart_n = []
    chart_p = []
    chart_k = []
    
    for c in selected_crops:
        data = crop_info_dict.get(c.lower(), {})
        opt_n = data.get("optimal_n", 50)
        opt_p = data.get("optimal_p", 40)
        opt_k = data.get("optimal_k", 40)
        
        chart_n.append(opt_n)
        chart_p.append(opt_p)
        chart_k.append(opt_k)
        
        comp_records.append({
            "Crop Name": c,
            "Category": data.get("category", "General"),
            "Optimal N (kg/ha)": opt_n,
            "Optimal P (kg/ha)": opt_p,
            "Optimal K (kg/ha)": opt_k,
            "Optimal pH Range": f"{data.get('optimal_ph_min', 6.0)} - {data.get('optimal_ph_max', 7.5)}",
            "Water Requirement": data.get("water_requirement", "Moderate"),
            "Growing Duration": data.get("growing_duration", "90-120 days"),
            "Season": data.get("season", "Kharif/Rabi"),
            "Key Advantages": data.get("advantages", "Established crop."),
            "Limitations / Risks": data.get("limitations", "Pest susceptibility.")
        })
        
    # Comparison Bar Chart: NPK Requirements
    st.markdown("### Macronutrient Demand Comparison (N-P-K)")
    fig = go.Figure()
    fig.add_trace(go.Bar(
        name="Nitrogen (N)",
        x=selected_crops,
        y=chart_n,
        marker_color="#174C35"
    ))
    fig.add_trace(go.Bar(
        name="Phosphorus (P)",
        x=selected_crops,
        y=chart_p,
        marker_color="#4F8A5B"
    ))
    fig.add_trace(go.Bar(
        name="Potassium (K)",
        x=selected_crops,
        y=chart_k,
        marker_color="#D5A84B"
    ))
    fig.update_layout(
        barmode="group",
        height=320,
        margin=dict(l=20, r=20, t=20, b=20),
        yaxis_title="Recommended kg / hectare",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Detailed Cards Side-by-Side
    st.markdown(f"### {t('comp_table_header', lang)}")
    cols = st.columns(len(selected_crops))
    for idx, col in enumerate(cols):
        rec = comp_records[idx]
        with col:
            st.markdown(f"""
            <div class="km-card" style="height:100%;">
                <div class="km-card-header">
                    <h3 class="km-card-title">{rec['Crop Name']}</h3>
                    <span class="km-badge km-badge-green">{rec['Category']}</span>
                </div>
                <p><b>Season:</b> {rec['Season']}</p>
                <p><b>Duration:</b> {rec['Growing Duration']}</p>
                <p><b>Water Need:</b> {rec['Water Requirement']}</p>
                <p><b>pH Tolerance:</b> {rec['Optimal pH Range']}</p>
                <hr style="margin:8px 0; border:0; border-top:1px solid #E7EFE6;"/>
                <p style="font-size:0.85rem; color:#174C35;"><b>Advantages:</b><br/>{rec['Key Advantages']}</p>
                <p style="font-size:0.85rem; color:#855B14;"><b>Limitations:</b><br/>{rec['Limitations / Risks']}</p>
            </div>
            """, unsafe_allow_html=True)
            
    # Disclaimer
    st.markdown("""
    <div class="km-alert-info" style="margin-top:20px;">
        <b>Agronomic Caution:</b> Comparative requirements are derived from benchmark Indian agricultural references. Realized farm-gate profitability depends on local market procurement (MSP vs private mandis), storage access, and seasonal harvest labor availability.
    </div>
    """, unsafe_allow_html=True)
