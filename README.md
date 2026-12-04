# Cardio Pulse Diagnostics — Cardiovascular ML & Explainable AI Benchmark

Zero-leakage clinical ML pipeline benchmarking 6 classifiers with 10-component PCA (`96.61%` variance retained), paired with SHAP/LIME explanations and a live ECG-paper risk simulator.

![Cardio Pulse Diagnostics interactive ECG dashboard](outputs/dashboard_preview.png)

## Live demo

- **Interactive Clinical Dashboard (Vercel):** https://cardio-pulse-diagnostics.vercel.app

## Problem

Routine cardiovascular datasets suffer from severe multicollinearity across systolic/diastolic blood pressure, pulse pressure, MAP, and BMI, as well as physiologically impossible sensor noise (`ap_hi < ap_lo`, extreme weights), causing uncalibrated models to overfit or produce opaque predictions.

## Approach

Filtered `1,437` physiological anomalies out of `70,000` records (`cardio_train.csv`), sampled a balanced `6,000`-patient cohort (`4,800` train / `1,200` test), engineered `14` hemodynamic/BMI features, and fit `StandardScaler` + `10`-component `PCA` strictly on the training fold. Benchmarked 6 classifiers (`SVM-RBF`, `Random Forest`, `XGBoost`, `Logistic Regression`, `AdaBoost`, `Decision Tree`) across 5-fold stratified CV with and without PCA, integrating global SHAP and local LIME attributions into a client-side Vercel simulator.

## Results

Measured via [`run_pipeline.py`](run_pipeline.py) on the **held-out stratified test split (`N = 1,200`)** and 5-fold CV (`N = 4,800` training cohort); full 12-model matrix in [`EXPERIMENT_REPORT.md`](EXPERIMENT_REPORT.md).

| Model | Pipeline | ROC-AUC | Accuracy | F1-Score | 5-Fold CV AUC |
|---|---|---:|---:|---:|---:|
| **SVM (RBF)** | **With PCA (10D)** | **0.8035** | 75.08% | 0.7323 | `0.7835 ± 0.0181` |
| SVM (RBF) | No PCA (14D) | 0.8031 | 75.00% | 0.7321 | `0.7834 ± 0.0176` |
| **Random Forest** | **With PCA (10D)** | **0.8014** | **75.92%** | **0.7454** | `0.7894 ± 0.0208` |
| Random Forest | No PCA (14D) | 0.7950 | 74.75% | 0.7253 | `0.7930 ± 0.0238` |
| XGBoost | With PCA (10D) | 0.7997 | 74.17% | 0.7285 | `0.7912 ± 0.0187` |
| Logistic Regression | With PCA (10D) | 0.7969 | 74.42% | 0.7266 | `0.7893 ± 0.0187` |

## Architecture

1. **Data Hygiene & Feature Engineering:** Filters `1,437` anomalies and derives `age_years`, `bmi`, `pulse_pressure`, and `map` (`14` features).
2. **Zero-Leakage Preprocessing:** Fits `StandardScaler` and `10`-component `PCA` (`96.61%` variance) exclusively on the `4,800`-row training fold.
3. **Dual Benchmarking & XAI:** Evaluates all 12 classifier configurations, computes SHAP/LIME risk drivers (`ap_hi`, `age_years`, `cholesterol`, `map`), and exports static metrics for the `index.html` Vercel UI.

## Tech stack

- **ML & XAI:** Python 3.11, Scikit-Learn (`1.8.0`), XGBoost (`3.2.0`), SHAP (`0.51.0`), LIME (`0.2.0.1`)
- **Data & Plotting:** NumPy (`2.2.4`), Pandas (`2.2.3`), Matplotlib (`3.10.8`), Seaborn (`0.13.2`)
- **Frontend & Deployment:** Static HTML5 / CSS3 / Vanilla JS (`index.html`), Vercel

## Run locally

**Prerequisites:** Python 3.11+

```bash
git clone https://github.com/anurag004-coder/cardio-pulse-diagnostics.git
cd cardio-pulse-diagnostics

cp .env.example .env
python -m venv venv
# Windows: .\venv\Scripts\activate
# Linux/macOS: source venv/bin/activate
pip install -r requirements.txt

# Run full benchmark & generate plots
python run_pipeline.py --sample-size 6000 --pca-components 10

# Launch interactive ECG simulator (http://localhost:8080/index.html)
python -m http.server 8080
```

## Limitations and future work

- Cohort is sampled to `6,000` records out of `70,000` for balanced benchmark speed and interactive XAI rendering; training on the full filtered dataset (`~68,500` records) may slightly shift ROC-AUC bounds.
- Self-reported lifestyle features (`smoke`, `alco`, `active`) in `cardio_train.csv` lack objective verification.
- The live simulator uses serialized logistic/surrogate risk weights client-side for zero-latency static hosting rather than serving live kernel SHAP/RBF-SVM inference from a Python backend.
