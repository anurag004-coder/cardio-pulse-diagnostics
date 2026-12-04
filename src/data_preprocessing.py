"""
Data Preprocessing Module for Cardiovascular Disease Prediction
Handles data ingestion, validation, physiological anomaly filtering,
feature engineering, train/test splitting, standardization, and PCA transformation.
"""

import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA


FEATURE_DESCRIPTIONS = {
    'age_years': 'Age in years (derived from age in days)',
    'gender': 'Gender (1 = female, 2 = male)',
    'height': 'Height in cm',
    'weight': 'Weight in kg',
    'bmi': 'Body Mass Index in kg/m²',
    'ap_hi': 'Systolic blood pressure (mm Hg)',
    'ap_lo': 'Diastolic blood pressure (mm Hg)',
    'pulse_pressure': 'Pulse pressure (ap_hi - ap_lo in mm Hg)',
    'map': 'Mean Arterial Pressure (mm Hg)',
    'cholesterol': 'Serum cholesterol (1: normal, 2: above normal, 3: well above normal)',
    'gluc': 'Glucose level (1: normal, 2: above normal, 3: well above normal)',
    'smoke': 'Smoking habit (1 = yes, 0 = no)',
    'alco': 'Alcohol consumption (1 = yes, 0 = no)',
    'active': 'Physical activity (1 = yes, 0 = no)',
    'cardio': 'Cardiovascular disease diagnosis (1 = present, 0 = absent)'
}


def load_dataset(file_path='cardio_train.csv', drop_duplicates=True, sample_size=6000, random_state=42):
    """
    Loads, cleans, and engineers features for the cardiovascular dataset.
    
    Args:
        file_path (str): Path to cardio_train.csv (or heart.csv.xls as fallback).
        drop_duplicates (bool): Whether to drop duplicate rows.
        sample_size (int or None): Cohort size for benchmarking. None uses all records.
        random_state (int): Seed for sampling and reproducibility.
        
    Returns:
        pd.DataFrame: Cleaned dataframe with engineered features.
        dict: Metadata regarding the loaded data.
    """
    if not os.path.exists(file_path):
        # Fallback check
        if os.path.exists('cardio_train.csv'):
            file_path = 'cardio_train.csv'
        elif os.path.exists('heart.csv.xls'):
            file_path = 'heart.csv.xls'
        else:
            raise FileNotFoundError(f"Dataset file not found at: {file_path}")

    # Detect delimiter
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        first_line = f.readline()
        sep = ';' if ';' in first_line else ','

    df = pd.read_csv(file_path, sep=sep)
    total_raw_rows = len(df)
    dup_count = int(df.duplicated().sum())

    if drop_duplicates and dup_count > 0:
        df = df.drop_duplicates().reset_index(drop=True)

    # Check columns
    if 'cardio' in df.columns:
        target_col = 'cardio'
        # Physiological anomaly cleaning for cardiovascular dataset
        # ap_hi: 70 - 240 mm Hg
        # ap_lo: 40 - 160 mm Hg
        # ap_hi > ap_lo
        # height: 130 - 220 cm
        # weight: 35 - 200 kg
        valid_mask = (
            (df['ap_hi'] >= 70) & (df['ap_hi'] <= 240) &
            (df['ap_lo'] >= 40) & (df['ap_lo'] <= 160) &
            (df['ap_hi'] > df['ap_lo']) &
            (df['height'] >= 130) & (df['height'] <= 220) &
            (df['weight'] >= 35) & (df['weight'] <= 200)
        )
        anomalies_removed = int((~valid_mask).sum())
        df_clean = df[valid_mask].copy()

        # Clinical Feature Engineering
        df_clean['age_years'] = df_clean['age'] / 365.25
        df_clean['bmi'] = df_clean['weight'] / ((df_clean['height'] / 100.0) ** 2)
        df_clean['pulse_pressure'] = df_clean['ap_hi'] - df_clean['ap_lo']
        df_clean['map'] = df_clean['ap_lo'] + (df_clean['pulse_pressure'] / 3.0)

        # Drop non-predictive id and raw age in days
        cols_to_drop = [c for c in ['id', 'age'] if c in df_clean.columns]
        df_clean = df_clean.drop(columns=cols_to_drop)

    elif 'target' in df.columns:
        target_col = 'target'
        df_clean = df.copy()
        anomalies_removed = 0
    else:
        raise ValueError("Neither 'cardio' nor 'target' column found in dataset.")

    # Stratified cohort sampling if requested
    if sample_size and len(df_clean) > sample_size:
        df_clean = df_clean.sample(n=sample_size, random_state=random_state).reset_index(drop=True)

    metadata = {
        'total_raw_rows': total_raw_rows,
        'duplicate_rows': dup_count,
        'anomalies_removed': anomalies_removed,
        'clean_rows': len(df_clean),
        'num_features': len(df_clean.columns) - 1,
        'target_column': target_col,
        'target_distribution': df_clean[target_col].value_counts().to_dict(),
        'missing_values': int(df_clean.isnull().sum().sum()),
        'dropped_duplicates': drop_duplicates and (dup_count > 0)
    }

    return df_clean, metadata


