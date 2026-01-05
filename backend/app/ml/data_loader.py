import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def fetch_data(ticker: str, period: str = "2y") -> pd.DataFrame:
    """
    Fetch historical data for a given ticker with improved reliability.
    """
    try:
        # METHOD 1: Try yf.Ticker().history() - often more reliable for single tickers
        t = yf.Ticker(ticker)
        data = t.history(period=period)
        
        # If empty, it might be due to period format or delisting. 
        # Try a fixed 'max' period if specific one fails, or standard '1y' fallback.
        if data.empty:
            print(f"Warning: {ticker} returned empty data for period {period}. Retrying with 'max'.")
            data = t.history(period="max")

        if data.empty:
            # METHOD 2: Fallback to yf.download() with threads=False to avoid some rate limits
            print(f"Warning: {ticker} history() failed. Retrying with download().")
            data = yf.download(ticker, period=period, progress=False, threads=False)

        if data.empty:
             # METHOD 3: Try to append .NS if not present (heuristic for Indian users)
            if not ticker.endswith(".NS") and not ticker.endswith(".BO"):
                print(f"Warning: Data empty for {ticker}. Trying {ticker}.NS...")
                return fetch_data(f"{ticker}.NS", period)
            
            error_msg = f"No data found for {ticker}. Ensure the ticker is correct (e.g., RELIANCE.NS) and market is open."
            raise ValueError(error_msg)

        # Helper to flatten columns if yfinance returns MultiIndex
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.droplevel(1)
        
        # Ensure we have required columns
        required_cols = ['Close', 'Open', 'High', 'Low', 'Volume']
        missing = [c for c in required_cols if c not in data.columns]
        if missing:
             # Sometimes 'Adj Close' is present but 'Close' is not, or mapped differently
             if 'Close' in missing and 'Adj Close' in data.columns:
                 data['Close'] = data['Adj Close']
             else:
                 raise ValueError(f"Missing required columns: {missing}")

        return data

    except Exception as e:
        print(f"Error fetching data for {ticker}: {e}")
        # Re-raise nicely
        raise ValueError(f"Failed to fetch data for {ticker}: {str(e)}")

def generate_synthetic_data(days: int = 500) -> pd.DataFrame:
    """
    Generate synthetic stock data for testing/offline mode.
    """
    dates = pd.date_range(end=datetime.now(), periods=days)
    # Random walk
    prices = [100.0]
    for _ in range(days - 1):
        change = np.random.normal(0, 1.5)
        prices.append(max(0.1, prices[-1] + change))
        
    data = pd.DataFrame(index=dates)
    data['Close'] = prices
    data['Open'] = [p * (1 + np.random.normal(0, 0.01)) for p in prices]
    data['High'] = [max(o, c) * (1 + abs(np.random.normal(0, 0.01))) for o, c in zip(data['Open'], data['Close'])]
    data['Low'] = [min(o, c) * (1 - abs(np.random.normal(0, 0.01))) for o, c in zip(data['Open'], data['Close'])]
    data['Volume'] = np.random.randint(1000, 1000000, size=days)
    
    return data
