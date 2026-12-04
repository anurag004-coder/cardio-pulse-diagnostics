"""
Visualization Module for Cardiovascular Disease Prediction
Generates publication-quality charts:
1. ROC curves for Non-PCA pipeline
2. ROC curves for PCA pipeline
3. Side-by-side ROC comparison
4. PCA vs Non-PCA AUC delta bar charts (Deep Blue & Bubblegum Pink theme)
5. Confusion matrices grid
6. PCA Scree variance plot
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd


# Set aesthetic styling
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')

# Custom color palette with Deep Blue, Bubblegum Pink, and harmonious tones
PALETTE = {
    'Logistic Regression': '#1e3a8a',  # Deep Blue
    'SVM': '#ff5fa2',                  # Bubblegum Pink
    'Decision Tree': '#0ea5e9',        # Sky Blue
    'Random Forest': '#d946ef',        # Neon Fuchsia / Pink
    'AdaBoost': '#6366f1',             # Indigo Blue
    'XGBoost': '#ec4899'               # Hot Pink
}


def plot_roc_curves_single_pipeline(eval_results, title, output_path):
    """
    Plots ROC curves for all models in a single pipeline on one chart.
    """
    plt.figure(figsize=(9, 7), dpi=300)
    
    for res in eval_results:
        name = res['model_name']
        auc = res['roc_auc']
        color = PALETTE.get(name, '#1e3a8a')
        plt.plot(
            res['fpr'], res['tpr'],
            label=f"{name} (AUC = {auc:.4f})",
            linewidth=2.4,
            color=color
        )
        
    plt.plot([0, 1], [0, 1], 'k--', lw=1.5, label='Random Chance (AUC = 0.5000)', alpha=0.6)
    plt.xlim([-0.02, 1.02])
    plt.ylim([-0.02, 1.05])
    plt.xlabel('False Positive Rate (1 - Specificity)', fontsize=12, fontweight='bold')
    plt.ylabel('True Positive Rate (Sensitivity / Recall)', fontsize=12, fontweight='bold')
    plt.title(title, fontsize=14, fontweight='bold', pad=15)
    plt.legend(loc="lower right", fontsize=10, frameon=True, facecolor='white', framealpha=0.95)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()


def plot_roc_curves_side_by_side(no_pca_results, pca_results, output_path):
    """
    Plots side-by-side ROC curves comparing Non-PCA and With-PCA pipelines.
    """
    fig, axes = plt.subplots(1, 2, figsize=(18, 8), dpi=300, sharey=True)
    
    # Non-PCA panel
    for res in no_pca_results:
        name = res['model_name']
        auc = res['roc_auc']
        color = PALETTE.get(name, '#1e3a8a')
        axes[0].plot(res['fpr'], res['tpr'], label=f"{name} ({auc:.4f})", lw=2.2, color=color)
    axes[0].plot([0, 1], [0, 1], 'k--', lw=1.5, alpha=0.6, label='Random (0.5000)')
    axes[0].set_title('Pipeline A: Original Clinical Features (No PCA)', fontsize=13, fontweight='bold')
    axes[0].set_xlabel('False Positive Rate', fontsize=11, fontweight='bold')
    axes[0].set_ylabel('True Positive Rate', fontsize=11, fontweight='bold')
    axes[0].legend(loc="lower right", fontsize=9.5)
    axes[0].grid(True, linestyle='--', alpha=0.6)
    
    # With-PCA panel
    for res in pca_results:
        name = res['model_name']
        auc = res['roc_auc']
        color = PALETTE.get(name, '#ff5fa2')
        axes[1].plot(res['fpr'], res['tpr'], label=f"{name} ({auc:.4f})", lw=2.2, color=color)
    axes[1].plot([0, 1], [0, 1], 'k--', lw=1.5, alpha=0.6, label='Random (0.5000)')
    axes[1].set_title('Pipeline B: PCA-Transformed Features (10 Components, >96% Variance)', fontsize=13, fontweight='bold')
    axes[1].set_xlabel('False Positive Rate', fontsize=11, fontweight='bold')
    axes[1].legend(loc="lower right", fontsize=9.5)
    axes[1].grid(True, linestyle='--', alpha=0.6)
    
    plt.suptitle('Cardiovascular Disease Prediction: ROC-AUC Discrimination Comparison', fontsize=16, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()


def plot_auc_comparison_bar(comparison_df, output_path):
    """
    Plots a grouped bar chart comparing ROC-AUC between No-PCA and With-PCA pipelines
    using Deep Blue and Bubblegum Pink.
    """
    fig, ax = plt.subplots(figsize=(12, 6.5), dpi=300)
    
    models = comparison_df['Model'].tolist()
    no_pca = comparison_df['AUC (No PCA)'].tolist()
    with_pca = comparison_df['AUC (With PCA)'].tolist()
    
    x = np.arange(len(models))
    width = 0.35
    
    rects1 = ax.bar(x - width/2, no_pca, width, label='Original Features (No PCA)', color='#0f1d45', edgecolor='#1e3a8a', alpha=0.9)
    rects2 = ax.bar(x + width/2, with_pca, width, label='PCA Transformed (With PCA)', color='#ff5fa2', edgecolor='#d946ef', alpha=0.9)
    
    ax.set_ylabel('Test ROC-AUC Score', fontsize=12, fontweight='bold')
    ax.set_title('PRD Section 11 Benchmark: PCA vs. Non-PCA ROC-AUC Comparison', fontsize=14, fontweight='bold', pad=15)
    ax.set_xticks(x)
    ax.set_xticklabels(models, fontsize=11, fontweight='semibold')
    ax.legend(loc='lower left', fontsize=11, frameon=True, facecolor='white', framealpha=0.95)
    
    min_val = min(min(no_pca), min(with_pca))
    ax.set_ylim([max(0.65, min_val - 0.05), 0.85])
    ax.grid(axis='y', linestyle='--', alpha=0.6)
    
    # Value annotations
    for bar in rects1:
        h = bar.get_height()
        ax.annotate(f'{h:.4f}', xy=(bar.get_x() + bar.get_width()/2, h), xytext=(0, 3),
                    textcoords="offset points", ha='center', va='bottom', fontsize=8.5, fontweight='bold', color='#0f1d45')
    for bar in rects2:
        h = bar.get_height()
        ax.annotate(f'{h:.4f}', xy=(bar.get_x() + bar.get_width()/2, h), xytext=(0, 3),
                    textcoords="offset points", ha='center', va='bottom', fontsize=8.5, fontweight='bold', color='#be185d')
                    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()


def plot_pca_scree(pca_full, variance_threshold=0.90, output_path='outputs/pca_scree_plot.png'):
    """
    Plots the Scree plot showing individual and cumulative explained variance ratios.
    """
    exp_var = pca_full.explained_variance_ratio_
    cum_var = np.cumsum(exp_var)
    n_components = len(exp_var)
    x = np.arange(1, n_components + 1)
    
    fig, ax1 = plt.subplots(figsize=(10, 5.5), dpi=300)
    
    # Individual variance bar chart
    bars = ax1.bar(x, exp_var * 100, color='#1e3a8a', alpha=0.85, edgecolor='#0f1d45', label='Individual Variance (%)')
    ax1.set_xlabel('Principal Component Index', fontsize=11, fontweight='bold')
    ax1.set_ylabel('Individual Explained Variance (%)', fontsize=11, fontweight='bold', color='#1e3a8a')
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"PC{i}" for i in x])
    
    # Cumulative variance line in bubblegum pink
    ax2 = ax1.twinx()
    line = ax2.plot(x, cum_var * 100, color='#ff5fa2', marker='o', linewidth=2.8, label='Cumulative Variance (%)')
    ax2.axhline(variance_threshold * 100, color='#059669', linestyle='--', linewidth=1.8, label=f'Threshold ({int(variance_threshold*100)}%)')
    ax2.set_ylabel('Cumulative Explained Variance (%)', fontsize=11, fontweight='bold', color='#ff5fa2')
    ax2.set_ylim([0, 105])
    
    # Cutoff point annotation
    cutoff_idx = int(np.argmax(cum_var >= variance_threshold)) + 1
    ax2.plot(cutoff_idx, cum_var[cutoff_idx-1]*100, 'o', color='#059669', markersize=9)
    ax2.annotate(f'Retains {cutoff_idx} PCs\n({cum_var[cutoff_idx-1]*100:.1f}%)',
                 xy=(cutoff_idx, cum_var[cutoff_idx-1]*100),
                 xytext=(cutoff_idx - 1.8, cum_var[cutoff_idx-1]*100 - 15),
                 arrowprops=dict(arrowstyle="->", color='#059669', lw=1.5),
                 fontweight='bold', color='#059669')

    plt.title('PCA Explained Variance Scree Plot (Cardiovascular Cohort)', fontsize=13, fontweight='bold', pad=15)
    fig.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()


def plot_confusion_matrices(no_pca_results, pca_results, output_path):
    """
    Plots a 2x6 grid of confusion matrices comparing both pipelines.
    """
    fig, axes = plt.subplots(2, 6, figsize=(22, 7.5), dpi=300)
    
    for col, res in enumerate(no_pca_results):
        cm = res['confusion_matrix']
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False, ax=axes[0, col],
                    xticklabels=['No Cardio', 'Cardio'], yticklabels=['No Cardio', 'Cardio'])
        axes[0, col].set_title(f"{res['model_name']}\n(No PCA)", fontsize=11, fontweight='bold')
        if col == 0:
            axes[0, col].set_ylabel('Actual Label\n(Original)', fontsize=11, fontweight='bold')
            
    for col, res in enumerate(pca_results):
        cm = res['confusion_matrix']
        sns.heatmap(cm, annot=True, fmt='d', cmap='RdPu', cbar=False, ax=axes[1, col],
                    xticklabels=['No Cardio', 'Cardio'], yticklabels=['No Cardio', 'Cardio'])
        axes[1, col].set_title(f"{res['model_name']}\n(With PCA)", fontsize=11, fontweight='bold')
        axes[1, col].set_xlabel('Predicted Label', fontsize=10)
        if col == 0:
            axes[1, col].set_ylabel('Actual Label\n(PCA)', fontsize=11, fontweight='bold')
            
    plt.suptitle('Confusion Matrices Comparison: Non-PCA (Deep Blue) vs. PCA Pipeline (Pink)', fontsize=15, fontweight='bold', y=0.99)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300)
    plt.close()
