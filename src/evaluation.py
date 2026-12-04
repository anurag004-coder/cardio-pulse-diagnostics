"""
Evaluation Module for Heart Disease Prediction
Computes standardized classification metrics: ROC-AUC (primary),
Accuracy, Precision, Recall, F1-Score, Confusion Matrix, and ROC curve vectors.
"""

import numpy as np
import pandas as pd
from sklearn.metrics import (
    roc_auc_score,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    roc_curve
)
from sklearn.model_selection import cross_val_score, StratifiedKFold


def evaluate_model(model, X_train, y_train, X_test, y_test, model_name="Model", pipeline_tag="No PCA"):
    """
    Evaluates a trained model on held-out test data and computes cross-validation metrics.
    
    Args:
        model: Trained scikit-learn compatible classifier.
        X_train: Training features.
        y_train: Training labels.
        X_test: Testing features.
        y_test: Testing labels.
        model_name (str): Algorithm name.
        pipeline_tag (str): "No PCA" or "With PCA".
        
    Returns:
        dict: Complete evaluation payload with scalar metrics, curves, and confusion matrix.
    """
    # Predictions and probabilities
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]
    
    # Core PRD metrics
    roc_auc = float(roc_auc_score(y_test, y_proba))
    acc = float(accuracy_score(y_test, y_pred))
    prec = float(precision_score(y_test, y_pred, zero_division=0))
    rec = float(recall_score(y_test, y_pred, zero_division=0))
    f1 = float(f1_score(y_test, y_pred, zero_division=0))
    
    # Confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    tn, fp, fn, tp = cm.ravel()
    
    # Specificity
    specificity = float(tn / (tn + fp)) if (tn + fp) > 0 else 0.0
    
    # ROC curve points
    fpr, tpr, thresholds = roc_curve(y_test, y_proba)
    
    # 5-Fold Stratified Cross Validation on training data (ROC-AUC)
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    cv_scores = cross_val_score(model, X_train, y_train, cv=cv, scoring='roc_auc')
    cv_auc_mean = float(np.mean(cv_scores))
    cv_auc_std = float(np.std(cv_scores))
    
    return {
        'model_name': model_name,
        'pipeline': pipeline_tag,
        'roc_auc': roc_auc,
        'accuracy': acc,
        'precision': prec,
        'recall': rec,
        'f1_score': f1,
        'specificity': specificity,
        'cv_auc_mean': cv_auc_mean,
        'cv_auc_std': cv_auc_std,
        'confusion_matrix': cm,
        'tn': int(tn),
        'fp': int(fp),
        'fn': int(fn),
        'tp': int(tp),
        'fpr': fpr.tolist(),
        'tpr': tpr.tolist(),
        'y_pred': y_pred.tolist(),
        'y_proba': y_proba.tolist()
    }


def compile_metrics_table(evaluation_results):
    """
    Converts list of evaluation dictionaries into a clean DataFrame.
    """
    records = []
    for res in evaluation_results:
        records.append({
            'Model': res['model_name'],
            'Pipeline': res['pipeline'],
            'ROC-AUC': round(res['roc_auc'], 4),
            'Accuracy': round(res['accuracy'], 4),
            'Precision': round(res['precision'], 4),
            'Recall (Sensitivity)': round(res['recall'], 4),
            'F1-Score': round(res['f1_score'], 4),
            'Specificity': round(res['specificity'], 4),
            'CV ROC-AUC (Mean ± Std)': f"{res['cv_auc_mean']:.4f} ± {res['cv_auc_std']:.4f}"
        })
    return pd.DataFrame(records)
