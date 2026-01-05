from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.ml import data_loader, features, model
import pandas as pd

router = APIRouter()

class MLExpRequest(BaseModel):
    ticker: str

class MLResponse(BaseModel):
    ticker: str
    risk_score: float # 0-100
    recommendation: str

@router.post("/analysis", response_model=MLResponse)
def analyze_asset(request: MLExpRequest):
    # 1. Fetch Data
    df = data_loader.fetch_data(request.ticker)
    if df.empty:
        raise HTTPException(status_code=404, detail="Data not found")
        
    # 2. Features
    df_features = features.calculate_features(df)
    if df_features.empty:
        raise HTTPException(status_code=400, detail="Not enough data for analysis")
    
    # 3. Predict
    # Extract latest features
    latest_features = df_features[['Volatility', 'RSI', 'Returns']].iloc[[-1]] 
    prob_loss = model.predict_risk(latest_features)
    
    # 4. Interpret
    risk_score = prob_loss * 100
    if risk_score > 66:
        rec = "HIGH_RISK_SELL"
    elif risk_score > 33:
        rec = "MEDIUM_RISK_HOLD"
    else:
        rec = "LOW_RISK_BUY"
        
    return {
        "ticker": request.ticker,
        "risk_score": risk_score,
        "recommendation": rec
    }

@router.post("/train")
def trigger_training(ticker: str = "AAPL"):
    """
    Trigger model training manually (demo purpose).
    """
    df = data_loader.fetch_data(ticker)
    df_features = features.calculate_features(df)
    model.train_model([df_features])
    return {"status": "Training initiated"}
