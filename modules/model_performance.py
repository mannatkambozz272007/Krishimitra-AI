"""modules/model_performance.py - Machine Learning model evaluation dashboard, metrics comparison, confusion matrices, and retrain trigger.
"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from ml.evaluate import get_evaluation_metrics
from ml.train import train_all_models
from utils.translations import t

def render_model_performance_module(lang: str = "en"):
    """Render the Model Performance & Evaluation UI view."""
    st.markdown(f"## {t('model_perf_title', lang)}")
    st.markdown(f"*{t('model_perf_desc', lang)}*")
    st.markdown("---")
    
    # Retrain button
    col_info, col_retrain = st.columns([3, 1.2])
    with col_info:
        st.markdown("**Dataset:** Kaggle Crop Recommendation (2,200 samples, 22 crop classes, stratified 80/20 train/test split)")
    with col_retrain:
        if st.button(t("model_btn_retrain", lang), use_container_width=True):
            with st.spinner("Retraining Decision Tree, Random Forest, and XGBoost models on dataset..."):
                train_all_models()
                st.success(t("model_retrain_success", lang))
                st.rerun()

    metrics_data = get_evaluation_metrics()
    if not metrics_data:
        st.warning("Model evaluation data not found. Please click 'Retrain All ML Models' above to generate metrics.")
        return
        
    models_dict = metrics_data.get("models", {})
    best_model_name = metrics_data.get("best_model_name", "Random Forest Classifier")
    
    st.markdown(f"""
    <div class="km-alert-info">
        <b>⭐ Best Performing Algorithm:</b> {best_model_name} (Selected automatically based on highest weighted F1-Score).
    </div>
    """, unsafe_allow_html=True)
    
    # Metrics Comparison Table
    table_rows = []
    model_names = []
    accuracies = []
    f1_scores = []
    precisions = []
    recalls = []
    
    for k, v in models_dict.items():
        name = v.get("name", k)
        acc = v.get("accuracy", 0.0) * 100
        f1 = v.get("f1_score", 0.0) * 100
        prec = v.get("precision", 0.0) * 100
        rec = v.get("recall", 0.0) * 100
        
        model_names.append(name)
        accuracies.append(round(acc, 2))
        f1_scores.append(round(f1, 2))
        precisions.append(round(prec, 2))
        recalls.append(round(rec, 2))
        
        table_rows.append({
            "Algorithm": name,
            "Accuracy (%)": f"{acc:.2f}%",
            "F1-Score (%)": f"{f1:.2f}%",
            "Precision (%)": f"{prec:.2f}%",
            "Recall (%)": f"{rec:.2f}%"
        })
        
    df_metrics = pd.DataFrame(table_rows)
    st.dataframe(df_metrics, use_container_width=True, hide_index=True)
    
    # Comparative Bar Chart
    st.markdown("### Algorithmic Performance Comparison (Holdout Test Set)")
    fig = go.Figure()
    fig.add_trace(go.Bar(name="Accuracy", x=model_names, y=accuracies, marker_color="#174C35"))
    fig.add_trace(go.Bar(name="F1-Score", x=model_names, y=f1_scores, marker_color="#4F8A5B"))
    fig.add_trace(go.Bar(name="Precision", x=model_names, y=precisions, marker_color="#D5A84B"))
    fig.add_trace(go.Bar(name="Recall", x=model_names, y=recalls, marker_color="#E7EFE6"))
    fig.update_layout(
        barmode="group",
        height=320,
        margin=dict(l=20, r=20, t=20, b=20),
        yaxis=dict(range=[90, 100], title="Percentage (%)"),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Confusion Matrix Visualizer
    st.markdown("### Model Confusion Matrix & Class-Level Accuracy")
    selected_model_key = st.selectbox(
        "Select Model to Inspect Confusion Matrix",
        list(models_dict.keys()),
        format_func=lambda k: models_dict[k]["name"]
    )
    
    selected_model_data = models_dict[selected_model_key]
    cm = selected_model_data.get("confusion_matrix", [])
    classes = selected_model_data.get("classes", [])
    
    if cm and classes:
        fig_cm = px.imshow(
            cm,
            x=[c.title() for c in classes],
            y=[c.title() for c in classes],
            color_continuous_scale="Greens",
            labels=dict(x="Predicted Crop", y="True Crop", color="Samples"),
            title=f"Confusion Matrix: {selected_model_data['name']}"
        )
        fig_cm.update_layout(
            height=580,
            margin=dict(l=40, r=40, t=40, b=40),
            xaxis=dict(tickangle=45)
        )
        st.plotly_chart(fig_cm, use_container_width=True)
