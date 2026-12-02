"""modules/report_generator.py - Generate downloadable PDF reports using ReportLab.
Produces a clean, professional agricultural diagnostic document.
"""
import io
from datetime import datetime
from typing import Dict, Any, List

from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def generate_pdf_report(
    prediction_data: Dict[str, Any],
    fertilizer_data: Dict[str, Any] = None,
    soil_status: Dict[str, Any] = None
) -> bytes:
    """Generate a high-quality PDF report for the given prediction and agronomic analysis.
    Returns:
        PDF document bytes.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    
    styles = getSampleStyleSheet()
    
    # Custom Brand Colors
    c_deep_forest = colors.HexColor("#174C35")
    c_fresh_green = colors.HexColor("#4F8A5B")
    c_soft_sage = colors.HexColor("#E7EFE6")
    c_warm_cream = colors.HexColor("#F8F7F0")
    c_charcoal = colors.HexColor("#25312B")
    c_muted_gold = colors.HexColor("#D5A84B")
    c_light_gray = colors.HexColor("#F3F5F4")
    
    # Custom Typography Styles
    style_header = ParagraphStyle(
        "BrandHeader",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=20,
        leading=24,
        textColor=c_deep_forest
    )
    style_tagline = ParagraphStyle(
        "BrandTagline",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=12,
        textColor=c_fresh_green
    )
    style_section_title = ParagraphStyle(
        "SectionTitle",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=16,
        textColor=c_deep_forest,
        spaceBefore=10,
        spaceAfter=6
    )
    style_body = ParagraphStyle(
        "BodyDark",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=13,
        textColor=c_charcoal
    )
    style_body_bold = ParagraphStyle(
        "BodyDarkBold",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9,
        leading=13,
        textColor=c_charcoal
    )
    style_disclaimer = ParagraphStyle(
        "Disclaimer",
        parent=styles["Normal"],
        fontName="Helvetica-Oblique",
        fontSize=8,
        leading=11,
        textColor=colors.HexColor("#55665D")
    )

    story = []
    
    # Header Banner
    header_data = [
        [
            Paragraph("<b>KRISHIMITRA AI</b><br/><font size='8' color='#4F8A5B'>Smart Crop Recommendation & Soil Health Platform</font>", style_header),
            Paragraph(f"<b>Report Date:</b> {datetime.now().strftime('%d %b %Y, %H:%M')}<br/><b>Target Region:</b> Punjab, India", style_body)
        ]
    ]
    t_header = Table(header_data, colWidths=[340, 200])
    t_header.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('ALIGN', (1,0), (1,0), 'RIGHT'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_header)
    story.append(HRFlowable(width="100%", thickness=2, color=c_deep_forest, spaceBefore=4, spaceAfter=12))
    
    # Executive Summary Card
    rec_crop = prediction_data.get("recommended_crop", "Unknown").title()
    conf = prediction_data.get("confidence", 0.0)
    model_name = prediction_data.get("model_name", "Random Forest Classifier")
    crop_meta = prediction_data.get("crop_metadata", {})
    
    exec_summary_data = [
        [
            Paragraph("<b>RECOMMENDED CROP:</b>", style_body_bold),
            Paragraph(f"<font size='14' color='#174C35'><b>{rec_crop}</b></font> ({crop_meta.get('category', 'Field Crop')})", style_body),
            Paragraph("<b>MODEL CONFIDENCE:</b>", style_body_bold),
            Paragraph(f"<b>{conf}%</b> (via {model_name})", style_body)
        ],
        [
            Paragraph("<b>Growing Season:</b>", style_body_bold),
            Paragraph(crop_meta.get("season", "Kharif/Rabi"), style_body),
            Paragraph("<b>Water Demand:</b>", style_body_bold),
            Paragraph(crop_meta.get("water_requirement", "Moderate"), style_body)
        ]
    ]
    t_exec = Table(exec_summary_data, colWidths=[120, 160, 120, 140])
    t_exec.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_soft_sage),
        ('BOX', (0,0), (-1,-1), 1, c_fresh_green),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#D1DFD0")),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_exec)
    story.append(Spacer(1, 12))
    
    # 1. Soil and Climate Input Parameters
    story.append(Paragraph("1. Soil Test & Climatic Parameters Recorded", style_section_title))
    inputs = prediction_data.get("inputs", {})
    params_table_data = [
        [
            Paragraph("<b>Parameter</b>", style_body_bold),
            Paragraph("<b>Recorded Value</b>", style_body_bold),
            Paragraph("<b>Agronomic Reference Range</b>", style_body_bold),
            Paragraph("<b>Status</b>", style_body_bold)
        ],
        [
            Paragraph("Nitrogen (N)", style_body),
            Paragraph(f"{inputs.get('N', 0)} kg/ha", style_body),
            Paragraph("50 - 100 kg/ha", style_body),
            Paragraph("Low" if inputs.get('N', 0) < 50 else ("Optimum" if inputs.get('N', 0) <= 100 else "High"), style_body)
        ],
        [
            Paragraph("Phosphorus (P)", style_body),
            Paragraph(f"{inputs.get('P', 0)} kg/ha", style_body),
            Paragraph("30 - 60 kg/ha", style_body),
            Paragraph("Low" if inputs.get('P', 0) < 30 else ("Optimum" if inputs.get('P', 0) <= 60 else "High"), style_body)
        ],
        [
            Paragraph("Potassium (K)", style_body),
            Paragraph(f"{inputs.get('K', 0)} kg/ha", style_body),
            Paragraph("35 - 80 kg/ha", style_body),
            Paragraph("Low" if inputs.get('K', 0) < 35 else ("Optimum" if inputs.get('K', 0) <= 80 else "High"), style_body)
        ],
        [
            Paragraph("Soil pH", style_body),
            Paragraph(f"{inputs.get('ph', 7.0)}", style_body),
            Paragraph("6.0 - 7.5 (Neutral)", style_body),
            Paragraph("Acidic" if inputs.get('ph', 7.0) < 6.0 else ("Neutral" if inputs.get('ph', 7.0) <= 7.5 else "Alkaline"), style_body)
        ],
        [
            Paragraph("Temperature", style_body),
            Paragraph(f"{inputs.get('temperature', 25.0)} °C", style_body),
            Paragraph("18 - 32 °C", style_body),
            Paragraph("Suitable", style_body)
        ],
        [
            Paragraph("Relative Humidity", style_body),
            Paragraph(f"{inputs.get('humidity', 70.0)} %", style_body),
            Paragraph("50 - 85 %", style_body),
            Paragraph("Normal", style_body)
        ],
        [
            Paragraph("Rainfall", style_body),
            Paragraph(f"{inputs.get('rainfall', 100.0)} mm", style_body),
            Paragraph("Season dependent", style_body),
            Paragraph("Normal", style_body)
        ]
    ]
    t_params = Table(params_table_data, colWidths=[130, 120, 160, 130])
    t_params.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), c_light_gray),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#D7E0D8")),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t_params)
    story.append(Spacer(1, 10))
    
    # 2. Alternative Crop Recommendations
    alts = prediction_data.get("alternatives", [])
    if alts:
        story.append(Paragraph("2. Viable Alternative Crop Options", style_section_title))
        alt_table_data = [
            [
                Paragraph("<b>Alternative Crop</b>", style_body_bold),
                Paragraph("<b>Model Confidence</b>", style_body_bold),
                Paragraph("<b>Comparative Note</b>", style_body_bold)
            ]
        ]
        for alt in alts:
            cname = alt.get("crop", "").title()
            cprob = alt.get("confidence", 0.0)
            alt_table_data.append([
                Paragraph(cname, style_body),
                Paragraph(f"{cprob}%", style_body),
                Paragraph("Alternative choice with overlapping agronomic envelope.", style_body)
            ])
        t_alts = Table(alt_table_data, colWidths=[160, 130, 250])
        t_alts.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), c_light_gray),
            ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#D7E0D8")),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ]))
        story.append(t_alts)
        story.append(Spacer(1, 10))
        
    # 3. Fertilizer & Soil Amendment Advisory
    story.append(Paragraph("3. Scientific Fertilizer & Soil Management Guidance", style_section_title))
    fert_text = crop_meta.get(
        "fertilizer_guidance",
        "Apply balanced NPK according to soil test report. Split Nitrogen into 2-3 top dressings."
    )
    story.append(Paragraph(f"<b>Crop-Specific Guideline for {rec_crop}:</b> {fert_text}", style_body))
    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "• <b>Nitrogen Management:</b> Do not apply all nitrogen at sowing. Use 1/3 as basal and remaining as top dressing at active vegetative flushes.<br/>"
        "• <b>Phosphorus & Potash:</b> Always apply full DAP/SSP and MOP as basal placement 5 cm below seed depth.<br/>"
        "• <b>Organic Carbon:</b> Supplement with 8-10 tons/ha of Farm Yard Manure (FYM) or incorporate green manuring (Dhaincha/Sunnhemp) to boost microbial health.",
        style_body
    ))
    story.append(Spacer(1, 12))
    
    # 4. Mandatory Agricultural Disclaimer
    story.append(Paragraph("4. Regulatory & Agronomic Advisory Disclaimer", style_section_title))
    disclaimer_text = (
        "<b>DISCLAIMER:</b> KrishiMitra AI is an automated decision-support tool powered by machine learning algorithms "
        "(Random Forest, XGBoost, Decision Tree) trained on benchmark agricultural datasets. Model classification probability "
        "does not guarantee farm yield or market profitability. Actual crop productivity depends on micro-climate fluctuations, "
        "seed certification, irrigation water salinity, and localized pest occurrences. Farmers are strongly advised to obtain "
        "an official laboratory Soil Health Card and consult Punjab Agricultural University (PAU) Krishi Vigyan Kendra (KVK) "
        "specialists before making financial or agronomic commitments."
    )
    story.append(Paragraph(disclaimer_text, style_disclaimer))
    
    # Build Document
    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()
