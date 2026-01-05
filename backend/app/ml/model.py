import joblib
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import numpy as np
from app.ml.features import prepare_training_data

MODEL_PATH_RF = "backend/app/ml/risk_model_rf.joblib"
MODEL_PATH_LR = "backend/app/ml/risk_model_lr.joblib"

def train_model(data_frames: list):
    """
    Train a Random Forest model on a list of DataFrames (multiple assets).
    """
    X_all = []
    y_all = []
    
    for df in data_frames:
        X, y = prepare_training_data(df)
        X_all.append(X)
        y_all.append(y)
        
    if not X_all:
        return None
        
    import pandas as pd
    X_train = pd.concat(X_all)
    y_train = pd.concat(y_all)
    
    # Train Random Forest
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    
    # Train Logistic Regression
    lr_model = LogisticRegression(random_state=42, max_iter=1000)
    lr_model.fit(X_train, y_train)
    
    # Save models
    os.makedirs(os.path.dirname(MODEL_PATH_RF), exist_ok=True)
    joblib.dump(rf_model, MODEL_PATH_RF)
    joblib.dump(lr_model, MODEL_PATH_LR)
    
    return rf_model

def predict_risk(features):
    """
    Predict probability of high risk [0-1].
    Features expected: [[Volatility, RSI, Returns]]
    """
    if not os.path.exists(MODEL_PATH_RF) or not os.path.exists(MODEL_PATH_LR):
        # Return dummy if no model yet
        return 0.5
        
    rf_model = joblib.load(MODEL_PATH_RF)
    lr_model = joblib.load(MODEL_PATH_LR)
    
    # Ensemble Prediction (Average Probability)
    prob_rf = rf_model.predict_proba(features)[0][1]
    prob_lr = lr_model.predict_proba(features)[0][1]
    
    return np.mean([prob_rf, prob_lr])
