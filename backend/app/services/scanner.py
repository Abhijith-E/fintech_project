import pandas as pd
from app.ml import data_loader, features, model, sentiment
import yfinance as yf

# Top 20 Nifty 50 Stocks for Demo Scanner
NIFTY_TICKERS = [
    "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS",
    "HINDUNILVR.NS", "ITC.NS", "SBIN.NS", "BHARTIARTL.NS", "KOTAKBANK.NS",
    "LT.NS", "AXISBANK.NS", "ASIANPAINT.NS", "MARUTI.NS", "TITAN.NS",
    "SUNPHARMA.NS", "BAJFINANCE.NS", "ULTRACEMCO.NS", "TATAMOTORS.NS", "WIPRO.NS"
]

from concurrent.futures import ThreadPoolExecutor, as_completed

def analyze_ticker(ticker):
    """
    Helper function to analyze a single ticker.
    """
    try:
        # 1. Fetch Data
        df = data_loader.fetch_data(ticker, period="6mo")
        if df.empty:
            return None
            
        # 2. ML Risk Analysis
        calculated_features = features.calculate_features(df)
        if calculated_features.empty:
             return None

        current_features = calculated_features.iloc[-1][['Volatility_30', 'RSI_14', 'Returns_5']].values.reshape(1, -1)
        risk_score = model.predict_risk(current_features) # 0 to 1
        
        # 3. Sentiment Analysis
        news = []
        try:
            yf_ticker = yf.Ticker(ticker)
            news = yf_ticker.news
        except Exception:
            pass
        
        sentiment_result = sentiment.get_sentiment_for_ticker(ticker, news)
        sentiment_score = sentiment_result['score']
        
        # 4. Technical Trend
        sma_50 = df['Close'].rolling(window=50).mean().iloc[-1]
        price = df['Close'].iloc[-1]
        trend_score = 1 if price > sma_50 else 0
        
        # 5. Composite Score
        scaled_sentiment = (sentiment_score + 1) / 2
        final_score = ((1 - risk_score) * 0.4) + (scaled_sentiment * 0.3) + (trend_score * 0.3)
        
        return {
            "ticker": ticker,
            "price": round(price, 2),
            "risk_score": round(risk_score, 2),
            "sentiment_label": sentiment_result['label'],
            "recommendation": "BUY" if final_score > 0.6 else "HOLD",
            "score": round(final_score, 2)
        }
    except Exception as e:
        print(f"Error scanning {ticker}: {e}")
        return None

def scan_market(top_n: int = 5):
    """
    Scan the market (Nifty list) efficiently using multithreading.
    """
    results = []
    
    # Use ThreadPool to fetch and analyze in parallel
    with ThreadPoolExecutor(max_workers=5) as executor:
        future_to_ticker = {executor.submit(analyze_ticker, t): t for t in NIFTY_TICKERS}
        
        for future in as_completed(future_to_ticker):
            res = future.result()
            if res:
                results.append(res)
            
    # Sort by Score Descending
    results.sort(key=lambda x: x['score'], reverse=True)
    
    return results[:top_n]
