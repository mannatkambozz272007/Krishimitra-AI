"""modules/overview.py - Main SaaS Dashboard, live statistics, quick actions, and data-driven charts.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from database.db import get_dashboard_stats, get_all_predictions
from utils.translations import t

def render_overview_module(lang: str = "en"):
    """Render the Upgraded Commercial SaaS Dashboard UI view."""
    
    # Hero Welcome Banner
    st.markdown(f"""
    <div class="km-hero-card">
        <span class="km-hero-badge">AI-Powered Agricultural Intelligence Platform</span>
        <h1 class="km-hero-title">{t('welcome_hero_title', lang)}</h1>
        <p class="km-hero-subtitle">{t('welcome_hero_sub', lang)}</p>
        <div style="display:flex; gap:12px; align-items:center; flex-wrap:wrap; margin-top:14px;">
            <span style="font-size:0.9rem; color:#F8F7F0; background:rgba(255,255,255,0.12); padding:4px 12px; border-radius:30px;">
                🎯 Region: Punjab Agro-Zones
            </span>
            <span style="font-size:0.9rem; color:#F8F7F0; background:rgba(255,255,255,0.12); padding:4px 12px; border-radius:30px;">
                🧠 Models: Random Forest, XGBoost, Decision Tree, MobileNetV2
            </span>
            <span style="font-size:0.9rem; color:#D5A84B; font-weight:600;">
                ✨ {t('app_tagline', lang)}
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Fetch real stats from SQLite DB
    stats = get_dashboard_stats()
    total_preds = stats["total_predictions"]
    top_crop = stats["top_crop"]
    crop_dist = stats["crop_distribution"]
    
    # 4 Real Metric / Stat Cards
    s1, s2, s3, s4 = st.columns(4)
    with s1:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">{t('stat_total_predictions', lang)}</span>
            <span class="km-stat-value">{total_preds}</span>
            <span class="km-stat-desc">Executed soil diagnostics</span>
        </div>
        """, unsafe_allow_html=True)
    with s2:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">{t('stat_top_crop', lang)}</span>
            <span class="km-stat-value" style="font-size:1.6rem;">{top_crop}</span>
            <span class="km-stat-desc">Most suggested cultivar</span>
        </div>
        """, unsafe_allow_html=True)
    with s3:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">{t('stat_crop_categories', lang)}</span>
            <span class="km-stat-value">22</span>
            <span class="km-stat-desc">Benchmark field crops</span>
        </div>
        """, unsafe_allow_html=True)
    with s4:
        st.markdown(f"""
        <div class="km-stat-card">
            <span class="km-stat-label">{t('stat_saved_reports', lang)}</span>
            <span class="km-stat-value">{stats['saved_reports']}</span>
            <span class="km-stat-desc">Archived SQLite farm records</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br/>", unsafe_allow_html=True)
    
    # Quick Action Center (Featuring AI Assistant & Disease Detection)
    st.markdown(f"### {t('quick_actions_title', lang)}")
    q1, q2, q3, q4 = st.columns(4)
    
    with q1:
        st.markdown(f"""
        <div class="km-card" style="height:175px;">
            <div style="font-size:1.8rem; margin-bottom:4px;">🌾</div>
            <h4 style="color:#174C35; margin:0 0 6px 0;">{t('quick_action_crop', lang)}</h4>
            <p style="font-size:0.83rem; color:#5A6D63; line-height:1.4;">{t('quick_action_crop_desc', lang)}</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Launch Recommendation", key="btn_q_crop", use_container_width=True):
            st.session_state["nav_selection"] = t("nav_crop_recommendation", lang)
            st.rerun()

    with q2:
        st.markdown(f"""
        <div class="km-card" style="height:175px;">
            <div style="font-size:1.8rem; margin-bottom:4px;">🌱</div>
            <h4 style="color:#174C35; margin:0 0 6px 0;">{t('quick_action_soil', lang)}</h4>
            <p style="font-size:0.83rem; color:#5A6D63; line-height:1.4;">{t('quick_action_soil_desc', lang)}</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Launch Soil Diagnostics", key="btn_q_soil", use_container_width=True):
            st.session_state["nav_selection"] = t("nav_soil_analysis", lang)
            st.rerun()

    with q3:
        st.markdown(f"""
        <div class="km-card" style="height:175px; border-top: 3px solid #174C35;">
            <div style="font-size:1.8rem; margin-bottom:4px;">🤖</div>
            <h4 style="color:#174C35; margin:0 0 6px 0;">{t('quick_action_ai_assistant', lang)}</h4>
            <p style="font-size:0.83rem; color:#5A6D63; line-height:1.4;">{t('quick_action_ai_assistant_desc', lang)}</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open AI Assistant", key="btn_q_assistant", use_container_width=True, type="primary"):
            st.session_state["nav_selection"] = t("nav_ai_assistant", lang)
            st.rerun()

    with q4:
        st.markdown(f"""
        <div class="km-card" style="height:175px; border-top: 3px solid #4F8A5B;">
            <div style="font-size:1.8rem; margin-bottom:4px;">🍃</div>
            <h4 style="color:#174C35; margin:0 0 6px 0;">{t('quick_action_disease', lang)}</h4>
            <p style="font-size:0.83rem; color:#5A6D63; line-height:1.4;">{t('quick_action_disease_desc', lang)}</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Detect Leaf Diseases", key="btn_q_disease", use_container_width=True, type="primary"):
            st.session_state["nav_selection"] = t("nav_disease_detection", lang)
            st.rerun()

    st.markdown("<br/>", unsafe_allow_html=True)
    
    # Real Visualizations
    st.markdown(f"### Visual Analytics & Farm Trends")
    
    if total_preds == 0:
        st.markdown(f"""
        <div class="km-alert-info">
            <b>{t('no_predictions_yet', lang)}</b><br/>
            Head over to the <b>Crop Recommendation</b> module to run your first soil prediction. Charts will automatically populate with your verified historical data.
        </div>
        """, unsafe_allow_html=True)
    else:
        v_col1, v_col2 = st.columns(2)
        with v_col1:
            st.markdown(f"#### {t('charts_distribution_title', lang)}")
            df_dist = pd.DataFrame(list(crop_dist.items()), columns=["Crop", "Count"])
            fig_pie = px.pie(
                df_dist,
                names="Crop",
                values="Count",
                color_discrete_sequence=["#174C35", "#4F8A5B", "#D5A84B", "#25312B", "#88B28F", "#E7EFE6"],
                hole=0.45
            )
            fig_pie.update_layout(
                height=300,
                margin=dict(l=10, r=10, t=10, b=10),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)'
            )
            st.plotly_chart(fig_pie, use_container_width=True)

        with v_col2:
            st.markdown(f"#### {t('charts_history_trend', lang)}")
            all_preds = get_all_predictions(limit=10)
            if all_preds:
                df_hist = pd.DataFrame(all_preds)
                fig_trend = go.Figure()
                fig_trend.add_trace(go.Scatter(
                    x=df_hist["id"], y=df_hist["nitrogen"],
                    mode="lines+markers", name="Nitrogen (N)", line_color="#174C35"
                ))
                fig_trend.add_trace(go.Scatter(
                    x=df_hist["id"], y=df_hist["phosphorus"],
                    mode="lines+markers", name="Phosphorus (P)", line_color="#4F8A5B"
                ))
                fig_trend.add_trace(go.Scatter(
                    x=df_hist["id"], y=df_hist["potassium"],
                    mode="lines+markers", name="Potassium (K)", line_color="#D5A84B"
                ))
                fig_trend.update_layout(
                    height=300,
                    margin=dict(l=20, r=20, t=10, b=10),
                    xaxis_title="Prediction Assessment ID",
                    yaxis_title="kg / hectare",
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
                )
                st.plotly_chart(fig_trend, use_container_width=True)
