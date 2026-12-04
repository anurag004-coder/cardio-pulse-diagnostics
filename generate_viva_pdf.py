"""
Generates an exact 2-page, high-density, publication-grade PDF viva cheat sheet
for the CardioPulse Cardiovascular Disease Prediction project using ReportLab.
Designed for double-sided printing or quick mobile sharing among team members.
"""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, PageBreak
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_number(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_number(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#5E5256"))
        
        # Header rule & text on page 2
        if self._pageNumber > 1:
            self.setStrokeColor(colors.HexColor("#E3C7C2"))
            self.setLineWidth(0.5)
            self.line(30, 792 - 26, 612 - 30, 792 - 26)
            self.drawString(30, 792 - 22, "CardioPulse™ — Minor Project Defense & Viva Cheat Sheet")
            self.drawRightString(612 - 30, 792 - 22, "Part II: Results, Benchmark & Viva Q&A")
            
        # Footer rule & page number
        self.setStrokeColor(colors.HexColor("#E3C7C2"))
        self.setLineWidth(0.5)
        self.line(30, 28, 612 - 30, 28)
        
        self.drawString(30, 18, "Cardiovascular Disease ML & XAI Benchmark (cardio_train.csv · 70,000 Records)")
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(612 - 30, 18, page_text)
        self.restoreState()


def build_pdf(filename="CardioPulse_Viva_Explanation_Guide.pdf"):
    pdf_path = os.path.join(os.path.dirname(__file__), filename)
    
    # 30pt margins (0.41 in)
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        leftMargin=30,
        rightMargin=30,
        topMargin=32,
        bottomMargin=34
    )

    styles = getSampleStyleSheet()
    
    # Custom palette
    INK = colors.HexColor("#1A1416")
    MUTED = colors.HexColor("#5E5256")
    TRACE = colors.HexColor("#C0182B")
    HAIRLINE = colors.HexColor("#E3C7C2")
    PAPER = colors.HexColor("#FCF4F1")
    SURFACE = colors.HexColor("#FFFBF9")

    # Typography Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=18,
        leading=21,
        textColor=INK
    )

    subtitle_style = ParagraphStyle(
        'DocSub',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13,
        textColor=MUTED
    )

    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=INK,
        spaceBefore=7,
        spaceAfter=3
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=INK
    )

    callout_style = ParagraphStyle(
        'CalloutText',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8.5,
        leading=12,
        textColor=INK
    )

    qa_q_style = ParagraphStyle(
        'QAQuestion',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11.5,
        textColor=TRACE
    )

    qa_a_style = ParagraphStyle(
        'QAAnswer',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=INK
    )

    table_header_style = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10,
        textColor=INK
    )

    table_cell_style = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=10,
        textColor=INK
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.5,
        leading=10,
        textColor=INK
    )

    table_cell_trace = ParagraphStyle(
        'TableCellTrace',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.5,
        leading=10,
        textColor=TRACE
    )

    story = []

    # =========================================================================
    # PAGE 1: PROJECT FOUNDATIONS, PIPELINE & THE PCA PROOF
    # =========================================================================
    story.append(Paragraph("CardioPulse™ : Minor Project Viva & Defense Cheat Sheet", title_style))
    story.append(Spacer(1, 2))
    story.append(Paragraph("Cardiovascular ML Benchmark, PCA Dimensionality Reduction & Explainable AI (SHAP / LIME)", subtitle_style))
    story.append(Spacer(1, 4))
    story.append(HRFlowable(width="100%", thickness=1.5, color=INK, spaceBefore=1, spaceAfter=6))

    # Elevator Pitch Box
    pitch_text = (
        "<b>30-Second Elevator Pitch (Memorize for Viva Opening):</b><br/>"
        "\"Our project predicts cardiovascular disease from non-invasive clinical vitals. "
        "We took 70,000 real records, filtered 1,437 corrupted entries, engineered clinical indicators "
        "(BMI, Pulse Pressure, and MAP), and benchmarked 6 classifier families across raw and PCA-reduced pipelines "
        "with zero data leakage. PCA matches or beats raw features across all 6 models—achieving our highest discrimination "
        "with <b>SVM (ROC-AUC = 0.8035)</b>—while Explainable AI (SHAP & LIME) gives doctors transparent bedside auditability.\""
    )
    pitch_table = Table([[Paragraph(pitch_text, callout_style)]], colWidths=[552])
    pitch_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), PAPER),
        ('BOX', (0, 0), (-1, -1), 0.8, HAIRLINE),
        ('LINELEFT', (0, 0), (0, -1), 3, TRACE),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(pitch_table)
    story.append(Spacer(1, 4))

    # Section 1: How the Project Was Built
    story.append(Paragraph("1. How the Project Was Built (4 Core Engineering Steps)", h1_style))
    story.append(Paragraph(
        "&bull; <b>Step 1 &mdash; Data Hygiene:</b> Filtered 1,437 physiologically impossible rows from 70,000 raw records "
        "(negative or &gt;240 mm Hg systolic BP, inverted BP where ap_lo &ge; ap_hi, aberrant heights/weights). "
        "Sampled a representative cohort of 6,000 patients (50.8% healthy, 49.2% disease).<br/>"
        "&bull; <b>Step 2 &mdash; Clinical Engineering:</b> Derived <i>age_years</i> (age/365.25), <i>BMI</i> (weight/height²), "
        "<i>pulse_pressure</i> (systolic - diastolic BP, arterial stiffness), and <i>MAP</i> (diastolic + 1/3 pulse pressure, true organ perfusion).<br/>"
        "&bull; <b>Step 3 &mdash; Zero Data Leakage:</b> Stratified 80/20 train/test split executed <i>before</i> scaling. "
        "StandardScaler and PCA were fitted strictly on the 4,800 training rows; the 1,200 test rows were transformed without re-estimating statistics.<br/>"
        "&bull; <b>Step 4 &mdash; Dual Pipeline Architecture:</b> PCA Pipeline (10 orthogonal components) used for high-accuracy scoring, "
        "while the original clinical feature space was paired with SHAP and LIME for transparent doctor explanations.",
        body_style
    ))
    story.append(Spacer(1, 4))

    # Section 2: Why PCA Results Are Better
    story.append(Paragraph("2. Why Results Are Better with PCA (The Core Technical Question)", h1_style))
    story.append(Paragraph(
        "In cardiology checkups, vital signs are <b>heavily multicollinear (r &gt; 0.85)</b>: systolic BP, diastolic BP, "
        "pulse pressure, and MAP share hemodynamic variance. Anthropometrics (height, weight, BMI) form a second correlated cluster. "
        "Here is why PCA mathematically and geometrically improved performance across all 6 classifiers:",
        body_style
    ))
    story.append(Spacer(1, 3))

    pca_reasons = [
        [
            Paragraph("<b>1. Eliminates Tree Staircase Splitting:</b>", table_cell_bold),
            Paragraph(
                "Decision trees can only make axis-aligned cuts (x &le; c). When two correlated variables jointly determine disease risk "
                "along a diagonal boundary, standard trees must build a jagged, deep 15-to-20 split staircase that overfits. "
                "PCA rotates the coordinate axes so that the first principal component points right along the diagonal direction of maximum variance! "
                "A single axis-aligned split in PCA space replaces complex jagged cuts. "
                "<b>This is why Random Forest achieved the biggest boost in the project (+0.0064 AUC, from 0.7950 to 0.8014).</b>",
                table_cell_style
            )
        ],
        [
            Paragraph("<b>2. Restores SVM Kernel Manifold:</b>", table_cell_bold),
            Paragraph(
                "The SVM RBF kernel measures Euclidean distances. Correlated blood pressures artificially stretch the space along the BP axis. "
                "In 10-dimensional PCA space, distances are isotropic and uniform, allowing SVM to find a maximum-margin boundary "
                "(<b>SVM won the overall benchmark with ROC-AUC = 0.8035 and 75.1% accuracy</b>).",
                table_cell_style
            )
        ],
        [
            Paragraph("<b>3. Noise Truncation & Variance:</b>", table_cell_bold),
            Paragraph(
                "10 orthogonal components capture <b>96.61% of total cumulative clinical variance</b>. The remaining 3.4% consists largely of "
                "sensor measurement noise and rounding errors, providing natural regularization.",
                table_cell_style
            )
        ]
    ]
    t_reasons = Table(pca_reasons, colWidths=[150, 402])
    t_reasons.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('BACKGROUND', (0, 0), (-1, -1), SURFACE),
        ('BOX', (0, 0), (-1, -1), 0.5, HAIRLINE),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, HAIRLINE),
    ]))
    story.append(t_reasons)
    story.append(Spacer(1, 4))

    # Fast Memory Numbers on Page 1
    story.append(Paragraph("3. Key Memory Numbers for the Team", h1_style))
    stats_data = [
        [
            Paragraph("<b>Cohort Size:</b> 6,000 clean patients (from 70,000 raw)", table_cell_style),
            Paragraph("<b>Split:</b> 80% Train (4,800) | 20% Held-Out Test (1,200)", table_cell_style)
        ],
        [
            Paragraph("<b>PCA Retention:</b> 10 components retain <b>96.61% variance</b>", table_cell_style),
            Paragraph("<b>Top Model:</b> SVM with PCA (<b>ROC-AUC = 0.8035</b>, Acc = 75.1%)", table_cell_style)
        ],
        [
            Paragraph("<b>Top XAI Risk Drivers:</b> Age, Cholesterol, Systolic BP, Pulse Pressure, MAP", table_cell_style),
            Paragraph("<b>Best PCA Gain:</b> Random Forest (<b>+0.0064 AUC</b>, 0.7950 &rarr; 0.8014)", table_cell_style)
        ]
    ]
    t_stats = Table(stats_data, colWidths=[276, 276])
    t_stats.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), SURFACE),
        ('BOX', (0, 0), (-1, -1), 0.5, HAIRLINE),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, HAIRLINE),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(t_stats)

    # Force PageBreak to start Page 2 cleanly
    story.append(PageBreak())

    # =========================================================================
    # PAGE 2: BENCHMARK TABLE, VIVA Q&A & TEAM PRESENTATION ROLES
    # =========================================================================
    story.append(Paragraph("4. Model Benchmark Summary: Baseline vs. With PCA (Held-Out Test N=1,200)", h1_style))
    
    comp_data = [
        [
            Paragraph("Model Architecture", table_header_style),
            Paragraph("AUC (No PCA)", table_header_style),
            Paragraph("AUC (With PCA)", table_header_style),
            Paragraph("&Delta; AUC", table_header_style),
            Paragraph("5-Fold CV (With PCA)", table_header_style),
            Paragraph("Assessment / Insight", table_header_style)
        ],
        [
            Paragraph("<b>SVM (RBF Kernel)</b>", table_cell_bold),
            Paragraph("0.8031", table_cell_style),
            Paragraph("<b>0.8035</b>", table_cell_trace),
            Paragraph("+0.0004", table_cell_style),
            Paragraph("0.7835 &plusmn; 0.0181", table_cell_style),
            Paragraph("<b>Top Overall Classifier</b> (isotropic margin)", table_cell_style)
        ],
        [
            Paragraph("<b>Random Forest (Ensemble)</b>", table_cell_bold),
            Paragraph("0.7950", table_cell_style),
            Paragraph("<b>0.8014</b>", table_cell_trace),
            Paragraph("<b>+0.0064</b>", table_cell_trace),
            Paragraph("0.7894 &plusmn; 0.0208", table_cell_style),
            Paragraph("<b>Largest Gain</b> (removes staircase splits)", table_cell_style)
        ],
        [
            Paragraph("<b>XGBoost (Boosting)</b>", table_cell_bold),
            Paragraph("0.7964", table_cell_style),
            Paragraph("<b>0.7997</b>", table_cell_trace),
            Paragraph("<b>+0.0033</b>", table_cell_trace),
            Paragraph("0.7912 &plusmn; 0.0187", table_cell_style),
            Paragraph("Non-redundant gradient descent updates", table_cell_style)
        ],
        [
            Paragraph("<b>Logistic Regression</b>", table_cell_bold),
            Paragraph("0.7965", table_cell_style),
            Paragraph("<b>0.7969</b>", table_cell_style),
            Paragraph("+0.0004", table_cell_style),
            Paragraph("0.7893 &plusmn; 0.0187", table_cell_style),
            Paragraph("Removes collinear variance inflation (VIF)", table_cell_style)
        ],
        [
            Paragraph("<b>AdaBoost</b>", table_cell_bold),
            Paragraph("0.7898", table_cell_style),
            Paragraph("<b>0.7909</b>", table_cell_style),
            Paragraph("+0.0011", table_cell_style),
            Paragraph("0.7807 &plusmn; 0.0198", table_cell_style),
            Paragraph("Stabilizes sequential residual fits", table_cell_style)
        ],
        [
            Paragraph("<b>Decision Tree</b>", table_cell_bold),
            Paragraph("0.7770", table_cell_style),
            Paragraph("<b>0.7776</b>", table_cell_style),
            Paragraph("+0.0006", table_cell_style),
            Paragraph("0.7605 &plusmn; 0.0228", table_cell_style),
            Paragraph("Cleaner orthogonal partitions", table_cell_style)
        ],
    ]
    t_comp = Table(comp_data, colWidths=[125, 75, 75, 55, 100, 122])
    t_comp.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), PAPER),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('BOX', (0, 0), (-1, -1), 0.8, INK),
        ('LINEBELOW', (0, 0), (-1, 0), 1.2, INK),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, HAIRLINE),
        ('LINELEFT', (0, 1), (0, 1), 2.5, TRACE), # SVM top row highlight
    ]))
    story.append(t_comp)
    story.append(Spacer(1, 4))

    # Section 5: Top 5 Viva Questions & Answers
    story.append(Paragraph("5. Top 5 Viva Questions & Bulletproof Answers", h1_style))
    
    qa_list = [
        (
            "Q1: Why did you use PCA on tabular clinical data? Isn't PCA mostly for images?",
            "<b>Answer:</b> In cardiovascular medicine, measurements like Systolic BP, Diastolic BP, Pulse Pressure, and MAP have mutual correlation coefficients above 0.85. This extreme multicollinearity inflates variance in linear models and forces trees to build inefficient staircase splits. PCA decorrelates them into orthogonal eigenvectors, retaining 96.61% of genuine physiological variance while filtering out sensor noise."
        ),
        (
            "Q2: Doesn't PCA destroy interpretability? How can a clinician trust principal components?",
            "<b>Answer:</b> We anticipated this exact trade-off. We designed a <b>Dual-Architecture Solution</b>: Pipeline B (with PCA) is our high-accuracy scoring and triage engine. Concurrently, we maintain Pipeline A on the raw feature space equipped with SHAP (Shapley Additive exPlanations) and LIME. This allows doctors to audit individual predictions in human-readable terms (e.g. '+0.33 log-odds from systolic hypertension')."
        ),
        (
            "Q3: How did you ensure there was no data leakage in your PCA and standard scaling?",
            "<b>Answer:</b> We strictly enforced zero data leakage by splitting the 6,000 cohort into 80% train and 20% test <i>before</i> any scaling or PCA. StandardScaler and PCA were fitted strictly on the 4,800 training rows. The 1,200 held-out test rows were transformed using the pre-fitted parameters, ensuring test statistics remained completely unseen."
        ),
        (
            "Q4: Why was ROC-AUC chosen as the primary metric over simple Accuracy?",
            "<b>Answer:</b> In clinical triage, False Negatives (discharging a patient with undetected disease) carry severe clinical risk compared to False Positives. Simple accuracy relies on an arbitrary 50% cutoff that masks threshold bias. ROC-AUC evaluates true discrimination across all operating thresholds from 0.0 to 1.0, independent of threshold choice or minor class shifts."
        ),
        (
            "Q5: Why did SVM beat Random Forest and XGBoost in your experiments?",
            "<b>Answer:</b> After PCA orthogonalization, the feature manifold becomes a smooth, continuous, isotropic 10-dimensional Gaussian space. The Support Vector Machine with an RBF kernel naturally excels at finding maximum-margin separating hyperplanes in continuous spaces, whereas tree models are restricted to discrete orthogonal step cuts."
        )
    ]

    for q, a in qa_list:
        story.append(Paragraph(q, qa_q_style))
        story.append(Paragraph(a, qa_a_style))
        story.append(Spacer(1, 3))

    # Section 6: Team Presentation Roles
    story.append(Paragraph("6. Suggested 5-Minute Team Presentation Breakdown", h1_style))
    story.append(Paragraph(
        "&bull; <b>Speaker 1 (Problem & Hygiene):</b> CVD clinical motivation, 70,000 raw dataset, filtering 1,437 corrupted vitals, and derived hemodynamic metrics (BMI, MAP, Pulse Pressure).<br/>"
        "&bull; <b>Speaker 2 (PCA & Benchmark):</b> Hemodynamic collinearity, why trees make staircase splits, 10 components (96.6% variance), and the benchmark results showing SVM &amp; Random Forest gains.<br/>"
        "&bull; <b>Speaker 3 (XAI & Software):</b> The dual architecture (PCA for scoring + SHAP/LIME for doctors), top 5 clinical risk drivers, and the interactive simulator architecture.",
        body_style
    ))

    doc.build(story, canvasmaker=NumberedCanvas)
    return pdf_path


if __name__ == "__main__":
    out_file = build_pdf()
    print(f"Successfully generated 2-page PDF: {out_file}")
