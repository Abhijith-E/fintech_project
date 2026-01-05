import random
from textblob import TextBlob

def analyze_sentiment(news_items: list) -> float:
    """
    Analyze sentiment of a list of news headlines.
    Returns composite score between -1 (Negative) and 1 (Positive).
    """
    if not news_items:
        return 0.0
        
    scores = []
    for item in news_items:
        text = item.get('title', '')
        if not text:
            continue
            
        analysis = TextBlob(text)
        scores.append(analysis.sentiment.polarity)
        
    if not scores:
        return 0.0
        
    # Weighted average (give more weight to recent news? - simplified for now)
    return sum(scores) / len(scores)

def get_sentiment_for_ticker(ticker: str, news_data: list = None) -> dict:
    """
    Get sentiment score and interpret it.
    """
    score = analyze_sentiment(news_data or [])
    
    if score > 0.15:
        label = "POSITIVE"
    elif score < -0.15:
        label = "NEGATIVE"
    else:
        label = "NEUTRAL"
        
    return {
        "score": round(score, 2),
        "label": label,
        "news_count": len(news_data) if news_data else 0
    }
