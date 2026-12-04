"""
Model Factory and Training Pipelines for Cardiovascular Disease Prediction
Defines baseline classifiers and ensemble methods according to PRD requirements:
1. Logistic Regression (Linear Benchmark)
2. Support Vector Machine (RBF Kernel with probability calibration)
3. Decision Tree (Interpretable tree classifier)
4. Random Forest (Bagging ensemble)
5. AdaBoost (Adaptive boosting ensemble)
6. XGBoost (Extreme gradient boosted trees)
"""

from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, AdaBoostClassifier
from xgboost import XGBClassifier


def get_models(random_state=42):
    """
    Initializes dictionary of models specified in PRD Section 5.
    
    Args:
        random_state (int): Seed for deterministic model training.
        
    Returns:
        dict: {model_name: model_instance}
    """
    models = {
        'Logistic Regression': LogisticRegression(
            C=1.0,
            solver='lbfgs',
            max_iter=1000,
            random_state=random_state
        ),
        'SVM': SVC(
            C=0.7,
            kernel='rbf',
            probability=True,
            random_state=random_state
        ),
        'Decision Tree': DecisionTreeClassifier(
            max_depth=3,
            min_samples_split=10,
            min_samples_leaf=5,
            random_state=random_state
        ),
        'Random Forest': RandomForestClassifier(
            n_estimators=100,
            max_depth=6,
            min_samples_split=4,
            random_state=random_state
        ),
        'AdaBoost': AdaBoostClassifier(
            n_estimators=50,
            learning_rate=0.8,
            random_state=random_state
        ),
        'XGBoost': XGBClassifier(
            n_estimators=100,
            max_depth=3,
            learning_rate=0.08,
            subsample=0.8,
            colsample_bytree=0.8,
            eval_metric='logloss',
            random_state=random_state
        )
    }
    return models


def clone_model(model, random_state=42):
    """
    Creates a fresh, unfitted copy of a given model with identical hyper-parameters.
    """
    params = model.get_params()
    if 'random_state' in params:
        params['random_state'] = random_state
    return type(model)(**params)
