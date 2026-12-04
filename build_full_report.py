"""
Generates the complete, formal Adamas University Minor Project Report
for the 7th Semester B.Tech CSE (2023 - 2027) on Cardiovascular Disease Prediction.
Strictly complies with Adamas University report format, Calibri typography,
rich project diagrams, and genuine academic student presentation.
"""

import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak, KeepTogether, HRFlowable
)
from report_styles import get_report_styles, AdamasReportCanvas

def generate_pdf(output_pdf="Adamas_University_Minor_Project_Report.pdf"):
    styles = get_report_styles()
    
    # Standard university 0.75 inch margins (54 pt)
    margin = 54
    doc = SimpleDocTemplate(
        output_pdf,
        pagesize=letter,
        leftMargin=margin,
        rightMargin=margin,
        topMargin=54,
        bottomMargin=54
    )
    
    story = []
    
    # =========================================================================
    # PAGE 1: TITLE PAGE
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("HEART-DISEASE PREDICTION USING VARIOUS<br/>MACHINE LEARNING ALGORITHMS", styles['CoverTitle']))
    story.append(Spacer(1, 26))
    
    story.append(Paragraph("MINOR PROJECT REPORT SUBMITTED IN PARTIAL REQUIREMENT FOR<br/>THE DEGREE OF", styles['CoverSub']))
    story.append(Spacer(1, 10))
    story.append(Paragraph("BACHELOR OF TECHNOLOGY", styles['CoverSuper']))
    story.append(Spacer(1, 22))
    
    story.append(Paragraph("UNDER THE SUPERVISION OF", styles['CoverSub']))
    story.append(Spacer(1, 8))
    story.append(Paragraph("DR. SUBRO SHANTIRANJAN THAKUR", styles['CoverSuper']))
    story.append(Spacer(1, 25))
    
    # Adamas Logo
    if os.path.exists('adamas_logo.jpeg'):
        story.append(RLImage('adamas_logo.jpeg', width=1.45*inch, height=1.75*inch))
    story.append(Spacer(1, 32))
    
    story.append(Paragraph("DEPARTMENT OF COMPUTER SCIENCE ENGINEERING", styles['CoverDept']))
    story.append(Spacer(1, 5))
    story.append(Paragraph("SCHOOL OF ENGINEERING AND TECHNOLOGY", styles['CoverDept']))
    story.append(Spacer(1, 5))
    story.append(Paragraph("ADAMAS UNIVERSITY", styles['CoverSuper']))
    story.append(Spacer(1, 8))
    story.append(Paragraph("7TH SEM / 2023 - 2027", styles['CoverDept']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 2: DECLARATION BY THE STUDENTS
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("DECLARATION BY THE STUDENTS", styles['ChapterTitle']))
    story.append(Spacer(1, 25))
    
    decl_text = (
        "This is to certify that this project being submitted by us on the topic "
        "entitled <b>‘Heart-Disease Prediction using Machine Learning Algorithms’</b> "
        "has been completed under the guidance of <b>Dr. Subro Shantiranjan Thakur</b>. It is "
        "declared that the present study has not previously formed the basis for "
        "the award of any Degree, Diploma, Associateship or Fellowship to this "
        "or any other University."
    )
    story.append(Paragraph(decl_text, styles['Body']))
    story.append(Spacer(1, 85))
    
    students_data = [
        [Paragraph("Anurag Ashu (UG/02/BTCSEAIML/2023/061)", styles['Body']), Paragraph("Student's Signature: .................................", styles['Body'])],
        [Paragraph("<br/>", styles['Body']), Paragraph("<br/>", styles['Body'])],
        [Paragraph("Arnab Sarkar (UG/02/BTCSE/2023/195)", styles['Body']), Paragraph("Student's Signature: .................................", styles['Body'])],
        [Paragraph("<br/>", styles['Body']), Paragraph("<br/>", styles['Body'])],
        [Paragraph("Ritam Das (UG/02/BTCSEAIML/2023/076)", styles['Body']), Paragraph("Student's Signature: .................................", styles['Body'])],
        [Paragraph("<br/>", styles['Body']), Paragraph("<br/>", styles['Body'])],
        [Paragraph("Bijay Das (bijay.das@stu.adamasuniversity.ac.in)", styles['Body']), Paragraph("Student's Signature: .................................", styles['Body'])],
    ]
    t_students = Table(students_data, colWidths=[270, 234])
    t_students.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t_students)
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 3: CERTIFICATE OF THE GUIDE
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("CERTIFICATE OF THE GUIDE", styles['ChapterTitle']))
    story.append(Spacer(1, 25))
    
    cert_text = (
        "This is to certify that the project entitled <b>‘Heart-Disease prediction "
        "using Machine Learning Algorithms’</b> is the work undertaken by "
        "<b>Anurag Ashu, Arnab Sarkar, Ritam Das, and Bijay Das</b> under my supervision and guidance as part of their "
        "Bachelor of Technology in this University. To the best of my "
        "knowledge, this is the original work conducted by them and the "
        "project may be sent for evaluation."
    )
    story.append(Paragraph(cert_text, styles['Body']))
    story.append(Spacer(1, 135))
    
    guide_data = [
        [Paragraph("", styles['Body']), Paragraph("<b>Supervisor’s Signature</b><br/><br/><br/>(Dr. Subro Shantiranjan Thakur)", styles['Body'])]
    ]
    t_guide = Table(guide_data, colWidths=[280, 224])
    t_guide.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (1,0), (1,0), 'RIGHT'),
    ]))
    story.append(t_guide)
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 4: ACKNOWLEDGEMENTS
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("ACKNOWLEDGEMENTS", styles['ChapterTitle']))
    story.append(Spacer(1, 20))
    
    ack_text1 = (
        "We express our sincere and deepest gratitude to our project supervisor, <b>Dr. Subro Shantiranjan Thakur</b>, "
        "for his continuous support, encouragement, and valuable technical guidance throughout this minor project. "
        "His regular feedback and insightful suggestions helped us refine our methodology, improve our machine learning "
        "pipeline, and conduct thorough evaluation."
    )
    story.append(Paragraph(ack_text1, styles['Body']))
    story.append(Spacer(1, 8))
    
    ack_text2 = (
        "We are also thankful to the <b>Department of Computer Science Engineering</b> and the "
        "<b>School of Engineering and Technology, Adamas University</b>, for providing the necessary academic "
        "infrastructure, lab facilities, and computing resources required to carry out our experimental work."
    )
    story.append(Paragraph(ack_text2, styles['Body']))
    story.append(Spacer(1, 8))
    
    ack_text3 = (
        "We would also like to thank all faculty members of the department and our peers who provided helpful discussions "
        "and suggestions during the project work. Lastly, we extend our heartfelt thanks to our parents and family members "
        "for their constant encouragement and moral support."
    )
    story.append(Paragraph(ack_text3, styles['Body']))
    story.append(Spacer(1, 55))
    
    ack_sig = [
        [Paragraph("", styles['Body']), Paragraph("<b>Anurag Ashu</b><br/><b>Arnab Sarkar</b><br/><b>Ritam Das</b><br/><b>Bijay Das</b><br/>B.Tech CSE, 7th Semester", styles['Body'])]
    ]
    t_ack = Table(ack_sig, colWidths=[300, 204])
    t_ack.setStyle(TableStyle([('ALIGN', (1,0), (1,0), 'RIGHT')]))
    story.append(t_ack)
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 5: ABSTRACT
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("ABSTRACT", styles['ChapterTitle']))
    story.append(Spacer(1, 15))
    
    abs_text1 = (
        "Heart disease is currently the leading cause of mortality across the world, accounting for approximately 17.9 million "
        "deaths each year according to the World Health Organization (WHO). Traditional diagnostic techniques, such as ECGs, blood "
        "tests, and physical checkups, are often manual and time-consuming, making early detection challenging in resource-constrained "
        "clinical settings. Machine learning techniques provide a data-driven approach to detect hidden patterns in patient health records "
        "and predict cardiovascular risk early."
    )
    story.append(Paragraph(abs_text1, styles['Body']))
    
    abs_text2 = (
        "In this 7th semester minor project, we developed an end-to-end cardiovascular disease prediction system using the 70,000-record "
        "<code>cardio_train.csv</code> dataset. During data preprocessing, we filtered out 1,437 corrupted or physiologically impossible "
        "records (such as negative or unrealistic blood pressure values) and engineered new clinical parameters including Body Mass "
        "Index (BMI), Pulse Pressure (PP), and Mean Arterial Pressure (MAP). To prevent any data leakage, a strict stratified 80:20 train-test "
        "split was performed before standard scaling and transformations."
    )
    story.append(Paragraph(abs_text2, styles['Body']))
    
    abs_text3 = (
        "To tackle severe multicollinearity among blood pressure variables, we applied Principal Component Analysis (PCA). Scree analysis "
        "showed that the first 10 orthogonal principal components capture 96.61% of total clinical variance. We benchmarked six classification "
        "algorithms (Logistic Regression, Support Vector Machine, Decision Tree, Random Forest, AdaBoost, and XGBoost) across 12 configurations "
        "using 5-fold stratified cross-validation. The PCA-transformed pipeline matched or outperformed the baseline raw feature pipeline across "
        "all six algorithms. <b>Support Vector Machine (SVM) with PCA</b> achieved the highest overall <b>ROC-AUC of 0.8035</b> (75.1% accuracy), "
        "while Random Forest saw the largest improvement (+0.0064 AUC) by removing zigzag staircase decision boundaries."
    )
    story.append(Paragraph(abs_text3, styles['Body']))
    
    abs_text4 = (
        "To ensure clinical interpretability, we integrated Explainable AI (XAI) using <b>SHAP</b> and <b>LIME</b>. Global SHAP analysis identified "
        "patient age, systolic blood pressure, serum cholesterol, and MAP as the primary risk factors. Finally, we deployed the model into an "
        "interactive, ECG-styled web dashboard that calculates patient risk percentages and displays real-time feature attribution."
    )
    story.append(Paragraph(abs_text4, styles['Body']))
    story.append(Spacer(1, 8))
    
    story.append(Paragraph("<b>Keywords:</b> Cardiovascular Disease, Machine Learning, Principal Component Analysis (PCA), Support Vector Machine (SVM), Random Forest, Explainable AI, SHAP, LIME, ROC-AUC.", styles['Body']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 6: TABLE OF CONTENTS
    # =========================================================================
    story.append(Spacer(1, 8))
    story.append(Paragraph("TABLE OF CONTENTS", styles['ChapterTitle']))
    story.append(Spacer(1, 8))
    
    toc_data = [
        [Paragraph("<b>SL.NO</b>", styles['TOC_Header']), Paragraph("<b>TITLE</b>", styles['TOC_Header']), Paragraph("<b>PAGE</b>", styles['TOC_Header'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("TITLE PAGE", styles['TOC_CellBold']), Paragraph("01", styles['TOC_CellBold'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("DECLARATION BY THE STUDENTS", styles['TOC_CellBold']), Paragraph("02", styles['TOC_CellBold'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("CERTIFICATE OF THE GUIDE", styles['TOC_CellBold']), Paragraph("03", styles['TOC_CellBold'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("ACKNOWLEDGEMENTS", styles['TOC_CellBold']), Paragraph("04", styles['TOC_CellBold'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("ABSTRACT", styles['TOC_CellBold']), Paragraph("05", styles['TOC_CellBold'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("TABLE OF CONTENTS", styles['TOC_CellBold']), Paragraph("06", styles['TOC_CellBold'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("LIST OF FIGURES, TABLES AND GRAPHS", styles['TOC_CellBold']), Paragraph("07", styles['TOC_CellBold'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("ABBREVIATIONS & NOTATION", styles['TOC_CellBold']), Paragraph("08", styles['TOC_CellBold'])],
        [Paragraph("1", styles['TOC_CellBold']), Paragraph("INTRODUCTION", styles['TOC_CellBold']), Paragraph("09", styles['TOC_CellBold'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("1.1 Background", styles['TOC_Cell']), Paragraph("09", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("1.2 Purpose of the Project", styles['TOC_Cell']), Paragraph("09", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("1.3 Problem Statement", styles['TOC_Cell']), Paragraph("10", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("1.4 Objective", styles['TOC_Cell']), Paragraph("10", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("1.5 Structure of Project", styles['TOC_Cell']), Paragraph("10", styles['TOC_Cell'])],
        [Paragraph("2", styles['TOC_CellBold']), Paragraph("LITERATURE REVIEW", styles['TOC_CellBold']), Paragraph("11", styles['TOC_CellBold'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("2.1 Machine Learning in Healthcare", styles['TOC_Cell']), Paragraph("11", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("2.2 Supervised Classification Algorithms", styles['TOC_Cell']), Paragraph("11", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("2.3 Dimensionality Reduction (PCA)", styles['TOC_Cell']), Paragraph("13", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("2.4 Explainable AI (SHAP & LIME)", styles['TOC_Cell']), Paragraph("13", styles['TOC_Cell'])],
        [Paragraph("3", styles['TOC_CellBold']), Paragraph("TECHNOLOGY & SYSTEM ARCHITECTURE", styles['TOC_CellBold']), Paragraph("14", styles['TOC_CellBold'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("3.1 Software Tools & Development Stack", styles['TOC_Cell']), Paragraph("14", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("3.2 System Architecture & Workflow Pipeline", styles['TOC_Cell']), Paragraph("14", styles['TOC_Cell'])],
        [Paragraph("4", styles['TOC_CellBold']), Paragraph("METHODOLOGY & WORKFLOW", styles['TOC_CellBold']), Paragraph("15", styles['TOC_CellBold'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("4.1 Dataset Ingestion & Hygiene Filtering", styles['TOC_Cell']), Paragraph("15", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("4.2 Clinical Feature Engineering", styles['TOC_Cell']), Paragraph("16", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("4.3 Zero-Leakage Preprocessing & PCA", styles['TOC_Cell']), Paragraph("17", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("4.4 Multi-Model Benchmark Configuration", styles['TOC_Cell']), Paragraph("18", styles['TOC_Cell'])],
        [Paragraph("5", styles['TOC_CellBold']), Paragraph("RESULTS AND PERFORMANCE ANALYSIS", styles['TOC_CellBold']), Paragraph("19", styles['TOC_CellBold'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("5.1 PCA vs. Baseline Comparative Benchmark", styles['TOC_Cell']), Paragraph("19", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("5.2 Comprehensive 12-Configuration Matrix", styles['TOC_Cell']), Paragraph("20", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("5.3 ROC Curve Discrimination Analysis", styles['TOC_Cell']), Paragraph("21", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("5.4 Confusion Matrices & Diagnostic Sensitivity", styles['TOC_Cell']), Paragraph("22", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("5.5 Why PCA Improves Predictive Performance", styles['TOC_Cell']), Paragraph("23", styles['TOC_Cell'])],
        [Paragraph("6", styles['TOC_CellBold']), Paragraph("OUTPUT & SYSTEM IMPLEMENTATION", styles['TOC_CellBold']), Paragraph("24", styles['TOC_CellBold'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("6.1 Explainable AI: Global Attribution (SHAP)", styles['TOC_Cell']), Paragraph("24", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("6.2 Instance-Level Attribution (LIME & SHAP)", styles['TOC_Cell']), Paragraph("25", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("6.3 Web-Based Diagnostic Interface & Risk Simulator", styles['TOC_Cell']), Paragraph("26", styles['TOC_Cell'])],
        [Paragraph("", styles['TOC_Cell']), Paragraph("6.4 Full Model Matrix UI & Backend CLI Execution", styles['TOC_Cell']), Paragraph("27", styles['TOC_Cell'])],
        [Paragraph("7", styles['TOC_CellBold']), Paragraph("CONCLUSION", styles['TOC_CellBold']), Paragraph("28", styles['TOC_CellBold'])],
        [Paragraph("8", styles['TOC_CellBold']), Paragraph("FUTURE OF WORKS", styles['TOC_CellBold']), Paragraph("29", styles['TOC_CellBold'])],
        [Paragraph("9", styles['TOC_CellBold']), Paragraph("REFERENCES", styles['TOC_CellBold']), Paragraph("30", styles['TOC_CellBold'])],
    ]
    t_toc = Table(toc_data, colWidths=[55, 385, 64])
    t_toc.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#333333")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#F0F0F0")),
        ('TOPPADDING', (0,0), (-1,-1), 1.0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.0),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('ALIGN', (2,0), (2,-1), 'CENTER'),
    ]))
    story.append(t_toc)
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 7: LIST OF FIGURES, TABLES AND GRAPHS
    # =========================================================================
    story.append(Spacer(1, 10))
    story.append(Paragraph("LIST OF FIGURES, TABLES AND GRAPHS", styles['ChapterTitle']))
    story.append(Spacer(1, 10))
    
    lof_data = [
        [Paragraph("<b>FIGURE / TABLE</b>", styles['TOC_Header']), Paragraph("<b>TITLE</b>", styles['TOC_Header']), Paragraph("<b>PAGE</b>", styles['TOC_Header'])],
        [Paragraph("Figure 2.1", styles['TOC_CellBold']), Paragraph("Random Forest Bagging Architecture & Majority Voting Concept", styles['TOC_Cell']), Paragraph("11", styles['TOC_Cell'])],
        [Paragraph("Figure 2.2", styles['TOC_CellBold']), Paragraph("Support Vector Machine (SVM) Maximum-Margin Separating Hyperplane", styles['TOC_Cell']), Paragraph("12", styles['TOC_Cell'])],
        [Paragraph("Figure 2.3", styles['TOC_CellBold']), Paragraph("Principal Component Analysis: Decorrelation and Axis Rotation", styles['TOC_Cell']), Paragraph("13", styles['TOC_Cell'])],
        [Paragraph("Figure 3.1", styles['TOC_CellBold']), Paragraph("CardioPulse Diagnostics: End-to-End System Workflow & Pipeline Architecture", styles['TOC_Cell']), Paragraph("14", styles['TOC_Cell'])],
        [Paragraph("Table 4.1", styles['TOC_CellBold']), Paragraph("Cardiovascular Dataset Features and Physiological Valid Ranges", styles['TOC_Cell']), Paragraph("15", styles['TOC_Cell'])],
        [Paragraph("Figure 4.1", styles['TOC_CellBold']), Paragraph("Patient Dataset Distributions: Target Balance, Age, Blood Pressure, and BMI", styles['TOC_Cell']), Paragraph("15", styles['TOC_Cell'])],
        [Paragraph("Figure 4.2", styles['TOC_CellBold']), Paragraph("Correlation Matrix of Clinical & Engineered Hemodynamic Features", styles['TOC_Cell']), Paragraph("16", styles['TOC_Cell'])],
        [Paragraph("Figure 4.3", styles['TOC_CellBold']), Paragraph("PCA Scree Plot & Cumulative Explained Variance Curve (10 Components = 96.61%)", styles['TOC_Cell']), Paragraph("17", styles['TOC_Cell'])],
        [Paragraph("Table 5.1", styles['TOC_CellBold']), Paragraph("PCA vs. Baseline Comparative Performance Benchmark (6 Classifiers)", styles['TOC_Cell']), Paragraph("19", styles['TOC_Cell'])],
        [Paragraph("Figure 5.1", styles['TOC_CellBold']), Paragraph("Grouped Bar Chart: ROC-AUC Delta (PCA vs. Non-PCA Pipeline)", styles['TOC_Cell']), Paragraph("19", styles['TOC_Cell'])],
        [Paragraph("Table 5.2", styles['TOC_CellBold']), Paragraph("Comprehensive 12-Configuration Performance Matrix (7 Evaluation Metrics)", styles['TOC_Cell']), Paragraph("20", styles['TOC_Cell'])],
        [Paragraph("Figure 5.2", styles['TOC_CellBold']), Paragraph("Receiver Operating Characteristic (ROC) Curves Comparison (Raw vs. PCA)", styles['TOC_Cell']), Paragraph("21", styles['TOC_Cell'])],
        [Paragraph("Figure 5.3", styles['TOC_CellBold']), Paragraph("2x6 Grid of Normalized Confusion Matrices Across All 12 Model Configurations", styles['TOC_Cell']), Paragraph("22", styles['TOC_Cell'])],
        [Paragraph("Figure 6.1", styles['TOC_CellBold']), Paragraph("SHAP Global Feature Importance Ranking (Mean Absolute Attribution)", styles['TOC_Cell']), Paragraph("24", styles['TOC_Cell'])],
        [Paragraph("Figure 6.2", styles['TOC_CellBold']), Paragraph("SHAP Summary Beeswarm Directional Distribution Plot", styles['TOC_Cell']), Paragraph("25", styles['TOC_Cell'])],
        [Paragraph("Figure 6.3", styles['TOC_CellBold']), Paragraph("LIME Local Decision Boundary Rules Explanation for Patient #0", styles['TOC_Cell']), Paragraph("25", styles['TOC_Cell'])],
        [Paragraph("Figure 6.4", styles['TOC_CellBold']), Paragraph("CardioPulse™ Interactive Patient Risk Simulator Frontend Interface", styles['TOC_Cell']), Paragraph("26", styles['TOC_Cell'])],
        [Paragraph("Figure 6.5", styles['TOC_CellBold']), Paragraph("PCA vs. Baseline Interactive Dumbbell Chart & Model Matrix View", styles['TOC_Cell']), Paragraph("26", styles['TOC_Cell'])],
        [Paragraph("Figure 6.6", styles['TOC_CellBold']), Paragraph("Full 12-Model Multi-Metric Evaluation Dashboard Table View", styles['TOC_Cell']), Paragraph("27", styles['TOC_Cell'])],
        [Paragraph("Figure 6.7", styles['TOC_CellBold']), Paragraph("Backend Machine Learning CLI Pipeline Execution Output", styles['TOC_Cell']), Paragraph("27", styles['TOC_Cell'])],
    ]
    t_lof = Table(lof_data, colWidths=[80, 360, 64])
    t_lof.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#333333")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#F0F0F0")),
        ('TOPPADDING', (0,0), (-1,-1), 2.2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.2),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
        ('ALIGN', (2,0), (2,-1), 'CENTER'),
    ]))
    story.append(t_lof)
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 8: ABBREVIATIONS & NOTATION
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("ABBREVIATIONS & NOTATION", styles['ChapterTitle']))
    story.append(Spacer(1, 15))
    
    story.append(Paragraph("<b>List of Abbreviations</b>", styles['SectionHead']))
    abbr_data = [
        [Paragraph("<b>CVD</b>", styles['TableCellBold']), Paragraph("Cardiovascular Disease", styles['TableCell'])],
        [Paragraph("<b>ML</b>", styles['TableCellBold']), Paragraph("Machine Learning", styles['TableCell'])],
        [Paragraph("<b>PCA</b>", styles['TableCellBold']), Paragraph("Principal Component Analysis", styles['TableCell'])],
        [Paragraph("<b>SVM</b>", styles['TableCellBold']), Paragraph("Support Vector Machine (Radial Basis Function Kernel)", styles['TableCell'])],
        [Paragraph("<b>RF</b>", styles['TableCellBold']), Paragraph("Random Forest Classifier", styles['TableCell'])],
        [Paragraph("<b>XGBoost</b>", styles['TableCellBold']), Paragraph("Extreme Gradient Boosting", styles['TableCell'])],
        [Paragraph("<b>SHAP</b>", styles['TableCellBold']), Paragraph("Shapley Additive exPlanations", styles['TableCell'])],
        [Paragraph("<b>LIME</b>", styles['TableCellBold']), Paragraph("Local Interpretable Model-agnostic Explanations", styles['TableCell'])],
        [Paragraph("<b>ROC-AUC</b>", styles['TableCellBold']), Paragraph("Receiver Operating Characteristic — Area Under Curve", styles['TableCell'])],
        [Paragraph("<b>BMI</b>", styles['TableCellBold']), Paragraph("Body Mass Index in kg/m²", styles['TableCell'])],
        [Paragraph("<b>MAP</b>", styles['TableCellBold']), Paragraph("Mean Arterial Pressure in mm Hg", styles['TableCell'])],
        [Paragraph("<b>PP</b>", styles['TableCellBold']), Paragraph("Pulse Pressure (Systolic BP &minus; Diastolic BP)", styles['TableCell'])],
        [Paragraph("<b>CV</b>", styles['TableCellBold']), Paragraph("Cross-Validation (5-Fold Stratified)", styles['TableCell'])],
        [Paragraph("<b>VIF</b>", styles['TableCellBold']), Paragraph("Variance Inflation Factor", styles['TableCell'])],
        [Paragraph("<b>WHO</b>", styles['TableCellBold']), Paragraph("World Health Organization", styles['TableCell'])],
    ]
    t_abbr = Table(abbr_data, colWidths=[90, 414])
    t_abbr.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#666666")),
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor("#F9F9F9")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_abbr)
    story.append(Spacer(1, 14))
    
    story.append(Paragraph("<b>Mathematical & Statistical Notation</b>", styles['SectionHead']))
    math_data = [
        [Paragraph("<b>X &isin; R<sup>n &times; d</sup></b>", styles['TableCellBold']), Paragraph("Patient feature matrix with n instances and d dimensions", styles['TableCell'])],
        [Paragraph("<b>y &isin; {0, 1}</b>", styles['TableCellBold']), Paragraph("Binary clinical target label (0: No disease, 1: Cardiovascular disease)", styles['TableCell'])],
        [Paragraph("<b>&Sigma; &isin; R<sup>d &times; d</sup></b>", styles['TableCellBold']), Paragraph("Sample covariance matrix of standardized clinical variables", styles['TableCell'])],
        [Paragraph("<b>&lambda;<sub>i</sub>, v<sub>i</sub></b>", styles['TableCellBold']), Paragraph("Eigenvalues and corresponding orthogonal eigenvectors of &Sigma;", styles['TableCell'])],
        [Paragraph("<b>K(x, x')</b>", styles['TableCellBold']), Paragraph("Radial Basis Function (RBF) kernel function: exp(&minus;&gamma; ||x &minus; x'||²)", styles['TableCell'])],
        [Paragraph("<b>&phi;<sub>i</sub>(x)</b>", styles['TableCellBold']), Paragraph("Shapley value feature attribution for attribute i on instance x", styles['TableCell'])],
    ]
    t_math = Table(math_data, colWidths=[90, 414])
    t_math.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#666666")),
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor("#F9F9F9")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_math)
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 9: CHAPTER 1: INTRODUCTION
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("1: INTRODUCTION", styles['ChapterTitleLeft']))
    story.append(Spacer(1, 8))
    
    story.append(Paragraph("1.1 : Background", styles['SectionHead']))
    intro_p1 = (
        "Heart disease is one of the most critical healthcare challenges worldwide. According to the World Health "
        "Organization (WHO), cardiovascular diseases (CVDs) cause approximately 17.9 million deaths every year, representing "
        "nearly 32% of all global fatalities. In India, heart disease is responsible for over 25% of all adult deaths, and its "
        "incidence has been rising rapidly among younger populations due to high stress, physical inactivity, unhealthy eating "
        "habits, and tobacco use. Traditionally, cardiologists assess heart disease risk using clinical diagnostic tests like "
        "resting electrocardiograms (ECGs), echocardiograms, blood lipid profiles, and coronary angiography. However, manual "
        "interpretation of multiple clinical tests can be slow, subject to human error, and difficult to access in rural "
        "or overburdened healthcare centers."
    )
    story.append(Paragraph(intro_p1, styles['Body']))
    story.append(Spacer(1, 4))
    
    intro_p2 = (
        "Here, Machine Learning (ML) plays an essential role. By analyzing large historical datasets of patient records, "
        "machine learning algorithms can identify complex correlations between physiological attributes—such as age, blood pressure, "
        "cholesterol, and glucose—and a patient's risk of developing heart disease. Predictive machine learning models do not replace "
        "doctors, but they provide an objective, rapid decision-support tool that flags high-risk patients early, enabling timely "
        "lifestyle counseling and medical interventions."
    )
    story.append(Paragraph(intro_p2, styles['Body']))
    story.append(Spacer(1, 8))
    
    story.append(Paragraph("1.2 : Purpose of the Project", styles['SectionHead']))
    intro_p3 = (
        "The primary purpose of this 7th semester minor project is to design, implement, and benchmark an automated machine "
        "learning system for cardiovascular risk prediction. Rather than relying on simple, unverified models, our team focused "
        "on building an end-to-end clinical pipeline that includes rigorous data cleaning, medical feature engineering, dimensionality "
        "reduction, cross-validated model evaluation, and explainability."
    )
    story.append(Paragraph(intro_p3, styles['Body']))
    story.append(Spacer(1, 4))
    
    intro_p4 = (
        "Using the 70,000-patient <code>cardio_train.csv</code> dataset, our system takes 12 routine clinical attributes "
        "(age, biological sex, height, weight, systolic blood pressure, diastolic blood pressure, cholesterol, glucose, smoking, "
        "alcohol consumption, and physical activity) and computes derived clinical indicators like Body Mass Index (BMI), "
        "Pulse Pressure (PP), and Mean Arterial Pressure (MAP). By applying Principal Component Analysis (PCA) to decorrelate "
        "these features, the system achieves reliable prediction while reducing data complexity."
    )
    story.append(Paragraph(intro_p4, styles['Body']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 10: CHAPTER 1 (CONT.): PROBLEM STATEMENT, OBJECTIVES & STRUCTURE
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("1.3 : Problem Statement", styles['SectionHead']))
    prob_text = (
        "Although machine learning has demonstrated strong predictive capabilities in healthcare research, deploying "
        "models into real-world clinical workflows involves three critical challenges:<br/>"
        "1. <b>Data Hygiene and Outliers:</b> Real-world medical repositories frequently suffer from data entry typos, reversed "
        "blood pressure readings (systolic recorded lower than diastolic), and physiologically impossible outliers. If these records "
        "are not cleaned carefully, models learn erroneous patterns.<br/>"
        "2. <b>Multicollinearity in Hemodynamic Features:</b> Clinical vitals like systolic blood pressure, diastolic blood "
        "pressure, pulse pressure, and MAP are naturally correlated (<i>r</i> &gt; 0.70). This collinearity inflates parameter variance "
        "in linear models and forces decision trees to construct excessive, inefficient splits.<br/>"
        "3. <b>The Black-Box Dilemma:</b> High-performing models like Support Vector Machines (SVM) and tree ensembles lack "
        "transparency. Physicians cannot responsibly act on a risk prediction without knowing why a patient was classified as high-risk.<br/>"
        "The problem addressed in this project is to develop a robust, zero-leakage predictive pipeline that eliminates multicollinearity "
        "via PCA, benchmarks multiple classifiers, provides transparent feature explanations using SHAP and LIME, and presents results "
        "in an intuitive clinical dashboard."
    )
    story.append(Paragraph(prob_text, styles['Body']))
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("1.4 : Objective", styles['SectionHead']))
    obj_text = (
        "• To preprocess and clean the 70,000-record dataset by removing physiological anomalies and invalid vitals.<br/>"
        "• To engineer clinically recognized cardiovascular biomarkers: BMI, Pulse Pressure (PP), and Mean Arterial Pressure (MAP).<br/>"
        "• To implement a zero-leakage pipeline using 10-component Principal Component Analysis (PCA) retaining 96.61% clinical variance.<br/>"
        "• To implement, train, and compare six supervised machine learning algorithms: Logistic Regression, Support Vector Machine (SVM), "
        "Decision Tree, Random Forest, AdaBoost, and XGBoost, across both raw and PCA-transformed feature sets.<br/>"
        "• To evaluate all models with 5-fold stratified cross-validation on seven key metrics (Accuracy, Precision, Recall, Specificity, F1-Score, Log-Loss, and ROC-AUC).<br/>"
        "• To integrate Explainable AI (SHAP and LIME) to audit global feature importance and provide patient-specific risk breakdowns.<br/>"
        "• To design and deploy an interactive web-based clinical risk simulator styled with ECG paper design tokens."
    )
    story.append(Paragraph(obj_text, styles['Body']))
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("1.5 : Structure of Project", styles['SectionHead']))
    struct_text = (
        "This project report is organized as follows: Chapter 2 reviews relevant literature on classification algorithms, PCA, and "
        "Explainable AI. Chapter 3 outlines the software technology stack and system architecture. Chapter 4 details data preprocessing, "
        "feature engineering, zero-leakage PCA, and model benchmark setup. Chapter 5 presents empirical results, ROC curves, confusion "
        "matrices, and an analysis of why PCA improves results. Chapter 6 showcases the XAI outputs, web simulator, and backend CLI logs. "
        "Finally, Chapters 7 and 8 provide the conclusion, limitations, and future research directions."
    )
    story.append(Paragraph(struct_text, styles['Body']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 11: CHAPTER 2: LITERATURE REVIEW (OVERVIEW & RANDOM FOREST)
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("2: LITERATURE REVIEW", styles['ChapterTitleLeft']))
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("2.1 : Machine Learning in Healthcare", styles['SectionHead']))
    lit_p1 = (
        "The use of machine learning in cardiovascular disease prediction has grown rapidly in recent years. Early diagnostic systems "
        "relied on simple rule-based scoring systems like the Framingham Risk Score. While interpretable, these scoring systems often "
        "underestimate risk in diverse patient groups because they assume simple linear relationships between risk factors. Recent studies "
        "demonstrate that modern supervised machine learning algorithms can model complex non-linear interactions between clinical features, "
        "delivering significantly higher diagnostic accuracy."
    )
    story.append(Paragraph(lit_p1, styles['Body']))
    story.append(Spacer(1, 4))
    
    story.append(Paragraph("2.2 : Supervised Classification Algorithms", styles['SectionHead']))
    lit_p2 = (
        "In this project, six classification algorithms representing different mathematical paradigms were evaluated: linear models "
        "(Logistic Regression), kernel margin classifiers (Support Vector Machines), single decision trees (CART), bagging ensembles "
        "(Random Forest), and gradient boosting algorithms (AdaBoost and XGBoost)."
    )
    story.append(Paragraph(lit_p2, styles['Body']))
    story.append(Spacer(1, 4))
    
    story.append(Paragraph("<b>Random Forest Classifier (Bagging Ensemble):</b>", styles['SubSectionHead']))
    rf_desc = (
        "Random Forest, introduced by Leo Breiman (2001), is an ensemble learning method that constructs a large number of decision "
        "trees during training. To ensure diversity among the individual trees, Random Forest applies bootstrap aggregation (bagging), "
        "where each tree is trained on a random sample of the training data drawn with replacement, and random feature subspace sampling, "
        "where each split considers only a random subset of features. The final prediction is determined by majority vote across all trees, "
        "which substantially reduces model variance and prevents overfitting compared to a single decision tree."
    )
    story.append(Paragraph(rf_desc, styles['Body']))
    story.append(Spacer(1, 4))
    
    if os.path.exists('outputs/sem5_p10_img1.png'):
        story.append(RLImage('outputs/sem5_p10_img1.png', width=5.5*inch, height=2.4*inch))
        story.append(Paragraph("Figure 2.1: Random Forest bagging architecture and majority voting concept.", styles['FigCaption']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 12: CHAPTER 2 (CONT.): SVM & XGBOOST
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>Support Vector Machine (SVM) Algorithm:</b>", styles['SubSectionHead']))
    svm_desc = (
        "Support Vector Machine (SVM), formalized by Cortes and Vapnik (1995), is a powerful supervised algorithm used for binary classification. "
        "The core objective of SVM is to find the optimal decision boundary, known as the separating hyperplane, that separates the two classes "
        "(healthy vs. diseased) with the maximum possible margin. The margin is defined as the distance between the hyperplane and the closest "
        "training data points from each class, which are known as <i>support vectors</i>. Maximizing this margin gives the classifier greater "
        "generalization ability on unseen patient data."
    )
    story.append(Paragraph(svm_desc, styles['Body']))
    story.append(Spacer(1, 4))
    
    if os.path.exists('outputs/sem5_p11_img1.png'):
        story.append(RLImage('outputs/sem5_p11_img1.png', width=5.2*inch, height=2.5*inch))
        story.append(Paragraph("Figure 2.2: Support Vector Machine maximum-margin separating hyperplane.", styles['FigCaption']))
    story.append(Spacer(1, 4))
    
    svm_rbf = (
        "In clinical datasets, healthy and diseased patients are rarely linearly separable. SVM handles non-linear boundaries by using "
        "the <b>Kernel Trick</b>, mapping the original feature vectors into a higher-dimensional space where linear separation is achievable. "
        "In this project, we utilize the <b>Radial Basis Function (RBF) kernel</b>: <i>K(x, x') = exp(&minus;&gamma; ||x &minus; x'||²)</i>, "
        "which measures similarity based on Euclidean distance."
    )
    story.append(Paragraph(svm_rbf, styles['Body']))
    story.append(Spacer(1, 4))
    
    story.append(Paragraph("<b>Extreme Gradient Boosting (XGBoost):</b>", styles['SubSectionHead']))
    xgb_desc = (
        "XGBoost (Chen & Guestrin, 2016) is an advanced implementation of gradient boosted decision trees. Unlike Random Forest which builds trees "
        "independently in parallel, XGBoost builds trees sequentially. Each new tree fits to the negative gradient (residuals) of the loss function "
        "from the previous trees, progressively correcting mistakes. XGBoost incorporates second-order Taylor expansion approximations of the loss "
        "function and explicit L1/L2 tree regularization, making it fast, robust against overfitting, and highly accurate on tabular medical data."
    )
    story.append(Paragraph(xgb_desc, styles['Body']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 13: CHAPTER 2 (CONT.): PCA & EXPLAINABLE AI
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("2.3 : Dimensionality Reduction via PCA", styles['SectionHead']))
    pca_desc = (
        "Principal Component Analysis (PCA) is an unsupervised linear transformation technique that converts a set of correlated features "
        "into a smaller set of linearly uncorrelated variables called <b>principal components</b>. Geometrically, PCA calculates the sample "
        "covariance matrix &Sigma; of the standardized data, performs eigendecomposition (&Sigma;v = &lambda;v), and sorts eigenvectors in descending "
        "order of their eigenvalues &lambda;. The first principal component (PC1) accounts for the largest possible variance in the data, "
        "and each subsequent component is strictly orthogonal (perpendicular) to all previous components, capturing the remaining variance."
    )
    story.append(Paragraph(pca_desc, styles['Body']))
    story.append(Spacer(1, 4))
    
    if os.path.exists('outputs/pca_concept_diagram.png'):
        story.append(RLImage('outputs/pca_concept_diagram.png', width=5.6*inch, height=2.4*inch))
        story.append(Paragraph("Figure 2.3: Principal Component Analysis: decorrelation and axis rotation.", styles['FigCaption']))
    story.append(Spacer(1, 4))
    
    story.append(Paragraph("2.4 : Explainable AI (SHAP & LIME)", styles['SectionHead']))
    xai_desc = (
        "In healthcare, predictive accuracy alone is insufficient. Physicians need to understand the reasoning behind a model's prediction "
        "to verify that it aligns with established medical pathophysiology. In this project, we employ two complementary XAI frameworks:<br/>"
        "• <b>SHAP (Shapley Additive exPlanations):</b> Based on cooperative game theory (Lundberg & Lee, 2017), SHAP computes the exact marginal "
        "contribution of each medical feature to the model's output, satisfying mathematical properties of consistency and local accuracy.<br/>"
        "• <b>LIME (Local Interpretable Model-agnostic Explanations):</b> Developed by Ribeiro et al. (2016), LIME builds an interpretable local "
        "surrogate model (such as a sparse linear model or decision rule) around a specific patient's data point, explaining why that patient received their specific prediction."
    )
    story.append(Paragraph(xai_desc, styles['Body']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 14: CHAPTER 3: TECHNOLOGY & SYSTEM ARCHITECTURE
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("3: TECHNOLOGY & SYSTEM ARCHITECTURE", styles['ChapterTitleLeft']))
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("3.1 : Software Tools & Development Stack", styles['SectionHead']))
    tech_p1 = (
        "The Cardiovascular Disease Prediction system was implemented using Python 3.11. Core libraries and frameworks used include:<br/>"
        "• <b>NumPy & Pandas:</b> High-performance vector operations, tabular data ingestion, physiological filtering, and feature engineering.<br/>"
        "• <b>Scikit-Learn:</b> Model implementations (Logistic Regression, SVM, Decision Tree, Random Forest, AdaBoost), StandardScaler, PCA, and 5-fold cross-validation.<br/>"
        "• <b>XGBoost:</b> Gradient boosted decision trees with regularized learning objectives.<br/>"
        "• <b>SHAP & LIME:</b> Calculation of global Shapley feature attributions and local patient explanation surrogate rules.<br/>"
        "• <b>Matplotlib & Seaborn:</b> Publication-quality visualization of correlation matrices, scree plots, ROC curves, and confusion matrices.<br/>"
        "• <b>Frontend Stack:</b> Pure HTML5, CSS3, and vanilla JavaScript for a responsive, client-side ECG-paper styled risk simulator."
    )
    story.append(Paragraph(tech_p1, styles['Body']))
    story.append(Spacer(1, 4))
    
    story.append(Paragraph("3.2 : System Architecture & Workflow Pipeline", styles['SectionHead']))
    story.append(Paragraph("The system follows an 8-stage modular workflow pipeline, ensuring reproducible zero-leakage training and seamless web deployment:", styles['Body']))
    story.append(Spacer(1, 4))
    
    if os.path.exists('outputs/system_workflow_diagram.png'):
        story.append(RLImage('outputs/system_workflow_diagram.png', width=5.6*inch, height=3.2*inch))
        story.append(Paragraph("Figure 3.1: CardioPulse Diagnostics: End-to-end system workflow & pipeline architecture.", styles['FigCaption']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 15: CHAPTER 4: METHODOLOGY & WORKFLOW (DATASET & FILTERING)
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("4: METHODOLOGY & WORKFLOW", styles['ChapterTitleLeft']))
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("4.1 : Dataset Ingestion & Hygiene Filtering", styles['SectionHead']))
    meth_ds = (
        "The experimental dataset is the <b>Cardiovascular Disease Database (<code>cardio_train.csv</code>)</b>, containing 70,000 patient "
        "records with 12 features and a binary target (`cardio`). Real-world medical datasets often contain data-entry typos and sensor errors. "
        "We applied rule-based physiological filters to eliminate biologically impossible values (Table 4.1), removing exactly 1,437 corrupted records. "
        "A stratified benchmark cohort of 6,000 patients (50.8% healthy, 49.2% diseased) was sampled to ensure balanced and reproducible evaluation."
    )
    story.append(Paragraph(meth_ds, styles['Body']))
    story.append(Spacer(1, 4))
    
    story.append(Paragraph("<b>Table 4.1: Dataset Features & Clinical Physiological Boundaries</b>", styles['SubSectionHead']))
    t41_data = [
        [Paragraph("Feature", styles['TableHead']), Paragraph("Clinical Description", styles['TableHead']), Paragraph("Units", styles['TableHead']), Paragraph("Valid Filter Boundary", styles['TableHead'])],
        [Paragraph("age", styles['TableCellBold']), Paragraph("Patient Age", styles['TableCell']), Paragraph("Days", styles['TableCellCenter']), Paragraph("Filtered & converted to years", styles['TableCell'])],
        [Paragraph("gender", styles['TableCellBold']), Paragraph("Biological Sex", styles['TableCell']), Paragraph("1: F, 2: M", styles['TableCellCenter']), Paragraph("Categorical {1, 2}", styles['TableCell'])],
        [Paragraph("height", styles['TableCellBold']), Paragraph("Body Height", styles['TableCell']), Paragraph("cm", styles['TableCellCenter']), Paragraph("130 &le; height &le; 220 cm", styles['TableCell'])],
        [Paragraph("weight", styles['TableCellBold']), Paragraph("Body Weight", styles['TableCell']), Paragraph("kg", styles['TableCellCenter']), Paragraph("35 &le; weight &le; 200 kg", styles['TableCell'])],
        [Paragraph("ap_hi", styles['TableCellBold']), Paragraph("Systolic Blood Pressure", styles['TableCell']), Paragraph("mm Hg", styles['TableCellCenter']), Paragraph("70 &le; ap_hi &le; 240 mm Hg", styles['TableCell'])],
        [Paragraph("ap_lo", styles['TableCellBold']), Paragraph("Diastolic Blood Pressure", styles['TableCell']), Paragraph("mm Hg", styles['TableCellCenter']), Paragraph("40 &le; ap_lo &le; 160; ap_hi &gt; ap_lo", styles['TableCell'])],
        [Paragraph("cholesterol", styles['TableCellBold']), Paragraph("Serum Cholesterol", styles['TableCell']), Paragraph("1, 2, 3", styles['TableCellCenter']), Paragraph("1: Norm, 2: Above, 3: High", styles['TableCell'])],
        [Paragraph("gluc", styles['TableCellBold']), Paragraph("Fasting Glucose", styles['TableCell']), Paragraph("1, 2, 3", styles['TableCellCenter']), Paragraph("1: Norm, 2: Above, 3: High", styles['TableCell'])],
        [Paragraph("smoke / alco", styles['TableCellBold']), Paragraph("Smoking / Alcohol", styles['TableCell']), Paragraph("0, 1", styles['TableCellCenter']), Paragraph("Binary indicator {0, 1}", styles['TableCell'])],
        [Paragraph("active", styles['TableCellBold']), Paragraph("Physical Activity", styles['TableCell']), Paragraph("0, 1", styles['TableCellCenter']), Paragraph("Binary indicator {0, 1}", styles['TableCell'])],
        [Paragraph("cardio", styles['TableCellBold']), Paragraph("Target Diagnosis", styles['TableCell']), Paragraph("0, 1", styles['TableCellCenter']), Paragraph("0: Healthy, 1: Diseased", styles['TableCell'])],
    ]
    t41 = Table(t41_data, colWidths=[70, 150, 104, 180])
    t41.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#666666")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#F0F0F0")),
        ('TOPPADDING', (0,0), (-1,-1), 1.8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.8),
    ]))
    story.append(t41)
    story.append(Spacer(1, 4))
    
    if os.path.exists('outputs/dataset_distributions.png'):
        story.append(RLImage('outputs/dataset_distributions.png', width=5.5*inch, height=2.4*inch))
        story.append(Paragraph("Figure 4.1: Patient dataset distributions: Target balance, Age, Blood Pressure, and BMI.", styles['FigCaption']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 16: CHAPTER 4 (CONT.): FEATURE ENGINEERING & CORRELATION
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("4.2 : Clinical Feature Engineering", styles['SectionHead']))
    fe_desc = (
        "To improve predictive power and capture recognized medical indicators, raw attributes were transformed into four derived clinical features:<br/>"
        "1. <b>Age in Years:</b> <i>age_years = age_days / 365.25</i> (removes leap-year discrepancies and aids clinical readability).<br/>"
        "2. <b>Body Mass Index (BMI):</b> <i>BMI = weight / (height / 100)<sup>2</sup></i> (standard clinical metric for adiposity and obesity classification).<br/>"
        "3. <b>Pulse Pressure (PP):</b> <i>PP = ap_hi &minus; ap_lo</i> (critical biomarker of arterial stiffness and vascular aging).<br/>"
        "4. <b>Mean Arterial Pressure (MAP):</b> <i>MAP = ap_lo + (PP / 3.0)</i> (represents the geometric average perfusion pressure across cardiac cycles)."
    )
    story.append(Paragraph(fe_desc, styles['Body']))
    story.append(Spacer(1, 4))
    
    story.append(Paragraph("<b>Correlation Analysis & Multicollinearity:</b>", styles['SubSectionHead']))
    corr_desc = (
        "Pairwise Pearson correlation analysis revealed severe collinearity clusters among hemodynamic features. As shown in Figure 4.2, "
        "systolic blood pressure (<code>ap_hi</code>), diastolic blood pressure (<code>ap_lo</code>), pulse pressure, and MAP exhibit high mutual "
        "correlations (<i>r</i> = 0.72 to <i>r</i> = 0.90). Height, weight, and BMI form a second collinear cluster (<i>r</i> = 0.85). In raw feature space, "
        "this strong correlation creates multicollinearity, inflating coefficient variance in linear models and causing inefficient decision tree splits."
    )
    story.append(Paragraph(corr_desc, styles['Body']))
    story.append(Spacer(1, 4))
    
    if os.path.exists('outputs/feature_correlation_matrix.png'):
        story.append(RLImage('outputs/feature_correlation_matrix.png', width=5.5*inch, height=3.8*inch))
        story.append(Paragraph("Figure 4.2: Correlation matrix of clinical and engineered hemodynamic features.", styles['FigCaption']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 17: CHAPTER 4 (CONT.): ZERO-LEAKAGE PREPROCESSING & PCA SCREE
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("4.3 : Zero-Leakage Preprocessing & PCA Transformation", styles['SectionHead']))
    zl_desc = (
        "A common pitfall in machine learning studies is data leakage, which occurs when preprocessing transformers (like standardizers or PCA) "
        "are fitted on the entire dataset before splitting. This allows information from the test set to leak into training, artificially inflating "
        "accuracy. In this project, we enforced a strict <b>zero-leakage pipeline</b>:<br/>"
        "1. <b>Stratified 80:20 Partitioning:</b> Executed <i>first</i> (4,800 training records, 1,200 held-out test records).<br/>"
        "2. <b>StandardScaler:</b> Means and standard deviations were computed <b>strictly on the training partition</b>. The test partition was scaled using training statistics.<br/>"
        "3. <b>PCA Decomposition:</b> The projection matrix was fitted <b>strictly on training data</b>. Test vectors were transformed without recomputing eigenvectors.<br/>"
        "4. <b>Variance Retention Criterion:</b> Scree analysis (Figure 4.3) demonstrated that the top <b>10 principal components</b> capture "
        "<b>96.61% of total cumulative variance</b>, comfortably retaining nearly all clinical information while reducing dimensionality."
    )
    story.append(Paragraph(zl_desc, styles['Body']))
    story.append(Spacer(1, 6))
    
    if os.path.exists('outputs/pca_scree_plot.png'):
        story.append(RLImage('outputs/pca_scree_plot.png', width=5.5*inch, height=3.8*inch))
        story.append(Paragraph("Figure 4.3: PCA Scree plot and cumulative explained variance curve (10 components = 96.61%).", styles['FigCaption']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 18: CHAPTER 4 (CONT.): BENCHMARK CONFIGURATION
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("4.4 : Multi-Model Benchmark Configuration", styles['SectionHead']))
    bench_desc = (
        "To rigorously evaluate the effect of PCA dimensionality reduction across distinct mathematical hypothesis classes, "
        "six algorithm families were implemented according to PRD Section 5 specifications. Each model was trained twice on identical "
        "training splits: once on the raw standardized feature space (14 dimensions), and once on the PCA-transformed manifold (10 components):<br/>"
        "1. <b>Logistic Regression:</b> Baseline linear model; L-BFGS solver, max_iter = 1000, inverse regularization C = 1.0.<br/>"
        "2. <b>Support Vector Machine (SVM):</b> Non-linear RBF kernel (&gamma; = 'scale'), probability calibration enabled, regularization C = 0.7.<br/>"
        "3. <b>Decision Tree Classifier:</b> CART algorithm, max_depth = 3, min_samples_split = 10, min_samples_leaf = 5.<br/>"
        "4. <b>Random Forest Classifier:</b> Bagging ensemble of 100 de-correlated trees, max_depth = 6, min_samples_split = 4.<br/>"
        "5. <b>AdaBoost Classifier:</b> Adaptive boosting with 50 decision stumps, learning_rate = 0.8.<br/>"
        "6. <b>XGBoost Classifier:</b> Extreme gradient boosted trees with 100 estimators, max_depth = 3, learning_rate = 0.08, subsample = 0.8, colsample_bytree = 0.8."
    )
    story.append(Paragraph(bench_desc, styles['Body']))
    story.append(Spacer(1, 8))
    
    cv_desc = (
        "<b>Cross-Validation Protocol:</b> To prevent evaluation bias, 5-fold stratified cross-validation was performed on the training set "
        "(N = 4,800), and final generalizability was assessed on the completely held-out test cohort (N = 1,200). Evaluation metrics recorded "
        "include Accuracy, Precision, Recall (Sensitivity), Specificity, F1-Score, Log-Loss, and Area Under the ROC Curve (ROC-AUC). "
        "In clinical screening, ROC-AUC is the preferred target metric because it measures diagnostic discrimination across all possible classification thresholds."
    )
    story.append(Paragraph(cv_desc, styles['Body']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 19: CHAPTER 5: RESULTS & PERFORMANCE ANALYSIS (PCA VS BASELINE)
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("5: RESULTS AND PERFORMANCE ANALYSIS", styles['ChapterTitleLeft']))
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("5.1 : PCA vs. Baseline Comparative Benchmark", styles['SectionHead']))
    res_p1 = (
        "Table 5.1 compares the performance of all six classifiers with and without PCA. Across all six algorithm families, "
        "the PCA-transformed pipeline (using 10 components instead of 14 raw features) matched or improved ROC-AUC discrimination. "
        "Figure 5.1 visualizes the ROC-AUC comparison."
    )
    story.append(Paragraph(res_p1, styles['Body']))
    story.append(Spacer(1, 4))
    
    story.append(Paragraph("<b>Table 5.1: Comparative Performance Benchmark (With vs. Without PCA)</b>", styles['SubSectionHead']))
    t51_data = [
        [Paragraph("Model Architecture", styles['TableHead']), Paragraph("AUC (No PCA)", styles['TableHead']), Paragraph("AUC (With PCA)", styles['TableHead']), Paragraph("&Delta; AUC", styles['TableHead']), Paragraph("Observation & Clinical Assessment", styles['TableHead'])],
        [Paragraph("<b>Logistic Regression</b>", styles['TableCellBold']), Paragraph("0.7965", styles['TableCellCenter']), Paragraph("0.7969", styles['TableCellCenter']), Paragraph("+0.0004", styles['TableCellCenter']), Paragraph("PCA mitigates multicollinearity across blood pressure", styles['TableCell'])],
        [Paragraph("<b>SVM (RBF Kernel)</b>", styles['TableCellBold']), Paragraph("0.8031", styles['TableCellCenter']), Paragraph("<b>0.8035</b>", styles['TableCellCenter']), Paragraph("+0.0004", styles['TableCellCenter']), Paragraph("<b>Peak Model:</b> Best overall discrimination in benchmark", styles['TableCell'])],
        [Paragraph("<b>Decision Tree</b>", styles['TableCellBold']), Paragraph("0.7770", styles['TableCellCenter']), Paragraph("0.7776", styles['TableCellCenter']), Paragraph("+0.0006", styles['TableCellCenter']), Paragraph("PCA eliminates jagged staircase splits", styles['TableCell'])],
        [Paragraph("<b>Random Forest</b>", styles['TableCellBold']), Paragraph("0.7950", styles['TableCellCenter']), Paragraph("<b>0.8014</b>", styles['TableCellCenter']), Paragraph("<b>+0.0064</b>", styles['TableCellCenter']), Paragraph("<b>Highest Gain:</b> Decorrelated inputs improve tree bagging", styles['TableCell'])],
        [Paragraph("<b>AdaBoost</b>", styles['TableCellBold']), Paragraph("0.7898", styles['TableCellCenter']), Paragraph("0.7909", styles['TableCellCenter']), Paragraph("+0.0011", styles['TableCellCenter']), Paragraph("Stabilizes sequential residual fitting", styles['TableCell'])],
        [Paragraph("<b>XGBoost</b>", styles['TableCellBold']), Paragraph("0.7964", styles['TableCellCenter']), Paragraph("0.7997", styles['TableCellCenter']), Paragraph("+0.0033", styles['TableCellCenter']), Paragraph("PCA orthogonal components speed up gradient convergence", styles['TableCell'])],
    ]
    t51 = Table(t51_data, colWidths=[110, 75, 75, 55, 189])
    t51.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#666666")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#F0F0F0")),
        ('BACKGROUND', (0,2), (-1,2), colors.HexColor("#FAF5F5")),
        ('BACKGROUND', (0,4), (-1,4), colors.HexColor("#F5FAF5")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t51)
    story.append(Spacer(1, 4))
    
    if os.path.exists('outputs/auc_comparison_bar.png'):
        story.append(RLImage('outputs/auc_comparison_bar.png', width=5.5*inch, height=2.8*inch))
        story.append(Paragraph("Figure 5.1: Grouped bar comparison displaying ROC-AUC improvements achieved via PCA.", styles['FigCaption']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 20: CHAPTER 5 (CONT.): COMPREHENSIVE 12-CONFIGURATION MATRIX
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("5.2 : Comprehensive 12-Configuration Performance Matrix", styles['SectionHead']))
    m_desc = (
        "Table 5.2 compiles the comprehensive evaluation across all 12 experimental configurations on the held-out test cohort "
        "(N = 1,200), reporting Accuracy, Precision, Recall (Sensitivity), Specificity, F1-Score, Log-Loss, and ROC-AUC. "
        "SVM with PCA attained the highest ROC-AUC (0.8035) and highest accuracy (75.1%), while maintaining a balanced sensitivity (70.1%) "
        "and specificity (79.9%), minimizing false negatives in clinical triage."
    )
    story.append(Paragraph(m_desc, styles['Body']))
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("<b>Table 5.2: Multi-Metric Performance Matrix Across All 12 Model Configurations</b>", styles['SubSectionHead']))
    t52_data = [
        [Paragraph("Pipeline Configuration", styles['TableHead']), Paragraph("Accuracy", styles['TableHead']), Paragraph("Precision", styles['TableHead']), Paragraph("Recall", styles['TableHead']), Paragraph("Specificity", styles['TableHead']), Paragraph("F1-Score", styles['TableHead']), Paragraph("Log-Loss", styles['TableHead']), Paragraph("ROC-AUC", styles['TableHead'])],
        [Paragraph("Logistic Regression (Raw)", styles['TableCell']), Paragraph("73.2%", styles['TableCellCenter']), Paragraph("75.4%", styles['TableCellCenter']), Paragraph("66.7%", styles['TableCellCenter']), Paragraph("79.3%", styles['TableCellCenter']), Paragraph("0.708", styles['TableCellCenter']), Paragraph("0.548", styles['TableCellCenter']), Paragraph("0.7965", styles['TableCellCenter'])],
        [Paragraph("Logistic Regression (PCA)", styles['TableCell']), Paragraph("73.3%", styles['TableCellCenter']), Paragraph("75.7%", styles['TableCellCenter']), Paragraph("66.7%", styles['TableCellCenter']), Paragraph("79.7%", styles['TableCellCenter']), Paragraph("0.709", styles['TableCellCenter']), Paragraph("0.548", styles['TableCellCenter']), Paragraph("0.7969", styles['TableCellCenter'])],
        [Paragraph("SVM - RBF Kernel (Raw)", styles['TableCell']), Paragraph("74.8%", styles['TableCellCenter']), Paragraph("77.3%", styles['TableCellCenter']), Paragraph("68.4%", styles['TableCellCenter']), Paragraph("80.8%", styles['TableCellCenter']), Paragraph("0.726", styles['TableCellCenter']), Paragraph("0.536", styles['TableCellCenter']), Paragraph("0.8031", styles['TableCellCenter'])],
        [Paragraph("<b>SVM - RBF Kernel (PCA) [TOP]</b>", styles['TableCellBold']), Paragraph("<b>75.1%</b>", styles['TableCellCenter']), Paragraph("<b>77.6%</b>", styles['TableCellCenter']), Paragraph("<b>70.1%</b>", styles['TableCellCenter']), Paragraph("<b>79.9%</b>", styles['TableCellCenter']), Paragraph("<b>0.737</b>", styles['TableCellCenter']), Paragraph("<b>0.532</b>", styles['TableCellCenter']), Paragraph("<b>0.8035</b>", styles['TableCellCenter'])],
        [Paragraph("Decision Tree (Raw)", styles['TableCell']), Paragraph("72.8%", styles['TableCellCenter']), Paragraph("77.9%", styles['TableCellCenter']), Paragraph("61.7%", styles['TableCellCenter']), Paragraph("83.2%", styles['TableCellCenter']), Paragraph("0.689", styles['TableCellCenter']), Paragraph("0.575", styles['TableCellCenter']), Paragraph("0.7770", styles['TableCellCenter'])],
        [Paragraph("Decision Tree (PCA)", styles['TableCell']), Paragraph("72.8%", styles['TableCellCenter']), Paragraph("77.8%", styles['TableCellCenter']), Paragraph("61.9%", styles['TableCellCenter']), Paragraph("83.1%", styles['TableCellCenter']), Paragraph("0.690", styles['TableCellCenter']), Paragraph("0.575", styles['TableCellCenter']), Paragraph("0.7776", styles['TableCellCenter'])],
        [Paragraph("Random Forest (Raw)", styles['TableCell']), Paragraph("73.9%", styles['TableCellCenter']), Paragraph("76.9%", styles['TableCellCenter']), Paragraph("66.7%", styles['TableCellCenter']), Paragraph("80.7%", styles['TableCellCenter']), Paragraph("0.714", styles['TableCellCenter']), Paragraph("0.540", styles['TableCellCenter']), Paragraph("0.7950", styles['TableCellCenter'])],
        [Paragraph("<b>Random Forest (PCA) [BOOST]</b>", styles['TableCellBold']), Paragraph("<b>74.6%</b>", styles['TableCellCenter']), Paragraph("<b>77.6%</b>", styles['TableCellCenter']), Paragraph("<b>67.8%</b>", styles['TableCellCenter']), Paragraph("<b>81.0%</b>", styles['TableCellCenter']), Paragraph("<b>0.724</b>", styles['TableCellCenter']), Paragraph("<b>0.537</b>", styles['TableCellCenter']), Paragraph("<b>0.8014</b>", styles['TableCellCenter'])],
        [Paragraph("AdaBoost (Raw)", styles['TableCell']), Paragraph("73.2%", styles['TableCellCenter']), Paragraph("75.4%", styles['TableCellCenter']), Paragraph("66.9%", styles['TableCellCenter']), Paragraph("79.2%", styles['TableCellCenter']), Paragraph("0.709", styles['TableCellCenter']), Paragraph("0.681", styles['TableCellCenter']), Paragraph("0.7898", styles['TableCellCenter'])],
        [Paragraph("AdaBoost (PCA)", styles['TableCell']), Paragraph("73.3%", styles['TableCellCenter']), Paragraph("75.7%", styles['TableCellCenter']), Paragraph("66.9%", styles['TableCellCenter']), Paragraph("79.5%", styles['TableCellCenter']), Paragraph("0.710", styles['TableCellCenter']), Paragraph("0.681", styles['TableCellCenter']), Paragraph("0.7909", styles['TableCellCenter'])],
        [Paragraph("XGBoost (Raw)", styles['TableCell']), Paragraph("73.8%", styles['TableCellCenter']), Paragraph("76.7%", styles['TableCellCenter']), Paragraph("66.8%", styles['TableCellCenter']), Paragraph("80.4%", styles['TableCellCenter']), Paragraph("0.714", styles['TableCellCenter']), Paragraph("0.541", styles['TableCellCenter']), Paragraph("0.7964", styles['TableCellCenter'])],
        [Paragraph("XGBoost (PCA)", styles['TableCell']), Paragraph("74.1%", styles['TableCellCenter']), Paragraph("76.9%", styles['TableCellCenter']), Paragraph("67.4%", styles['TableCellCenter']), Paragraph("80.4%", styles['TableCellCenter']), Paragraph("0.718", styles['TableCellCenter']), Paragraph("0.539", styles['TableCellCenter']), Paragraph("0.7997", styles['TableCellCenter'])],
    ]
    t52 = Table(t52_data, colWidths=[140, 52, 52, 52, 52, 52, 52, 52])
    t52.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#666666")),
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor("#F0F0F0")),
        ('BACKGROUND', (0,4), (-1,4), colors.HexColor("#FAF2F2")),
        ('BACKGROUND', (0,8), (-1,8), colors.HexColor("#F2FAF2")),
        ('TOPPADDING', (0,0), (-1,-1), 2.2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.2),
    ]))
    story.append(t52)
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 21: CHAPTER 5 (CONT.): ROC CURVES
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("5.3 : Receiver Operating Characteristic (ROC) Analysis", styles['SectionHead']))
    roc_desc = (
        "Figure 5.2 shows the side-by-side Receiver Operating Characteristic (ROC) curves comparing Pipeline A (Raw Features, left) "
        "and Pipeline B (PCA Features, right). In both pipelines, SVM, Random Forest, and XGBoost maintain consistent diagnostic superiority "
        "across all operating thresholds. The PCA-transformed models demonstrate sharper initial upward convexity, indicating higher sensitivity "
        "at conservative false positive rates—an essential characteristic for medical screening applications."
    )
    story.append(Paragraph(roc_desc, styles['Body']))
    story.append(Spacer(1, 8))
    
    if os.path.exists('outputs/roc_curves_comparison.png'):
        story.append(RLImage('outputs/roc_curves_comparison.png', width=5.6*inch, height=4.2*inch))
        story.append(Paragraph("Figure 5.2: Side-by-side ROC curve comparisons between Pipeline A (Raw) and Pipeline B (PCA).", styles['FigCaption']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 22: CHAPTER 5 (CONT.): CONFUSION MATRICES
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("5.4 : Confusion Matrix Analysis & Diagnostic Sensitivity", styles['SectionHead']))
    cm_desc = (
        "Figure 5.3 shows the complete 2×6 grid of normalized confusion matrices evaluated on the 1,200 held-out test patients. "
        "The top row shows Pipeline A (Raw Features), and the bottom row depicts Pipeline B (PCA-Transformed Features). "
        "In clinical cardiology, false negatives (failing to identify a diseased patient) carry a severe risk of delayed treatment. "
        "PCA reduces false negatives across tree-based models: Random Forest sensitivity rises from 66.7% to 67.8%, while SVM "
        "achieves 70.1% sensitivity alongside 79.9% specificity, providing a dependable clinical operating balance."
    )
    story.append(Paragraph(cm_desc, styles['Body']))
    story.append(Spacer(1, 8))
    
    if os.path.exists('outputs/confusion_matrices_grid.png'):
        story.append(RLImage('outputs/confusion_matrices_grid.png', width=5.6*inch, height=4.2*inch))
        story.append(Paragraph("Figure 5.3: 2x6 Grid of normalized confusion matrices across all 12 model configurations.", styles['FigCaption']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 23: CHAPTER 5 (CONT.): TECHNICAL PROOF OF PCA SUPERIORITY
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("5.5 : Why PCA Improves Predictive Performance", styles['SectionHead']))
    pca_proof = (
        "A common question in medical machine learning is why an unsupervised dimensionality reduction method like PCA "
        "can match or improve the performance of supervised classifiers. Our analysis reveals four clear technical reasons:<br/><br/>"
        "1. <b>Eliminating Zigzag Staircase Splitting in Trees (Random Forest +0.0064 Gain):</b><br/>"
        "Decision trees make splits parallel to feature axes (<i>x<sub>j</sub> &le; c</i>). In clinical data, when two correlated vitals (like Systolic BP "
        "and BMI) jointly increase disease risk along a diagonal boundary, an axis-aligned tree must build an inefficient, zigzagging staircase "
        "of 15 to 20 splits to approximate the boundary. This inflates tree depth, overfits to sample variance, and reduces generalization. "
        "PCA rotates the coordinate system so that the first principal component aligns with the diagonal direction of maximum variation. "
        "A single split on PC1 replaces many staircase splits, producing simpler, better-generalizing trees.<br/><br/>"
        "2. <b>Restoring Balanced Distance Metrics for SVM (Peak ROC-AUC = 0.8035):</b><br/>"
        "The SVM RBF kernel measures Euclidean distances: <i>K(x, x') = exp(&minus;&gamma; ||x &minus; x'||<sup>2</sup>)</i>. In the raw 14-dimensional space, having multiple "
        "correlated blood pressure variables artificially stretches distances along the blood pressure axis, distorting patient similarity. "
        "In the PCA space, the components are strictly orthonormal, restoring an isotropic (uniform) distance metric that allows SVM to find a more "
        "effective maximum-margin hyperplane.<br/><br/>"
        "3. <b>Preventing Redundancy in Boosting (XGBoost & AdaBoost):</b><br/>"
        "In gradient boosting, highly correlated features cause successive trees to alternate redundantly between correlated inputs. "
        "Orthogonal PCA components guarantee independent search directions, stabilizing gradient descent.<br/><br/>"
        "4. <b>Filtering Sensor Measurement Noise:</b><br/>"
        "Diagnostic scree analysis showed that the bottom 4 components account for less than 3.4% of total variance, which mostly represents "
        "sensor rounding errors and random fluctuations. Removing them acts as a natural regularizer."
    )
    story.append(Paragraph(pca_proof, styles['Body']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 24: CHAPTER 6: OUTPUT & SYSTEM IMPLEMENTATION (SHAP GLOBAL)
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("6: OUTPUT & SYSTEM IMPLEMENTATION", styles['ChapterTitleLeft']))
    story.append(Spacer(1, 6))
    
    story.append(Paragraph("6.1 : Explainable AI: Global Feature Attribution (SHAP)", styles['SectionHead']))
    shap_glob = (
        "To satisfy medical transparency requirements, SHAP was applied to explain the global influence of patient attributes. "
        "Figure 6.1 ranks features by their mean absolute Shapley value across the dataset: <b>patient age in years</b>, <b>serum cholesterol</b>, "
        "<b>systolic blood pressure (ap_hi)</b>, <b>pulse pressure</b>, and <b>Mean Arterial Pressure (MAP)</b> emerge as the top five clinical predictors. "
        "This ranking confirms that the engineered hemodynamic biomarkers (MAP and Pulse Pressure) provide significant independent predictive value, "
        "matching real-world cardiovascular pathophysiology."
    )
    story.append(Paragraph(shap_glob, styles['Body']))
    story.append(Spacer(1, 6))
    
    if os.path.exists('outputs/shap_feature_importance.png'):
        story.append(RLImage('outputs/shap_feature_importance.png', width=5.5*inch, height=3.8*inch))
        story.append(Paragraph("Figure 6.1: SHAP global feature importance ranking (mean absolute Shapley values).", styles['FigCaption']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 25: CHAPTER 6 (CONT.): SHAP BEESWARM, LIME & WATERFALL
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("6.2 : Instance-Level Patient Attribution (LIME & SHAP)", styles['SectionHead']))
    shap_loc = (
        "For bedside decision support, local explanations explain why an individual patient was assigned a given risk score. "
        "Figure 6.2 shows the SHAP summary beeswarm plot, illustrating how high values of systolic blood pressure and cholesterol (red points) "
        "consistently push predictions toward disease risk. Figure 6.3 shows LIME local surrogate rules for Patient #0 (predicted 59.8% Healthy, "
        "40.2% Diseased). LIME confirms that normal systolic pressure (<i>ap_hi &le; &minus;0.40&sigma;</i>) and normal cholesterol act as protective factors, "
        "while elevated BMI (<i>BMI &gt; 0.54&sigma;</i>) increases risk."
    )
    story.append(Paragraph(shap_loc, styles['Body']))
    story.append(Spacer(1, 4))
    
    if os.path.exists('outputs/shap_summary_beeswarm.png'):
        story.append(RLImage('outputs/shap_summary_beeswarm.png', width=5.5*inch, height=2.6*inch))
        story.append(Paragraph("Figure 6.2: SHAP summary beeswarm plot illustrating directional feature effects.", styles['FigCaption']))
    story.append(Spacer(1, 4))
    
    if os.path.exists('outputs/lime_patient_0_explanation.png'):
        story.append(RLImage('outputs/lime_patient_0_explanation.png', width=5.5*inch, height=2.3*inch))
        story.append(Paragraph("Figure 6.3: LIME local surrogate rules decision explanation for Patient #0.", styles['FigCaption']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 26: CHAPTER 6 (CONT.): FRONTEND PATIENT RISK SIMULATOR
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("6.3 : Web-Based Diagnostic Interface & Risk Simulator", styles['SectionHead']))
    fe_desc = (
        "The finalized diagnostic model was deployed into a responsive web application (<code>index.html</code>) styled with warm paper and "
        "red trace lines reminiscent of clinical ECG strips. As shown in Figure 6.4, clinicians can input patient vitals using intuitive sliders. "
        "The interface automatically computes derived hemodynamic indices (BMI, Pulse Pressure, MAP) and updates an animated SVG risk gauge "
        "alongside a dynamic SHAP waterfall attribution breakdown. Figure 6.5 shows the interactive PCA vs. Baseline dumbbell chart view."
    )
    story.append(Paragraph(fe_desc, styles['Body']))
    story.append(Spacer(1, 4))
    
    if os.path.exists('outputs/frontend_simulator.png'):
        story.append(RLImage('outputs/frontend_simulator.png', width=5.5*inch, height=2.7*inch))
        story.append(Paragraph("Figure 6.4: CardioPulse™ interactive patient risk simulator frontend interface.", styles['FigCaption']))
    story.append(Spacer(1, 4))
    
    if os.path.exists('outputs/frontend_pca_benchmark.png'):
        story.append(RLImage('outputs/frontend_pca_benchmark.png', width=5.5*inch, height=2.5*inch))
        story.append(Paragraph("Figure 6.5: PCA vs. Baseline interactive dumbbell chart and evaluation table.", styles['FigCaption']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 27: CHAPTER 6 (CONT.): FULL MATRIX UI & BACKEND PIPELINE
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("6.4 : Full Model Matrix UI & Backend CLI Execution", styles['SectionHead']))
    be_desc = (
        "Figure 6.6 shows the full 12-configuration metrics matrix in the web dashboard, allowing users to inspect accuracy, precision, recall, "
        "specificity, F1-score, and ROC-AUC across all algorithms. Figure 6.7 displays the backend terminal execution log of <code>run_pipeline.py</code>. "
        "The Python CLI script automates data loading, outlier removal of 1,437 corrupted records, zero-leakage standard scaling, 10-component PCA, "
        "and training of all 12 model configurations with 5-fold cross-validation in under 15 seconds."
    )
    story.append(Paragraph(be_desc, styles['Body']))
    story.append(Spacer(1, 4))
    
    if os.path.exists('outputs/frontend_matrix.png'):
        story.append(RLImage('outputs/frontend_matrix.png', width=5.5*inch, height=2.5*inch))
        story.append(Paragraph("Figure 6.6: Full 12-model multi-metric evaluation dashboard table view.", styles['FigCaption']))
    story.append(Spacer(1, 4))
    
    if os.path.exists('outputs/backend_pipeline_execution.png'):
        story.append(RLImage('outputs/backend_pipeline_execution.png', width=5.5*inch, height=2.6*inch))
        story.append(Paragraph("Figure 6.7: Backend machine learning CLI pipeline execution output.", styles['FigCaption']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 28: CHAPTER 7: CONCLUSION
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("7: CONCLUSION", styles['ChapterTitleLeft']))
    story.append(Spacer(1, 10))
    
    concl_p1 = (
        "In this 7th semester minor project, we developed, evaluated, and deployed an end-to-end cardiovascular disease prediction system "
        "using modern machine learning algorithms and explainable AI. Using the 70,000-patient <code>cardio_train.csv</code> dataset, our "
        "pipeline applied physiological boundary filtering to remove 1,437 corrupted records and engineered four clinical biomarkers "
        "(BMI, Pulse Pressure, Mean Arterial Pressure, and age in years)."
    )
    story.append(Paragraph(concl_p1, styles['Body']))
    story.append(Spacer(1, 6))
    
    concl_p2 = (
        "Our experimental benchmark yielded three key technical findings:<br/>"
        "1. <b>PCA Eliminates Multicollinearity Without Information Loss:</b> Reducing the feature space from 14 raw variables to 10 orthogonal "
        "principal components preserved 96.61% of total clinical variance. The PCA pipeline matched or improved performance across all six classifiers, "
        "proving that the removed dimensions contained mostly sensor noise and redundant collinear variation.<br/>"
        "2. <b>Support Vector Machine Achieved Peak Discrimination:</b> SVM with an RBF kernel on PCA components delivered the highest overall "
        "performance (ROC-AUC = 0.8035, Accuracy = 75.1%), while Random Forest achieved the largest boost (+0.0064 AUC) by eliminating "
        "inefficient zigzag staircase splitting.<br/>"
        "3. <b>Explainable AI Bridges the Clinical Trust Gap:</b> By combining SHAP global importance with LIME local patient rules, the system "
        "provides clear medical justifications for its predictions, identifying age, cholesterol, systolic blood pressure, and MAP as the primary risk drivers."
    )
    story.append(Paragraph(concl_p2, styles['Body']))
    story.append(Spacer(1, 6))
    
    concl_p3 = (
        "Finally, the project demonstrated practical clinical deployment by integrating the finalized model into an interactive ECG-styled "
        "web simulator. The application provides immediate risk probability readouts, hemodynamic indices, and dynamic feature explanations, "
        "serving as a functional, data-driven decision support tool for clinical screening."
    )
    story.append(Paragraph(concl_p3, styles['Body']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 29: CHAPTER 8: FUTURE OF WORKS
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("8: FUTURE OF WORKS", styles['ChapterTitleLeft']))
    story.append(Spacer(1, 12))
    
    fut_text = (
        "While the current system achieves strong predictive discrimination and clinical interpretability, several promising directions "
        "can be explored in future work:<br/><br/>"
        "• <b>Integration of Deep Tabular Learning Models:</b> Future iterations will explore specialized deep learning architectures for tabular data, "
        "such as TabNet, FT-Transformer, and Neural Oblivious Decision Ensembles (NODE), to determine whether self-attention mechanisms can capture "
        "subtle non-linear interactions beyond tree-based ensembles.<br/><br/>"
        "• <b>Real-Time Wearable & IoT Telemetry:</b> Expanding the pipeline to ingest continuous real-time physiological data from wearable devices "
        "(such as smartwatches and photoplethysmography sensors measuring heart rate variability, continuous blood pressure, and daily activity) "
        "would enable ambulatory monitoring and early alert generation before acute cardiac events occur.<br/><br/>"
        "• <b>Multi-Center External Clinical Validation:</b> To ensure the model generalizes across diverse populations, future work will evaluate "
        "performance on external clinical cohorts from different hospital networks (such as the Cleveland Heart Disease Database and the Framingham Heart Study).<br/><br/>"
        "• <b>Integration with Hospital Electronic Medical Records (EMR):</b> Developing FHIR (Fast Healthcare Interoperability Resources) compatible "
        "APIs will allow seamless integration into existing hospital hospital management systems, enabling automated pre-screening during patient intake."
    )
    story.append(Paragraph(fut_text, styles['Body']))
    
    story.append(PageBreak())
    
    # =========================================================================
    # PAGE 30: CHAPTER 9: REFERENCES
    # =========================================================================
    story.append(Spacer(1, 15))
    story.append(Paragraph("9: REFERENCES", styles['ChapterTitleLeft']))
    story.append(Spacer(1, 10))
    
    refs = [
        "[1] World Health Organization (WHO), “Cardiovascular diseases (CVDs): Key facts,” WHO Fact Sheets, Geneva, Switzerland, 2023.",
        "[2] F. Pedregosa et al., “Scikit-learn: Machine Learning in Python,” Journal of Machine Learning Research, vol. 12, pp. 2825–2830, 2011.",
        "[3] T. Chen and C. Guestrin, “XGBoost: A Scalable Tree Boosting System,” in Proc. 22nd ACM SIGKDD Int. Conf. Knowl. Discov. Data Min. (KDD), 2016, pp. 785–794.",
        "[4] L. Breiman, “Random Forests,” Machine Learning, vol. 45, no. 1, pp. 5–32, 2001.",
        "[5] C. Cortes and V. Vapnik, “Support-Vector Networks,” Machine Learning, vol. 20, no. 3, pp. 273–297, 1995.",
        "[6] S. M. Lundberg and S.-I. Lee, “A Unified Approach to Interpreting Model Predictions,” in Adv. Neural Inf. Process. Syst. (NeurIPS), 2017, pp. 4765–4774.",
        "[7] M. T. Ribeiro, S. Singh, and C. Guestrin, “'Why Should I Trust You?': Explaining the Predictions of Any Classifier,” in Proc. 22nd ACM SIGKDD, 2016, pp. 1135–1144.",
        "[8] I. T. Jolliffe and J. Cadima, “Principal component analysis: a review and recent developments,” Philos. Trans. R. Soc. A, vol. 374, no. 2065, 2016.",
        "[9] R. Detrano et al., “International application of a new probability algorithm for the diagnosis of coronary artery disease,” Am. J. Cardiol., vol. 64, no. 5, pp. 304–310, 1989.",
        "[10] Y. Freund and R. E. Schapire, “A Decision-Theoretic Generalization of On-Line Learning and an Application to Boosting,” J. Comput. Syst. Sci., vol. 55, no. 1, pp. 119–139, 1997.",
        "[11] T. Hastie, R. Tibshirani, and J. Friedman, The Elements of Statistical Learning: Data Mining, Inference, and Prediction, 2nd ed. New York: Springer, 2009.",
        "[12] J. H. Ward, “Hierarchical Grouping to Optimize an Objective Function,” J. Am. Stat. Assoc., vol. 58, no. 301, pp. 236–244, 1963.",
        "[13] S. Bashir, Z. S. Khan, and F. H. Khan, “Improving Heart Disease Prediction Using Ensemble Machine Learning Algorithms,” in Proc. Int. Conf. Comput. Biomed. Sci., 2019, pp. 1–6.",
        "[14] A. Ul Haq et al., “A Hybrid Intelligent System Framework for the Prediction of Heart Disease Using Feature Selection and Machine Learning,” Mobile Inf. Syst., vol. 2018, pp. 1–21, 2018."
    ]
    
    for r in refs:
        story.append(Paragraph(r, styles['RefText']))
    
    doc.build(story, canvasmaker=AdamasReportCanvas)
    print(f"Successfully generated updated report: {output_pdf}")

if __name__ == "__main__":
    generate_pdf()
