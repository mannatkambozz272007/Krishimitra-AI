"""modules/history.py - View, search, filter, export, and delete prediction records from SQLite.
"""
import io
import streamlit as st
import pandas as pd
from database.db import get_all_predictions, delete_prediction, export_to_dataframe
from modules.report_generator import generate_pdf_report
from ml.predict import get_crop_info
from utils.translations import t

def render_history_module(lang: str = "en"):
    """Render the Prediction History UI view."""
    st.markdown(f"## {t('hist_title', lang)}")
    st.markdown(f"*{t('hist_desc', lang)}*")
    st.markdown("---")
    
    # Search and Action Toolbar
    col_search, col_export = st.columns([3, 1])
    with col_search:
        search_query = st.text_input(
            "Search Records",
            placeholder=t("hist_search_placeholder", lang),
            label_visibility="collapsed"
        )
    with col_export:
        df_all = export_to_dataframe()
        if not df_all.empty:
            csv_bytes = df_all.to_csv(index=False).encode("utf-8")
            st.download_button(
                label=t("hist_btn_export_csv", lang),
                data=csv_bytes,
                file_name="krishimitra_prediction_history.csv",
                mime="text/csv",
                use_container_width=True
            )
            
    # Fetch records
    records = get_all_predictions(search_query=search_query)
    
    if not records:
        st.markdown(f"""
        <div class="km-alert-info">
            <b>{t('hist_no_records', lang)}</b>
        </div>
        """, unsafe_allow_html=True)
        return
        
    st.markdown(f"**Total Records Found:** `{len(records)}`")
    
    # Table summary
    display_rows = []
    for r in records:
        display_rows.append({
            "ID": r["id"],
            "Timestamp": r["timestamp"],
            "Recommended Crop": r["recommended_crop"].title(),
            "Confidence": f"{r['confidence']}%",
            "Model Used": r["model_name"],
            "N (kg/ha)": r["nitrogen"],
            "P (kg/ha)": r["phosphorus"],
            "K (kg/ha)": r["potassium"],
            "pH": r["ph"],
            "Rainfall (mm)": r["rainfall"]
        })
    df_display = pd.DataFrame(display_rows)
    st.dataframe(df_display, use_container_width=True, hide_index=True)
    
    # Action selector for specific record (Report download / delete)
    st.markdown("### Record Actions")
    col_sel, col_action_pdf, col_action_del = st.columns([2, 1.5, 1])
    
    record_ids = [r["id"] for r in records]
    with col_sel:
        chosen_id = st.selectbox("Select Record ID for Action", record_ids)
        
    chosen_record = next((r for r in records if r["id"] == chosen_id), None)
    
    if chosen_record:
        crop_info = get_crop_info()
        crop_meta = crop_info.get(chosen_record["recommended_crop"].lower(), {})
        
        with col_action_pdf:
            pred_data_for_pdf = {
                "recommended_crop": chosen_record["recommended_crop"],
                "confidence": chosen_record["confidence"],
                "model_name": chosen_record["model_name"],
                "inputs": {
                    "N": chosen_record["nitrogen"],
                    "P": chosen_record["phosphorus"],
                    "K": chosen_record["potassium"],
                    "temperature": chosen_record["temperature"],
                    "humidity": chosen_record["humidity"],
                    "ph": chosen_record["ph"],
                    "rainfall": chosen_record["rainfall"]
                },
                "alternatives": chosen_record.get("alternatives", []),
                "crop_metadata": crop_meta
            }
            pdf_bytes = generate_pdf_report(pred_data_for_pdf)
            st.download_button(
                label="📄 Download PDF Report",
                data=pdf_bytes,
                file_name=f"KrishiMitra_Report_Record_{chosen_id}_{chosen_record['recommended_crop']}.pdf",
                mime="application/pdf",
                use_container_width=True
            )
            
        with col_action_del:
            if st.button(t("hist_btn_delete", lang), type="secondary", use_container_width=True):
                delete_prediction(chosen_id)
                st.success(f"Record #{chosen_id} deleted successfully.")
                st.rerun()
