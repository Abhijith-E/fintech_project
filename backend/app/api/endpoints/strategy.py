from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
from app.api import deps
from app.db import models
from app.ml import data_loader
from app.services import backtester

router = APIRouter()

class BacktestRequest(BaseModel):
    ticker: str
    initial_capital: float = 10000.0
    stop_loss_pct: float = 0.05

class TradeLogItem(BaseModel):
    date: str
    action: str
    price: float
    shares: float
    value: float

class BacktestResponse(BaseModel):
    ticker: str
    initial_capital: float
    final_value: float
    total_return_pct: float
    sharpe_ratio: float
    max_drawdown_pct: float
    equity_curve: List[float]
    trades: List[TradeLogItem]

@router.post("/run", response_model=BacktestResponse)
def run_strategy_backtest(
    request: BacktestRequest,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
):
    df = data_loader.fetch_data(request.ticker)
    if df.empty:
        raise HTTPException(status_code=404, detail="Data not found")
        
    result = backtester.run_backtest(
        request.ticker, 
        df, 
        request.initial_capital, 
        stop_loss_pct=request.stop_loss_pct
    )
    
    # Save Result to DB
    db_result = models.StrategyResult(
        user_id=current_user.id,
        ticker=result["ticker"],
        initial_capital=result["initial_capital"],
        final_value=result["final_value"],
        total_return_pct=result["total_return_pct"],
        sharpe_ratio=result["sharpe_ratio"],
        max_drawdown_pct=result["max_drawdown_pct"]
    )
    db.add(db_result)
    db.commit()
    db.refresh(db_result)
    
    return result
