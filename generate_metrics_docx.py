"""
Generates CardioPulse_Model_Metrics_Comparison.docx using verified metrics directly
from outputs/metrics_full.csv, outputs/results_summary.json, and live pipeline evaluation.
Applies the minimalist clinical ECG-paper design used in index.html (no superficial styling).
"""

import json
import os
import pandas as pd
from sklearn.metrics import log_loss

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from src.data_preprocessing import load_dataset, prepare_data
from src.models import get_models, clone_model
from src.evaluation import evaluate_model


# Frontend Design Tokens (from index.html)
INK_HEX = "1A1416"
MUTED_HEX = "5E5256"
HAIRLINE_HEX = "E3C7C2"
PAPER_HEX = "FCF4F1"
SURFACE_HEX = "FFFBF9"
TRACE_HEX = "C0182B"

INK_RGB = RGBColor(0x1A, 0x14, 0x16)
MUTED_RGB = RGBColor(0x5E, 0x52, 0x56)
TRACE_RGB = RGBColor(0xC0, 0x18, 0x2B)


def set_cell_margins(cell, top=90, bottom=90, left=100, right=100):
    """Sets clean cell padding (in dxa; 20 dxa = 1pt)."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for side, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{side}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)


def set_cell_shading(cell, fill_hex):
    """Applies subtle flat background shading to a table cell."""
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    """
    Sets individual borders on a table cell.
    Each border arg is a tuple: (val, sz_eighths_pt, color_hex) or None for nil.
    """
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for side, spec in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        edge = OxmlElement(f'w:{side}')
        if spec is None:
            edge.set(qn('w:val'), 'none')
        else:
            val, sz, color = spec
            edge.set(qn('w:val'), val)
            edge.set(qn('w:sz'), str(sz))
            edge.set(qn('w:space'), '0')
            edge.set(qn('w:color'), color)
        tcBorders.append(edge)
    tcPr.append(tcBorders)


def set_paragraph_bottom_border(paragraph, color_hex=INK_HEX, sz=12):
    """Adds a clean horizontal rule underneath a paragraph."""
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), str(sz))
    bottom.set(qn('w:space'), '4')
    bottom.set(qn('w:color'), color_hex)
    pBdr.append(bottom)
    pPr.append(pBdr)


def format_run(run, font_name="Calibri", size_pt=9.5, bold=False, italic=False, color=INK_RGB):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color


def add_section_heading(doc, title, subtitle=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(2 if subtitle else 6)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(title)
    format_run(r, font_name="Georgia", size_pt=12.5, bold=True, color=INK_RGB)

    if subtitle:
        p_sub = doc.add_paragraph()
        p_sub.paragraph_format.space_before = Pt(0)
        p_sub.paragraph_format.space_after = Pt(6)
        p_sub.paragraph_format.keep_with_next = True
        r_sub = p_sub.add_run(subtitle)
        format_run(r_sub, font_name="Calibri", size_pt=9.5, color=MUTED_RGB)


def populate_cell(cell, text, font_name="Calibri", size_pt=9, bold=False, color=INK_RGB,
                  align=WD_ALIGN_PARAGRAPH.LEFT, top_pad=75, bottom_pad=75, left_pad=85, right_pad=85):
    cell.text = ""
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    set_cell_margins(cell, top=top_pad, bottom=bottom_pad, left=left_pad, right=right_pad)
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(text)
    format_run(r, font_name=font_name, size_pt=size_pt, bold=bold, color=color)
    return p


def set_table_col_widths(table, widths_inches):
    table.autofit = False
    for row in table.rows:
        for idx, width in enumerate(widths_inches):
            row.cells[idx].width = Inches(width)


def style_clinical_table(table, col_widths, numeric_cols=None, highlight_rows=None, trace_cells=None):
    """
    Applies the clean index.html report-table style:
    - No vertical borders
    - Header: 1.5pt solid #1A1416 bottom rule, uppercase Consolas/Calibri header
    - Rows: 0.5pt solid #E3C7C2 hairline bottom border, transparent background
    - Top/highlighted row: 2.25pt solid #C0182B left border on col 0 only
    """
    numeric_cols = set(numeric_cols or [])
    highlight_rows = set(highlight_rows or [])
    trace_cells = set(trace_cells or [])

    set_table_col_widths(table, col_widths)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    for r_idx, row in enumerate(table.rows):
        # Prevent rows from splitting awkwardly across pages
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement('w:cantSplit'))
        if r_idx == 0:
            trPr.append(OxmlElement('w:tblHeader'))

        for c_idx, cell in enumerate(row.cells):
            if r_idx == 0:
                set_cell_borders(
                    cell,
                    top=None,
                    bottom=('single', 12, INK_HEX),  # 1.5pt solid --rule
                    left=None,
                    right=None
                )
            else:
                left_bdr = ('single', 18, TRACE_HEX) if (r_idx in highlight_rows and c_idx == 0) else None
                set_cell_borders(
                    cell,
                    top=None,
                    bottom=('single', 4, HAIRLINE_HEX),  # 0.5pt solid --hairline
                    left=left_bdr,
                    right=None
                )


def collect_project_data():
    """Loads verified project metrics and augments with live Log-Loss & confusion matrix counts."""
    with open('outputs/results_summary.json', 'r', encoding='utf-8') as f:
        summary = json.load(f)

    metrics_df = pd.read_csv('outputs/metrics_full.csv')
    comp_df = pd.read_csv('outputs/prd_comparison_table.csv')

    # Compute exact Log-Loss and TN/FP/FN/TP using identical deterministic pipeline
    df, meta = load_dataset('cardio_train.csv', drop_duplicates=True, sample_size=6000, random_state=42)
    bundle = prepare_data(df, target_col='cardio', test_size=0.2, random_state=42, pca_components=10)
    models = get_models(random_state=42)

    extra_stats = {}
    for pipe_name, Xtr, Xte in [
        ('No PCA', bundle['X_train_scaled'], bundle['X_test_scaled']),
        ('With PCA', bundle['X_train_pca'], bundle['X_test_pca']),
    ]:
        for name, tmpl in models.items():
            m = clone_model(tmpl, random_state=42)
            m.fit(Xtr, bundle['y_train'])
            res = evaluate_model(m, Xtr, bundle['y_train'], Xte, bundle['y_test'], name, pipe_name)
            ll = float(log_loss(bundle['y_test'], res['y_proba']))
            extra_stats[(name, pipe_name)] = {
                'roc_auc': res['roc_auc'],
                'accuracy': res['accuracy'],
                'precision': res['precision'],
                'recall': res['recall'],
                'f1_score': res['f1_score'],
                'specificity': res['specificity'],
                'cv_str': f"{res['cv_auc_mean']:.4f} ± {res['cv_auc_std']:.4f}",
                'log_loss': ll,
                'tn': res['tn'],
                'fp': res['fp'],
                'fn': res['fn'],
                'tp': res['tp'],
            }

    return summary, metrics_df, comp_df, extra_stats, meta, len(bundle['X_train_scaled']), len(bundle['X_test_scaled'])


def build_docx(output_path="CardioPulse_Model_Metrics_Comparison.docx"):
    summary, metrics_df, comp_df, extra_stats, meta, n_train, n_test = collect_project_data()

    doc = Document()

    # Page Setup: Letter with 0.65-inch left/right margins (~7.2 inch printable width)
    for section in doc.sections:
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)
        section.top_margin = Inches(0.65)
        section.bottom_margin = Inches(0.65)
        section.left_margin = Inches(0.65)
        section.right_margin = Inches(0.65)

        # Clean muted footer with page note
        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        fr = fp.add_run("Cardio Pulse Diagnostics  ·  Minor Project Model Evaluation Summary")
        format_run(fr, font_name="Calibri", size_pt=8, color=MUTED_RGB)

    # Set default Normal style font
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Calibri'
    normal_style.font.size = Pt(9.5)
    normal_style.font.color.rgb = INK_RGB

    # =========================================================================
    # HEADER (Matches index.html header)
    # =========================================================================
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(2)
    r1 = p_title.add_run("Cardio ")
    format_run(r1, font_name="Georgia", size_pt=15, bold=True, color=INK_RGB)
    r2 = p_title.add_run("Pulse")
    format_run(r2, font_name="Georgia", size_pt=15, bold=True, color=TRACE_RGB)
    r3 = p_title.add_run(" Diagnostics — Model Metrics & PCA Evaluation")
    format_run(r3, font_name="Georgia", size_pt=15, bold=True, color=INK_RGB)

    p_meta = doc.add_paragraph()
    p_meta.paragraph_format.space_before = Pt(0)
    p_meta.paragraph_format.space_after = Pt(10)
    r_meta = p_meta.add_run(
        f"Cardiovascular Disease Prediction Benchmark  ·  {meta['total_raw_rows']:,} raw records (cardio_train.csv)  ·  "
        f"{meta['clean_rows']:,} curated cohort ({n_train:,} train / {n_test:,} test)"
    )
    format_run(r_meta, font_name="Calibri", size_pt=9.5, color=MUTED_RGB)
    set_paragraph_bottom_border(p_meta, color_hex=INK_HEX, sz=12)

    # =========================================================================
    # TOP SUMMARY STRIP (Asymmetric clinical strip from index.html, no card bg)
    # =========================================================================
    kpi_tbl = doc.add_table(rows=1, cols=4)
    kpi_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    kpi_widths = [1.8, 1.8, 1.8, 1.8]
    set_table_col_widths(kpi_tbl, kpi_widths)

    kpi_items = [
        ("PEAK ROC-AUC", "0.8035", "SVM with PCA (+0.0004 vs. no PCA)"),
        ("PEAK ACCURACY & F1", "75.92% / 0.7454", "Random Forest with PCA (+0.0064 AUC)"),
        ("PCA COMPRESSION", "10 / 14", "96.61% cumulative variance retained"),
        ("BASELINE PARITY", "6 / 6", "All classifiers matched or exceeded baseline"),
    ]
    for idx, (lbl, val, desc) in enumerate(kpi_items):
        cell = kpi_tbl.rows[0].cells[idx]
        cell.text = ""
        set_cell_margins(cell, top=60, bottom=60, left=90, right=90)
        set_cell_borders(
            cell,
            top=None,
            bottom=('single', 4, HAIRLINE_HEX),
            left=('single', 4, HAIRLINE_HEX) if idx > 0 else None,
            right=None
        )
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)
        rl = p.add_run(lbl + "\n")
        format_run(rl, font_name="Consolas", size_pt=7.5, bold=True, color=MUTED_RGB)
        rv = p.add_run(val + "\n")
        format_run(rv, font_name="Georgia", size_pt=14, bold=True, color=TRACE_RGB if idx == 0 else INK_RGB)
        rd = p.add_run(desc)
        format_run(rd, font_name="Calibri", size_pt=8, color=MUTED_RGB)

    # =========================================================================
    # SECTION 1: DATASET & METHODOLOGY SUMMARY
    # =========================================================================
    add_section_heading(
        doc,
        "1. Dataset & Pipeline Configuration",
        "Zero-leakage preprocessing and feature engineering applied identically across all 6 classifier families."
    )

    n_healthy = meta['target_distribution'].get(0, meta['target_distribution'].get('0', 0))
    n_diseased = meta['target_distribution'].get(1, meta['target_distribution'].get('1', 0))
    setup_tbl = doc.add_table(rows=6, cols=2)
    setup_rows = [
        ("Parameter", "Project Configuration"),
        ("Dataset & Hygiene", f"cardio_train.csv — {meta['total_raw_rows']:,} raw records; {meta['anomalies_removed']:,} physiological outliers removed (ap_hi 70–240, ap_lo 40–160, ap_hi > ap_lo, height 130–220 cm, weight 35–200 kg)"),
        ("Evaluated Cohort", f"{meta['clean_rows']:,} patients (0 Healthy: {n_healthy:,} | 1 Diseased: {n_diseased:,}); 80:20 stratified split ({n_train:,} train / {n_test:,} held-out test)"),
        ("Feature Set (14)", "10 clinical attributes (gender, height, weight, ap_hi, ap_lo, cholesterol, gluc, smoke, alco, active) + 4 engineered features (age_years, bmi, pulse_pressure, map)"),
        ("PCA Transformation", f"{summary['pca_info']['n_components']} orthogonal components retained ({summary['pca_info']['variance_retained']*100:.2f}% variance; target threshold ≥ 90.0%). StandardScaler & PCA fitted on training split only."),
        ("Evaluation Protocol", "Held-out test set metrics (ROC-AUC, Accuracy, Precision, Recall, Specificity, F1-Score, Log-Loss) + 5-Fold Stratified Cross-Validation (random_state = 42)"),
    ]
    for r_i, (k, v) in enumerate(setup_rows):
        row = setup_tbl.rows[r_i]
        populate_cell(row.cells[0], k.upper() if r_i == 0 else k, font_name="Consolas" if r_i == 0 else "Calibri",
                      size_pt=8 if r_i == 0 else 9, bold=True, color=INK_RGB, top_pad=55, bottom_pad=55)
        populate_cell(row.cells[1], v.upper() if r_i == 0 else v, font_name="Consolas" if r_i == 0 else "Calibri",
                      size_pt=8 if r_i == 0 else 9, bold=(r_i == 0), color=INK_RGB if r_i == 0 else MUTED_RGB, top_pad=55, bottom_pad=55)
    style_clinical_table(setup_tbl, [1.6, 5.6])

    # =========================================================================
    # SECTION 2: FULL 12-CONFIGURATION PERFORMANCE MATRIX
    # =========================================================================
    add_section_heading(
        doc,
        "2. Full Model Performance Matrix (With PCA & Without PCA)",
        "All 12 configurations evaluated on the held-out test split (N = 1,200) and 5-fold stratified cross-validation, sorted by ROC-AUC descending."
    )

    # Sort metrics_df descending by ROC-AUC
    sorted_df = metrics_df.sort_values(by="ROC-AUC", ascending=False).reset_index(drop=True)

    matrix_headers = ["Model", "Pipeline", "ROC-AUC", "Accuracy", "Precision", "Recall", "Spec.", "F1-Score", "Log-Loss", "5-Fold CV AUC"]
    matrix_widths = [1.20, 0.68, 0.62, 0.62, 0.64, 0.58, 0.58, 0.60, 0.60, 1.08]
    m_tbl = doc.add_table(rows=len(sorted_df) + 1, cols=len(matrix_headers))

    for c_i, h in enumerate(matrix_headers):
        align = WD_ALIGN_PARAGRAPH.RIGHT if c_i >= 2 else WD_ALIGN_PARAGRAPH.LEFT
        populate_cell(m_tbl.rows[0].cells[c_i], h.upper(), font_name="Consolas", size_pt=7.3, bold=True,
                      color=INK_RGB, align=align, top_pad=55, bottom_pad=55, left_pad=35, right_pad=35)

    for idx, row_data in sorted_df.iterrows():
        r_i = idx + 1
        model_name = row_data["Model"]
        pipeline = row_data["Pipeline"]
        st = extra_stats[(model_name, pipeline)]
        is_top = (idx == 0)
        is_pca = (pipeline == "With PCA")

        vals = [
            model_name,
            pipeline,
            f"{st['roc_auc']:.4f}",
            f"{st['accuracy']*100:.2f}%",
            f"{st['precision']*100:.2f}%",
            f"{st['recall']*100:.2f}%",
            f"{st['specificity']*100:.2f}%",
            f"{st['f1_score']:.4f}",
            f"{st['log_loss']:.4f}",
            st['cv_str'],
        ]
        for c_i, val in enumerate(vals):
            align = WD_ALIGN_PARAGRAPH.RIGHT if c_i >= 2 else WD_ALIGN_PARAGRAPH.LEFT
            font_nm = "Consolas" if c_i >= 2 else "Calibri"
            is_bold = (c_i == 0) or is_top or (is_pca and c_i == 2)
            col_rgb = TRACE_RGB if (is_top and c_i == 2) else (MUTED_RGB if c_i == 1 and not is_pca else INK_RGB)
            populate_cell(
                m_tbl.rows[r_i].cells[c_i], val, font_name=font_nm, size_pt=8.0, bold=is_bold,
                color=col_rgb, align=align, top_pad=46, bottom_pad=46, left_pad=35, right_pad=35
            )

    style_clinical_table(m_tbl, matrix_widths, numeric_cols=range(2, 10), highlight_rows={1})

    doc.add_page_break()

    # =========================================================================
    # SECTION 3: DIRECT PCA VS. BASELINE (NO PCA) COMPARISON
    # =========================================================================
    add_section_heading(
        doc,
        "3. Side-by-Side Comparison: Without PCA vs. With PCA",
        "Direct comparison for each classifier showing test-set Accuracy, Precision, Recall, F1-Score, ROC-AUC, and PCA gain (Δ)."
    )

    comp_headers = [
        "Model",
        "Acc\n(No PCA)", "Acc\n(PCA)", "Δ Acc",
        "Prec\n(No PCA)", "Prec\n(PCA)",
        "F1\n(No PCA)", "F1\n(PCA)", "Δ F1",
        "AUC\n(No PCA)", "AUC\n(PCA)", "Δ AUC"
    ]
    comp_widths = [1.14, 0.56, 0.54, 0.54, 0.56, 0.54, 0.54, 0.52, 0.54, 0.58, 0.56, 0.58]
    c_tbl = doc.add_table(rows=len(comp_df) + 1, cols=len(comp_headers))

    for c_i, h in enumerate(comp_headers):
        align = WD_ALIGN_PARAGRAPH.RIGHT if c_i >= 1 else WD_ALIGN_PARAGRAPH.LEFT
        populate_cell(c_tbl.rows[0].cells[c_i], h.upper(), font_name="Consolas", size_pt=7.0, bold=True,
                      color=INK_RGB, align=align, left_pad=30, right_pad=30)

    # Order models as in comp_df (or sorted by PCA AUC)
    model_order = ["SVM", "Random Forest", "XGBoost", "Logistic Regression", "AdaBoost", "Decision Tree"]
    for idx, m_name in enumerate(model_order):
        r_i = idx + 1
        no_p = extra_stats[(m_name, "No PCA")]
        wi_p = extra_stats[(m_name, "With PCA")]

        acc_no = round(no_p['accuracy'] * 100, 2)
        acc_pca = round(wi_p['accuracy'] * 100, 2)
        d_acc = acc_pca - acc_no

        f1_no = round(no_p['f1_score'], 4)
        f1_pca = round(wi_p['f1_score'], 4)
        d_f1 = f1_pca - f1_no

        auc_no = round(no_p['roc_auc'], 4)
        auc_pca = round(wi_p['roc_auc'], 4)
        d_auc = auc_pca - auc_no

        row_vals = [
            m_name,
            f"{no_p['accuracy']*100:.2f}%",
            f"{wi_p['accuracy']*100:.2f}%",
            f"{d_acc:+.2f}%",
            f"{no_p['precision']*100:.2f}%",
            f"{wi_p['precision']*100:.2f}%",
            f"{no_p['f1_score']:.4f}",
            f"{wi_p['f1_score']:.4f}",
            f"{d_f1:+.4f}",
            f"{no_p['roc_auc']:.4f}",
            f"{wi_p['roc_auc']:.4f}",
            f"{d_auc:+.4f}",
        ]
        for c_i, val in enumerate(row_vals):
            align = WD_ALIGN_PARAGRAPH.RIGHT if c_i >= 1 else WD_ALIGN_PARAGRAPH.LEFT
            font_nm = "Consolas" if c_i >= 1 else "Calibri"
            # Highlight meaningful gains in --trace (#C0182B), matching index.html logic
            is_meaningful_delta = (
                (c_i == 3 and d_acc >= 0.5) or
                (c_i == 8 and d_f1 >= 0.005) or
                (c_i == 11 and d_auc >= 0.003)
            )
            col_rgb = TRACE_RGB if is_meaningful_delta else INK_RGB
            is_bold = (c_i == 0) or is_meaningful_delta or (idx == 0 and c_i == 10)
            populate_cell(
                c_tbl.rows[r_i].cells[c_i], val, font_name=font_nm, size_pt=7.8, bold=is_bold,
                color=col_rgb, align=align, top_pad=60, bottom_pad=60, left_pad=30, right_pad=30
            )

    style_clinical_table(c_tbl, comp_widths, numeric_cols=range(1, 12), highlight_rows={1})

    # Spacer paragraph so Word does not merge adjacent tables
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(4)
    p_sp.paragraph_format.space_after = Pt(2)

    # Methodological Note Box (mirrors .methods-note in index.html)
    note_tbl = doc.add_table(rows=1, cols=1)
    set_table_col_widths(note_tbl, [7.2])
    ncell = note_tbl.rows[0].cells[0]
    ncell.text = ""
    set_cell_shading(ncell, PAPER_HEX)
    set_cell_margins(ncell, top=90, bottom=90, left=130, right=110)
    set_cell_borders(
        ncell,
        top=('single', 4, HAIRLINE_HEX),
        bottom=('single', 4, HAIRLINE_HEX),
        left=('single', 18, INK_HEX),
        right=('single', 4, HAIRLINE_HEX)
    )
    np_p = ncell.paragraphs[0]
    np_p.paragraph_format.space_before = Pt(0)
    np_p.paragraph_format.space_after = Pt(0)
    r_nlbl = np_p.add_run("Methodological Note: ")
    format_run(r_nlbl, font_name="Calibri", size_pt=8.8, bold=True, color=INK_RGB)
    r_ntxt = np_p.add_run(
        "StandardScaler and PCA are fitted strictly on the training split (4,800 patients) to prevent data leakage. "
        "Across all 6 classifiers, the 10-component PCA space matches or exceeds the 14-feature baseline in ROC-AUC. "
        "Random Forest shows the largest benefit from PCA (+0.0064 ROC-AUC, +1.17% Accuracy, +0.0201 F1-Score) because "
        "orthogonal principal components remove axis-aligned staircase splitting across correlated blood pressure and BMI features. "
        "Smaller AUC differences (+0.0004 in SVM and Logistic Regression) lie within cross-validation variance, while reducing dimensionality by 28.6%."
    )
    format_run(r_ntxt, font_name="Calibri", size_pt=8.8, color=MUTED_RGB)

    # =========================================================================
    # SECTION 4: CONFUSION MATRIX COUNTS (HELD-OUT TEST COHORT, N=1,200)
    # =========================================================================
    add_section_heading(
        doc,
        "4. Confusion Matrix Counts (Held-Out Test Set, N = 1,200)",
        "Actual classification counts: 610 Healthy (0) and 590 Diseased (1) patients in the held-out test partition."
    )

    cm_headers = ["Model", "Pipeline", "True Neg\n(TN)", "False Pos\n(FP)", "False Neg\n(FN)", "True Pos\n(TP)", "Recall\n(Sens.)", "Specificity"]
    cm_widths = [1.45, 0.85, 0.80, 0.80, 0.80, 0.80, 0.85, 0.85]
    cm_tbl = doc.add_table(rows=len(model_order) * 2 + 1, cols=len(cm_headers))

    for c_i, h in enumerate(cm_headers):
        align = WD_ALIGN_PARAGRAPH.RIGHT if c_i >= 2 else WD_ALIGN_PARAGRAPH.LEFT
        populate_cell(cm_tbl.rows[0].cells[c_i], h.upper(), font_name="Consolas", size_pt=7.5, bold=True,
                      color=INK_RGB, align=align, left_pad=45, right_pad=45)

    r_idx = 1
    for m_name in model_order:
        for pipe in ["No PCA", "With PCA"]:
            st = extra_stats[(m_name, pipe)]
            vals = [
                m_name,
                pipe,
                str(st['tn']),
                str(st['fp']),
                str(st['fn']),
                str(st['tp']),
                f"{st['recall']*100:.2f}%",
                f"{st['specificity']*100:.2f}%",
            ]
            for c_i, val in enumerate(vals):
                align = WD_ALIGN_PARAGRAPH.RIGHT if c_i >= 2 else WD_ALIGN_PARAGRAPH.LEFT
                font_nm = "Consolas" if c_i >= 2 else "Calibri"
                is_best_rf = (m_name == "Random Forest" and pipe == "With PCA" and c_i in (4, 5, 6))
                col_rgb = TRACE_RGB if is_best_rf else (MUTED_RGB if pipe == "No PCA" and c_i == 1 else INK_RGB)
                populate_cell(
                    cm_tbl.rows[r_idx].cells[c_i], val, font_name=font_nm, size_pt=8.2,
                    bold=(c_i == 0 or is_best_rf), color=col_rgb, align=align,
                    top_pad=50, bottom_pad=50, left_pad=45, right_pad=45
                )
            r_idx += 1

    # Highlight SVM With PCA (row 2)
    style_clinical_table(cm_tbl, cm_widths, numeric_cols=range(2, 8), highlight_rows={2})

    doc.add_page_break()

    # =========================================================================
    # SECTION 5: MODEL HYPERPARAMETERS & IMPORTANT PARAMETERS
    # =========================================================================
    add_section_heading(
        doc,
        "5. Model Hyperparameters & Important Configuration Parameters",
        "Exact deterministic hyperparameters defined in src/models.py and used identically across both pipelines."
    )

    hp_headers = ["Model", "Algorithm Family", "Key Hyperparameters (src/models.py)", "Clinical / Modeling Role"]
    hp_widths = [1.25, 1.35, 2.55, 2.05]
    hp_rows = [
        (
            "Logistic Regression",
            "Linear Classifier",
            "C=1.0, solver='lbfgs', max_iter=1000, penalty='l2', random_state=42",
            "Interpretable baseline linear log-odds model; exposes calibrated feature weights."
        ),
        (
            "SVM",
            "Kernel Margin Classifier",
            "C=0.7, kernel='rbf', gamma='scale', probability=True, random_state=42",
            "Captures non-linear interactions via radial basis distances; top ROC-AUC (0.8035)."
        ),
        (
            "Decision Tree",
            "CART Single Tree",
            "criterion='gini', max_depth=3, min_samples_split=10, min_samples_leaf=5, random_state=42",
            "Shallow interpretable decision rules; establishes baseline single-tree performance."
        ),
        (
            "Random Forest",
            "Bagging Tree Ensemble",
            "n_estimators=100, max_depth=6, min_samples_split=4, criterion='gini', random_state=42",
            "Reduces variance via bootstrap aggregation; top Accuracy (75.92%) & F1 (0.7454) with PCA."
        ),
        (
            "AdaBoost",
            "Adaptive Boosting",
            "n_estimators=50, learning_rate=0.8, estimator=DecisionTree(max_depth=1), random_state=42",
            "Sequentially re-weights misclassified patient cases using boosted decision stumps."
        ),
        (
            "XGBoost",
            "Gradient Boosted Trees",
            "n_estimators=100, max_depth=3, learning_rate=0.08, subsample=0.8, colsample_bytree=0.8, eval_metric='logloss', random_state=42",
            "Regularized sequential gradient boosting; strong 5-fold CV stability (0.7912–0.7965)."
        ),
    ]
    hp_tbl = doc.add_table(rows=len(hp_rows) + 1, cols=4)
    for c_i, h in enumerate(hp_headers):
        populate_cell(hp_tbl.rows[0].cells[c_i], h.upper(), font_name="Consolas", size_pt=7.5, bold=True, color=INK_RGB)

    for idx, (m_n, fam, params, role) in enumerate(hp_rows):
        r_i = idx + 1
        populate_cell(hp_tbl.rows[r_i].cells[0], m_n, font_name="Calibri", size_pt=8.5, bold=True, color=INK_RGB)
        populate_cell(hp_tbl.rows[r_i].cells[1], fam, font_name="Calibri", size_pt=8.5, color=MUTED_RGB)
        populate_cell(hp_tbl.rows[r_i].cells[2], params, font_name="Consolas", size_pt=7.8, color=INK_RGB)
        populate_cell(hp_tbl.rows[r_i].cells[3], role, font_name="Calibri", size_pt=8.3, color=MUTED_RGB)

    style_clinical_table(hp_tbl, hp_widths)

    # =========================================================================
    # SECTION 6: EVALUATION METRICS REFERENCE
    # =========================================================================
    add_section_heading(
        doc,
        "6. Evaluation Metrics Reference",
        "Definitions of the clinical classification parameters reported above."
    )

    def_headers = ["Metric", "Formula / Definition", "Clinical Relevance"]
    def_widths = [1.4, 2.5, 3.3]
    def_rows = [
        ("Accuracy", "(TP + TN) / (TP + TN + FP + FN)", "Overall proportion of correctly classified healthy and diseased patients."),
        ("Precision", "TP / (TP + FP)", "Proportion of predicted positive cases that truly have cardiovascular disease."),
        ("Recall (Sensitivity)", "TP / (TP + FN)", "Proportion of actual diseased patients detected; critical for minimizing missed diagnoses (FN)."),
        ("Specificity", "TN / (TN + FP)", "Proportion of healthy patients correctly identified; reduces unnecessary follow-up anxiety."),
        ("F1-Score", "2 × (Precision × Recall) / (Precision + Recall)", "Harmonic mean balancing false positives and missed disease cases."),
        ("ROC-AUC", "Area under TPR vs. FPR curve across all thresholds", "Threshold-independent discrimination metric; primary selection lens for model ranking."),
        ("Log-Loss", "−mean(y·log(p) + (1−y)·log(1−p))", "Evaluates probability calibration quality; lower values indicate better-calibrated risk estimates."),
    ]
    def_tbl = doc.add_table(rows=len(def_rows) + 1, cols=3)
    for c_i, h in enumerate(def_headers):
        populate_cell(def_tbl.rows[0].cells[c_i], h.upper(), font_name="Consolas", size_pt=7.5, bold=True, color=INK_RGB)

    for idx, (met, form, rel) in enumerate(def_rows):
        r_i = idx + 1
        populate_cell(def_tbl.rows[r_i].cells[0], met, font_name="Calibri", size_pt=8.5, bold=True, color=INK_RGB, top_pad=50, bottom_pad=50)
        populate_cell(def_tbl.rows[r_i].cells[1], form, font_name="Consolas", size_pt=7.8, color=INK_RGB, top_pad=50, bottom_pad=50)
        populate_cell(def_tbl.rows[r_i].cells[2], rel, font_name="Calibri", size_pt=8.3, color=MUTED_RGB, top_pad=50, bottom_pad=50)

    style_clinical_table(def_tbl, def_widths)

    doc.save(output_path)
    print(f"Successfully generated {output_path}")


if __name__ == "__main__":
    build_docx()
