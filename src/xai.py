"""
Explainable AI (XAI) Module for Cardiovascular Disease Prediction
Generates SHAP (global feature importance, beeswarm summary, patient waterfall)
and LIME (local surrogate explanations) for clinical interpretability.
Theme: Deep Blue (#1e3a8a) and Bubblegum Pink (#ff5fa2).
"""

import os
import warnings
warnings.filterwarnings('ignore')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap
import lime
import lime.lime_tabular


def run_shap_analysis(model, X_train, X_test, feature_names, output_dir='outputs', sample_idx=0, max_eval_samples=250):
    """
    Computes SHAP values, global feature importance summary plots, and a patient-level waterfall plot.
    
    Args:
        model: Fitted model (e.g., Logistic Regression, Random Forest, or XGBoost).
        X_train (pd.DataFrame): Standardized training features.
        X_test (pd.DataFrame): Standardized test features.
        feature_names (list): List of feature names.
        output_dir (str): Destination folder for output figures.
        sample_idx (int): Test sample index for individual explanation.
        max_eval_samples (int): Subset size of test samples for efficient SHAP valuation.
        
    Returns:
        dict: SHAP summary metrics and path references.
    """
    os.makedirs(output_dir, exist_ok=True)
    
    model_type = type(model).__name__
    
    # Subsample test instances for speed if needed
    if len(X_test) > max_eval_samples:
        eval_indices = [sample_idx] + [i for i in range(len(X_test)) if i != sample_idx][:max_eval_samples-1]
        X_test_eval = X_test.iloc[eval_indices]
    else:
        X_test_eval = X_test

    # 1. Compute SHAP values using optimal explainer
    if 'RandomForest' in model_type or 'XGB' in model_type or 'DecisionTree' in model_type:
        explainer = shap.TreeExplainer(model)
        shap_explanation = explainer(X_test_eval)
        if len(shap_explanation.shape) == 3 and shap_explanation.shape[2] == 2:
            shap_values = shap_explanation.values[:, :, 1]
        else:
            shap_values = shap_explanation.values
    elif 'LogisticRegression' in model_type:
        explainer = shap.LinearExplainer(model, X_train)
        shap_explanation = explainer(X_test_eval)
        shap_values = shap_explanation.values
    else:
        # Kernel explainer with background sample
        bg = shap.sample(X_train, 40, random_state=42)
        explainer = shap.KernelExplainer(lambda x: model.predict_proba(x)[:, 1], bg)
        shap_values = explainer.shap_values(X_test_eval, nsamples=100)

    # Ensure 2D array of (n_samples, n_features)
    shap_values = np.array(shap_values)
    if shap_values.ndim == 3:
        shap_values = shap_values[:, :, 1]

    # 2. Global Feature Importance Bar Plot (Bubblegum Pink)
    mean_abs_shap = np.abs(shap_values).mean(axis=0)
    importance_df = pd.DataFrame({
        'Feature': feature_names,
        'Mean_Abs_SHAP': mean_abs_shap
    }).sort_values('Mean_Abs_SHAP', ascending=True)

    fig, ax = plt.subplots(figsize=(9, 6), dpi=300)
    bars = ax.barh(importance_df['Feature'], importance_df['Mean_Abs_SHAP'], color='#ff5fa2', alpha=0.9, edgecolor='#1e3a8a')
    ax.set_title(f'Global Feature Importance via SHAP ({model_type})\nMean |SHAP Value| on Cardiovascular Risk', fontsize=13, fontweight='bold', pad=15)
    ax.set_xlabel('Mean |SHAP Value| (Impact on Model Log-Odds / Probability)', fontsize=11, fontweight='bold')
    ax.grid(axis='x', linestyle='--', alpha=0.5)
    
    for bar in bars:
        width = bar.get_width()
        ax.text(width + 0.003, bar.get_y() + bar.get_height()/2, f'{width:.3f}', va='center', ha='left', fontsize=9, fontweight='bold', color='#0f172a')
        
    plt.tight_layout()
    bar_plot_path = os.path.join(output_dir, 'shap_feature_importance.png')
    plt.savefig(bar_plot_path, dpi=300)
    plt.close()

    # 3. SHAP Beeswarm Summary Plot
    plt.figure(figsize=(10, 6.5), dpi=300)
    shap.summary_plot(shap_values, X_test_eval, feature_names=feature_names, show=False)
    plt.title(f'SHAP Beeswarm Summary ({model_type})\n(Feature Values vs. Impact on Cardiovascular Disease Risk)', fontsize=13, fontweight='bold', pad=15)
    plt.tight_layout()
    beeswarm_path = os.path.join(output_dir, 'shap_summary_beeswarm.png')
    plt.savefig(beeswarm_path, dpi=300)
    plt.close()

    # 4. Patient-level Local Explanation Bar Plot
    sample_shap = shap_values[0]  # The first row is our sample_idx
    patient_feat_contrib = pd.DataFrame({
        'Feature': feature_names,
        'SHAP_Value': sample_shap
    }).sort_values('SHAP_Value', key=abs, ascending=True).tail(8)

    fig, ax = plt.subplots(figsize=(8.5, 5), dpi=300)
    colors = ['#ff5fa2' if v > 0 else '#1e3a8a' for v in patient_feat_contrib['SHAP_Value']]
    bars = ax.barh(patient_feat_contrib['Feature'], patient_feat_contrib['SHAP_Value'], color=colors, alpha=0.9, edgecolor='black', linewidth=0.6)
    ax.axvline(0, color='black', linestyle='--', linewidth=0.8)
    ax.set_title(f'SHAP Patient #{sample_idx} Feature Attributions ({model_type})\n(Pink: Increases Cardiovascular Risk | Blue: Protective / Lowers Risk)', fontsize=12, fontweight='bold', pad=12)
    ax.set_xlabel('SHAP Attribution Value', fontsize=10, fontweight='bold')
    ax.grid(axis='x', linestyle=':', alpha=0.6)
    
    for bar in bars:
        w = bar.get_width()
        align = 'left' if w >= 0 else 'right'
        offset = 0.01 if w >= 0 else -0.01
        ax.text(w + offset, bar.get_y() + bar.get_height()/2, f'{w:+.3f}', va='center', ha=align, fontsize=8.5, fontweight='bold')
        
    plt.tight_layout()
    patient_plot_path = os.path.join(output_dir, f'shap_patient_{sample_idx}_explanation.png')
    plt.savefig(patient_plot_path, dpi=300)
    plt.close()

    top_features = importance_df.sort_values('Mean_Abs_SHAP', ascending=False)['Feature'].tolist()

    return {
        'top_features_ranked': top_features,
        'mean_abs_shap': dict(zip(importance_df['Feature'], importance_df['Mean_Abs_SHAP'])),
        'bar_plot_path': bar_plot_path,
        'beeswarm_path': beeswarm_path,
        'patient_plot_path': patient_plot_path
    }


