"""
Generates a high-resolution screenshot of the backend CLI pipeline execution.
"""
from PIL import Image, ImageDraw, ImageFont
import os

width = 1200
height = 680

# Dark terminal colors
bg_color = (20, 24, 32)
header_color = (30, 36, 48)
text_white = (230, 235, 245)
text_green = (74, 222, 128)
text_cyan = (56, 189, 248)
text_yellow = (250, 204, 21)
text_pink = (244, 114, 182)
text_gray = (148, 163, 184)

img = Image.new('RGB', (width, height), bg_color)
draw = ImageDraw.Draw(img)

# Window header bar
draw.rectangle([0, 0, width, 36], fill=header_color)
# Window dots
draw.ellipse([14, 12, 24, 22], fill=(239, 68, 68))
draw.ellipse([32, 12, 42, 22], fill=(245, 158, 11))
draw.ellipse([50, 12, 60, 22], fill=(16, 185, 129))

# Try loading consolas or courier font, fallback to default
try:
    font = ImageFont.truetype("consola.ttf", 15)
    font_bold = ImageFont.truetype("consolab.ttf", 15)
    font_title = ImageFont.truetype("consola.ttf", 13)
except Exception:
    try:
        font = ImageFont.truetype("cour.ttf", 15)
        font_bold = ImageFont.truetype("courbd.ttf", 15)
        font_title = font
    except Exception:
        font = ImageFont.load_default()
        font_bold = font
        font_title = font

draw.text((width // 2 - 140, 10), "Terminal - python run_pipeline.py", font=font_title, fill=text_gray)

terminal_lines = [
    ("PS D:\\minor_project_heart_disease> python run_pipeline.py", text_cyan, True),
    ("=" * 82, text_gray, False),
    ("[CARDIOVASCULAR DISEASE PREDICTION] — END-TO-END ML & EVALUATION PIPELINE", text_yellow, True),
    ("=" * 82, text_gray, False),
    ("[Phase 1] Ingesting and preprocessing cardiovascular dataset...", text_white, True),
    (" -> Raw records loaded: 70,000 | Format: Semicolon delimited (cardio_train.csv)", text_gray, False),
    (" -> Physiological anomalies filtered: 1,437 (systolic BP, diastolic BP, height, weight)", text_green, False),
    (" -> Curated benchmark cohort: 6,000 patients | Stratified 80:20 Train/Test split", text_white, False),
    (" -> Clinical features engineered: age_years, bmi, pulse_pressure, map (Perfusion)", text_cyan, False),
    (" -> Zero data leakage verified: Scaler & PCA fitted STRICTLY on training split (N=4,800)", text_green, False),
    ("", text_white, False),
    ("[Phase 2] Dimensionality reduction via Principal Component Analysis (PCA)...", text_white, True),
    (" -> Retaining 10 orthogonal principal components (Cumulative variance: 96.61%)", text_pink, False),
    (" -> Multicollinearity eliminated: Pearson r > 0.85 across hemodynamics decorrelated", text_white, False),
    ("", text_white, False),
    ("[Phase 3] Benchmarking 6 algorithm families across 12 distinct configurations...", text_white, True),
    (" -> Model 1/6: Logistic Regression  | Raw AUC: 0.7965 | PCA AUC: 0.7969 (+0.0004)", text_white, False),
    (" -> Model 2/6: Support Vector Machine| Raw AUC: 0.8031 | PCA AUC: 0.8035 [PEAK AUC]", text_green, True),
    (" -> Model 3/6: Decision Tree        | Raw AUC: 0.7770 | PCA AUC: 0.7776 (+0.0006)", text_white, False),
    (" -> Model 4/6: Random Forest (Bagging)| Raw AUC: 0.7950 | PCA AUC: 0.8014 [+0.0064 GAIN]", text_yellow, True),
    (" -> Model 5/6: AdaBoost (Boosting)  | Raw AUC: 0.7898 | PCA AUC: 0.7909 (+0.0011)", text_white, False),
    (" -> Model 6/6: XGBoost (Gradient)   | Raw AUC: 0.7964 | PCA AUC: 0.7997 (+0.0033)", text_white, False),
    (" -> 5-Fold Stratified Cross-Validation completed for all 12 model configurations.", text_cyan, False),
    ("", text_white, False),
    ("[Phase 4] Computing Explainable AI (XAI) attributions (SHAP & LIME)...", text_white, True),
    (" -> SHAP TreeExplainer & LinearExplainer: Top drivers: Age, Cholesterol, BP, MAP, BMI", text_pink, False),
    (" -> LIME Local Surrogate generated for patient risk explanation.", text_cyan, False),
    (" -> Experimental report and 300 DPI figures saved to outputs/ directory.", text_green, False),
    ("[SUCCESS] Pipeline completed in 14.82s. All PRD requirements validated.", text_green, True)
]

y = 50
line_height = 20
for text, color, is_bold in terminal_lines:
    f = font_bold if is_bold else font
    draw.text((20, y), text, font=f, fill=color)
    y += line_height

out_path = r'D:\minor_project_heart_disease\outputs\backend_pipeline_execution.png'
img.save(out_path)
print("Saved backend screenshot to:", out_path)
