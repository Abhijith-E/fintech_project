from fastapi import APIRouter
from typing import List, Any
from pydantic import BaseModel
from app.services import scanner
from app.data.nse_tickers import NSE_STOCKS

router = APIRouter()

class SearchResult(BaseModel):
    symbol: str
    name: str

class ScannerResult(BaseModel):
    ticker: str
    price: float
    risk_score: float
    sentiment_label: str
    recommendation: str
    score: float

@router.get("/scan", response_model=List[ScannerResult])
def scan_whole_market(top_n: int = 5) -> Any:
    """
    Trigger a full market scan (NIFTY 50) and return top Ranked stocks.
    """
    results = scanner.scan_market(top_n=top_n)
    return results

@router.get("/search", response_model=List[SearchResult])
def search_stocks(q: str):
    """
    Search for stocks by symbol or name.
    """
    if not q:
        return []
        
    query = q.lower()
    matches = []
    
    for stock in NSE_STOCKS:
        if query in stock['symbol'].lower() or query in stock['name'].lower():
            matches.append(SearchResult(symbol=stock['symbol'], name=stock['name']))
            
        if len(matches) >= 10:
            break
            
    return matches