def run_lime_analysis(model, X_train, X_test, feature_names, output_dir='outputs', sample_idx=0):
    """
    Computes LIME local surrogate explanations for individual clinical risk predictions.
    
    Args:
        model: Fitted model with predict_proba.
        X_train (pd.DataFrame): Training data.
        X_test (pd.DataFrame): Test data.
        feature_names (list): Feature names.
        output_dir (str): Output directory.
        sample_idx (int): Test sample index to explain.
        
    Returns:
        dict: LIME rules, probabilities, and saved chart path.
    """
    os.makedirs(output_dir, exist_ok=True)
    
    explainer = lime.lime_tabular.LimeTabularExplainer(
        training_data=np.array(X_train),
        feature_names=feature_names,
        class_names=['Healthy (No Cardio)', 'Cardiovascular Disease'],
        mode='classification',
        random_state=42
    )
    
    test_instance = X_test.iloc[sample_idx]
    exp = explainer.explain_instance(
        data_row=test_instance.values,
        predict_fn=model.predict_proba,
        num_features=8
    )
    
    exp_list = exp.as_list()
    rule_labels = [x[0] for x in exp_list]
    weights = [x[1] for x in exp_list]
    
    # Reverse so top is at top
    rule_labels = rule_labels[::-1]
    weights = weights[::-1]
    colors = ['#ff5fa2' if w > 0 else '#1e3a8a' for w in weights]
    
    fig, ax = plt.subplots(figsize=(9, 5.5), dpi=300)
    bars = ax.barh(range(len(rule_labels)), weights, color=colors, alpha=0.9, edgecolor='black', linewidth=0.6)
    ax.set_yticks(range(len(rule_labels)))
    ax.set_yticklabels(rule_labels, fontsize=9.5)
    ax.axvline(0, color='black', linestyle='--', linewidth=0.8)
    ax.set_title(f'LIME Clinical Explanation — Patient #{sample_idx}\n(Local Linear Surrogate Explaining Diagnosis)', fontsize=12, fontweight='bold', pad=12)
    ax.set_xlabel('LIME Feature Weight\n(Pink: supports Cardiovascular Disease | Blue: supports Healthy)', fontsize=10, fontweight='bold')
    ax.grid(axis='x', linestyle=':', alpha=0.6)
    
    for bar in bars:
        w = bar.get_width()
        align = 'left' if w >= 0 else 'right'
        offset = 0.005 if w >= 0 else -0.005
        ax.text(w + offset, bar.get_y() + bar.get_height()/2, f'{w:+.3f}', va='center', ha=align, fontsize=8.5, fontweight='bold')
        
    plt.tight_layout()
    lime_path = os.path.join(output_dir, f'lime_patient_{sample_idx}_explanation.png')
    plt.savefig(lime_path, dpi=300)
    plt.close()
    
    probs = model.predict_proba([test_instance.values])[0]
    
    return {
        'patient_index': sample_idx,
        'pred_prob_no_disease': float(probs[0]),
        'pred_prob_disease': float(probs[1]),
        'lime_rules': exp_list,
        'lime_plot_path': lime_path
    }