def prepare_data(df, target_col='cardio', test_size=0.2, random_state=42, pca_components=10, pca_variance=None):
    """
    Splits, standardizes, and applies PCA to the cardiovascular dataset.
    Zero data leakage:
      - Scaler is fitted ONLY on training set.
      - PCA is fitted ONLY on training set.
      - Test set is transformed using the fitted instances.
      
    Args:
        df (pd.DataFrame): Dataset dataframe.
        target_col (str): Column name of target label.
        test_size (float): Proportion of held-out test data.
        random_state (int): Seed for reproducibility.
        pca_components (int): Fixed number of orthogonal principal components (default: 10).
        pca_variance (float or None): Optional minimum cumulative variance ratio.
        
    Returns:
        dict: Preprocessed data bundles, transformers, and feature names.
    """
    if target_col not in df.columns:
        target_col = 'target' if 'target' in df.columns else df.columns[-1]

    X = df.drop(columns=[target_col])
    y = df[target_col]
    feature_names = list(X.columns)

    # Stratified Train/Test split
    X_train_raw, X_test_raw, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )

    # Feature standardization
    scaler = StandardScaler()
    X_train_scaled = pd.DataFrame(
        scaler.fit_transform(X_train_raw),
        columns=feature_names,
        index=X_train_raw.index
    )
    X_test_scaled = pd.DataFrame(
        scaler.transform(X_test_raw),
        columns=feature_names,
        index=X_test_raw.index
    )

    # PCA Pipeline
    if pca_variance is not None:
        pca = PCA(n_components=pca_variance, random_state=random_state)
    else:
        pca = PCA(n_components=pca_components, random_state=random_state)

    X_train_pca_arr = pca.fit_transform(X_train_scaled)
    X_test_pca_arr = pca.transform(X_test_scaled)

    pca_columns = [f"PC{i+1}" for i in range(pca.n_components_)]
    X_train_pca = pd.DataFrame(X_train_pca_arr, columns=pca_columns, index=X_train_raw.index)
    X_test_pca = pd.DataFrame(X_test_pca_arr, columns=pca_columns, index=X_test_raw.index)

    # Full Scree PCA for diagnostic variance plotting
    pca_full = PCA(random_state=random_state)
    pca_full.fit(X_train_scaled)

    return {
        'X_train_raw': X_train_raw,
        'X_test_raw': X_test_raw,
        'X_train_scaled': X_train_scaled,
        'X_test_scaled': X_test_scaled,
        'X_train_pca': X_train_pca,
        'X_test_pca': X_test_pca,
        'y_train': y_train,
        'y_test': y_test,
        'feature_names': feature_names,
        'pca_columns': pca_columns,
        'scaler': scaler,
        'pca': pca,
        'pca_full': pca_full
    }
