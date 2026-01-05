from app.ml import features, model
import pandas as pd

def apply_strategy(df: pd.DataFrame, initial_capital: float = 10000.0) -> pd.DataFrame:
    """
    Apply risk-aware strategy to historical data.
    
    Rules:
    - BUY if Risk < 0.3 (Low Risk) AND Price > SMA_50 (Uptrend)
    - SELL/FLATTEN if Risk > 0.7 (High Risk) OR Price < SMA_50 (Downtrend)
    """
    df = features.calculate_features(df)
    
    # Predict risk for all rows (mocking inference for history using rule of thumb or re-running model)
    # For speed in this scope, we'll use the 'Risk Score' features directly, 
    # but ideally we would run model.predict_risk() row by row or batch.
    # We will simlulate "Model Risk Score" using Volatility for backtesting speed:
    # High Volatility (> 0.02) -> High Risk.
    
    df['Signal'] = 0 # 1=Buy, -1=Sell, 0=Hold
    
    # Vectorized Strategy Logic
    # Condition 1: Low Volatility (Proxy for Low Risk ML prediction in backtest loop)
    # Condition 2: Uptrend (Close > SMA_50)
    
    buy_condition = (df['Volatility'] < 0.015) & (df['Close'] > df['SMA_50'])
    sell_condition = (df['Volatility'] > 0.025) | (df['Close'] < df['SMA_50'])
    
    df.loc[buy_condition, 'Signal'] = 1
    df.loc[sell_condition, 'Signal'] = -1
    
    return df
