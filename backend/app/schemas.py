from typing import List, Optional
from pydantic import BaseModel, EmailStr
from datetime import datetime

# Token
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

# User
class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    is_active: bool
    
    class Config:
        from_attributes = True

# Portfolio
class PortfolioBase(BaseModel):
    name: str
    initial_balance: float = 100000.0

class PortfolioCreate(PortfolioBase):
    pass

class Portfolio(PortfolioBase):
    id: int
    user_id: int
    created_at: datetime
    current_balance: float
    
    class Config:
        from_attributes = True

# Asset
class AssetBase(BaseModel):
    ticker: str
    name: str
    sector: Optional[str] = None

class AssetCreate(AssetBase):
    pass

class Asset(AssetBase):
    id: int
    
    class Config:
        from_attributes = True

# Risk Analysis
class RiskAnalysisBase(BaseModel):
    risk_score: float
    predicted_volatility: float
    recommendation: str

class RiskAnalysisCreate(RiskAnalysisBase):
    pass

class RiskAnalysis(RiskAnalysisBase):
    id: int
    portfolio_id: int
    timestamp: datetime
    
    class Config:
        from_attributes = True

# Strategy Result
class StrategyResultBase(BaseModel):
    ticker: str
    initial_capital: float
    final_value: float
    total_return_pct: float
    sharpe_ratio: float
    max_drawdown_pct: float

class StrategyResultCreate(StrategyResultBase):
    pass

class StrategyResult(StrategyResultBase):
    id: int
    user_id: int
    timestamp: datetime

    class Config:
        from_attributes = True

# Watchlist
class WatchlistBase(BaseModel):
    ticker: str

class WatchlistCreate(WatchlistBase):
    pass

class Watchlist(WatchlistBase):
    id: int
    user_id: int
    added_at: datetime

    class Config:
        from_attributes = True
