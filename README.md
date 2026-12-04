# Cardio Pulse Diagnostics — Cardiovascular Disease ML & Explainable AI Benchmark

An end-to-end machine learning and Explainable AI (XAI) project for cardiovascular disease risk assessment using the `cardio_train.csv` dataset (70,000 clinical records). The project benchmarks six classification algorithms with and without Principal Component Analysis (PCA), applies zero-leakage preprocessing, explains predictions via SHAP and LIME, and includes a standalone interactive web dashboard styled as a clinical ECG report.

**Live Frontend Demo:** https://cardio-pulse-diagnostics.vercel.app

---

## Project Structure

```text
minor_project_heart_disease/
├── index.html                               # Standalone ECG-paper clinical dashboard & risk simulator
├── run_pipeline.py                          # CLI script to run preprocessing, PCA, 12 models, CV & XAI
├── cardio_train.csv                         # Cardiovascular dataset (70,000 raw records)
├── requirements.txt                         # Python dependencies
├── EXPERIMENT_REPORT.md                     # Markdown experimental validation report
├── CardioPulse_Model_Metrics_Comparison.docx# Formatted Word evaluation & metrics summary
├── Adamas_University_Minor_Project_Report.pdf# Complete 7th-semester project report
│
├── src/                                     # Modular ML pipeline
│   ├── __init__.py
│   ├── data_preprocessing.py                # Anomaly filtering, feature engineering, scaling & PCA
│   ├── models.py                            # 6 classifiers (LR, SVM, DT, RF, AdaBoost, XGBoost)
│   ├── evaluation.py                        # Test metrics & 5-fold stratified cross-validation
│   ├── visualization.py                     # 300 DPI ROC curves, confusion matrices & scree plot
│   └── xai.py                               # Global & local SHAP + LIME surrogate explanations
│
└── outputs/                                 # Generated metrics, weights & 300 DPI figures
    ├── metrics_full.csv                     # Full evaluation matrix (12 model configurations)
    ├── prd_comparison_table.csv             # PCA vs. Baseline ROC-AUC comparison table
    ├── model_weights.json                   # Standardization stats & weights for simulator
    ├── results_summary.json                 # Complete JSON benchmark summary
    ├── roc_curves_comparison.png            # Side-by-side ROC curves (No PCA vs. With PCA)
    ├── auc_comparison_bar.png               # Grouped ROC-AUC bar comparison
    ├── confusion_matrices_grid.png          # 2x6 normalized confusion matrix grid
    ├── pca_scree_plot.png                   # Scree plot & cumulative variance curve (96.61%)
    ├── shap_feature_importance.png          # SHAP mean absolute feature ranking
    ├── shap_summary_beeswarm.png            # SHAP directional beeswarm plot
    ├── shap_patient_0_explanation.png       # Local SHAP waterfall for Patient #0
    └── lime_patient_0_explanation.png       # Local LIME surrogate rules for Patient #0
```

---

## Methodology & Data Pipeline

1. **Physiological Anomaly Filtering:** Filtered `1,437` physiologically invalid entries from `70,000` raw records (`ap_hi` in `70–240` mm Hg, `ap_lo` in `40–160` mm Hg, `ap_hi > ap_lo`, `height` in `130–220` cm, `weight` in `35–200` kg), then sampled a balanced `6,000`-patient benchmark cohort (`3,048` healthy, `2,952` diseased).
2. **Clinical Feature Engineering:** Derived `age_years`, `bmi`, `pulse_pressure` (`ap_hi - ap_lo`), and `map` (`ap_lo + pulse_pressure / 3`), expanding the input space to `14` features.
3. **Zero-Leakage Preprocessing:** Executed a stratified `80:20` train/test split (`4,800` train / `1,200` test) before fitting `StandardScaler` and `10`-component `PCA` (`96.61%` cumulative variance retained) strictly on the training split.
4. **Dual-Pipeline Benchmarking:** Trained six classifiers (`Logistic Regression`, `SVM`, `Decision Tree`, `Random Forest`, `AdaBoost`, `XGBoost`) identically on both raw standardized features (`14D`) and PCA components (`10D`) with `5`-fold stratified cross-validation.
5. **Explainable AI:** Applied SHAP and LIME to identify global risk drivers (`age_years`, `cholesterol`, `ap_hi`, `pulse_pressure`, `map`) and per-patient attribution.

---

## Model Benchmark Results (Held-Out Test Set, N = 1,200)

