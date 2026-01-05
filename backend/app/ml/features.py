import pandas as pd
import numpy as np

def calculate_features(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate technical indicators for risk analysis.
    """
    df = data.copy()
    
    # Ensure Close is 1D series
    if isinstance(df['Close'], pd.DataFrame):
        close = df['Close'].iloc[:, 0]
        # Overwrite in df to ensure 1D for later comparisons
        df['Close'] = close
    else:
        close = df['Close']
        
    # Daily Returns
    df['Returns'] = close.pct_change()
    
    # Volatility (20-day rolling std dev of returns)
    df['Volatility'] = df['Returns'].rolling(window=20).std()
    
    # Simple Moving Averages
    df['SMA_50'] = close.rolling(window=50).mean()
    df['SMA_200'] = close.rolling(window=200).mean()
    
    # RSI
    delta = close.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))
    
    # Drop NaN
    df.dropna(inplace=True)
    
    return df

def prepare_training_data(df: pd.DataFrame):
    """
    Prepare features (X) and labels (y) for risk model.
    Label: 1 (High Risk) if next day loss > 2%, else 0.
    """
    features = ['Volatility', 'RSI', 'Returns']
    X = df[features].iloc[:-1] # All except last row (no target)
    
    # Create target: Next day return < -0.02
    y_returns = df['Returns'].shift(-1).iloc[:-1]
    y = (y_returns < -0.02).astype(int)
    
    return X, y