| Model | Pipeline | ROC-AUC | Accuracy | Precision | Recall | Specificity | F1-Score | 5-Fold CV AUC |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **SVM (RBF)** | **With PCA** | **0.8035** | 75.08% | 77.61% | 69.32% | 80.66% | 0.7323 | `0.7835 ± 0.0181` |
| SVM (RBF) | No PCA | 0.8031 | 75.00% | 77.36% | 69.49% | 80.33% | 0.7321 | `0.7834 ± 0.0176` |
| **Random Forest** | **With PCA** | **0.8014** | **75.92%** | 77.61% | **71.69%** | 80.00% | **0.7454** | `0.7894 ± 0.0208` |
| XGBoost | With PCA | 0.7997 | 74.17% | 75.36% | 70.51% | 77.70% | 0.7285 | `0.7912 ± 0.0187` |
| Logistic Regression | With PCA | 0.7969 | 74.42% | 76.55% | 69.15% | 79.51% | 0.7266 | `0.7893 ± 0.0187` |
| Logistic Regression | No PCA | 0.7965 | 74.25% | 76.46% | 68.81% | 79.51% | 0.7244 | `0.7890 ± 0.0185` |
| XGBoost | No PCA | 0.7964 | 74.25% | 75.41% | 70.68% | 77.70% | 0.7297 | `0.7965 ± 0.0214` |
| Random Forest | No PCA | 0.7950 | 74.75% | 77.97% | 67.80% | 81.48% | 0.7253 | `0.7930 ± 0.0238` |
| AdaBoost | With PCA | 0.7909 | 74.75% | 77.54% | 68.47% | 80.82% | 0.7273 | `0.7807 ± 0.0198` |
| AdaBoost | No PCA | 0.7898 | 74.33% | 76.40% | 69.15% | 79.34% | 0.7260 | `0.7823 ± 0.0248` |
| Decision Tree | With PCA | 0.7776 | 74.50% | 76.20% | 70.00% | 78.85% | 0.7297 | `0.7605 ± 0.0228` |
| Decision Tree | No PCA | 0.7770 | 74.17% | 76.32% | 68.81% | 79.34% | 0.7237 | `0.7698 ± 0.0231` |

* **Key Takeaway:** Across all 6 classifiers, reducing 14 correlated features to **10 orthogonal PCA components** matched or improved ROC-AUC. Random Forest gained the largest improvement (`+0.0064` ROC-AUC, `+1.17%` accuracy, `+0.0201` F1-score) by eliminating axis-aligned staircase splits across correlated blood pressure and BMI variables.

---

## Frontend Dashboard (ECG Paper UI)

The interactive presentation and simulator (`index.html`) uses a clinical ECG-paper design (`#FCF4F1` warm grid paper, `#1A1416` ink, `#C0182B` single trace accent, `Fraunces` / `IBM Plex Sans` / `IBM Plex Mono` typography) and requires no backend server:

- **Patient Risk Simulator:** Interactive sliders for vitals and lifestyle factors with real-time BMI, Pulse Pressure, MAP calculation, risk-band gauge, and per-patient SHAP log-odds waterfall.
- **PCA vs. Baseline:** Interactive SVG dumbbell chart with 5-fold CV intervals and comparative table.
- **Full Metrics Matrix:** Filterable 12-configuration benchmark table with 2x6 confusion matrices.
- **PCA Variance & Scree:** Scree plot and variance retention breakdown (`10 / 14` components = `96.61%`).
- **Explainable AI (SHAP & LIME):** Global importance bar chart, beeswarm distribution, and Patient #0 local LIME rules.

---

## Running Locally

### 1. Run the ML Pipeline
```bash
pip install -r requirements.txt
python run_pipeline.py
```

Optional CLI flags:
- `--data-path cardio_train.csv` — Path to input dataset (default: `cardio_train.csv`)
- `--sample-size 6000` — Representative cohort size (default: `6000`)
- `--pca-components 10` — Number of PCA components (default: `10`)
- `--random-state 42` — Deterministic random seed (default: `42`)

### 2. Launch the Frontend Locally
Open `index.html` directly in a browser, or serve via Python:
```bash
python -m http.server 8080
```
Then open `http://localhost:8080/index.html`.

---

## Deploying Frontend on Vercel

Since `index.html` and its static chart assets in `outputs/` are client-side only, you can deploy directly from GitHub on [Vercel](https://vercel.com/new):
1. Import the GitHub repository in Vercel.
2. Keep **Framework Preset** as `Other` and **Root Directory** as `./`.
3. Leave **Build Command** and **Output Directory** blank/default, then click **Deploy**.
