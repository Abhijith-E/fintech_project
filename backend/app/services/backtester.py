import pandas as pd
import numpy as np
from app.services import strategy

def run_backtest(ticker: str, data: pd.DataFrame, initial_capital: float = 10000.0, stop_loss_pct: float = 0.05):
    """
    Run backtest simulation.
    """
    df = strategy.apply_strategy(data, initial_capital)
    
    capital = initial_capital
    position = 0 # Shares held
    entry_price = 0.0
    
    portfolio_values = []
    trades = [] # Log of trades
    
    for i, row in df.iterrows():
        price = row['Close']
        signal = row['Signal']
        
        # Risk Management: Stop Loss
        if position > 0 and price < entry_price * (1 - stop_loss_pct):
            # STOP LOSS HIT - SELL ALL
            capital = position * price
            
            trades.append({
                "date": str(i),
                "action": "SELL (STOP LOSS)",
                "price": round(price, 2),
                "shares": round(position, 2),
                "value": round(capital, 2)
            })
            
            position = 0
            entry_price = 0.0
        
        # Execute Standard Strategy Signal
        elif signal == 1 and position == 0:
            # Buy All
            shares_to_buy = capital / price
            position = shares_to_buy
            capital = 0
            entry_price = price
            
            trades.append({
                "date": str(i),
                "action": "BUY",
                "price": round(price, 2),
                "shares": round(shares_to_buy, 2),
                "value": round(shares_to_buy * price, 2)
            })
            
        elif signal == -1 and position > 0:
            # Sell All
            capital = position * price
            
            trades.append({
                "date": str(i),
                "action": "SELL",
                "price": round(price, 2),
                "shares": round(position, 2),
                "value": round(capital, 2)
            })
            
            position = 0
            entry_price = 0.0
            
        # Current Value
        curr_val = capital + (position * price)
        portfolio_values.append(curr_val)
        
    df['Portfolio_Value'] = portfolio_values
    
    # Calculate Metrics
    total_return = (portfolio_values[-1] - initial_capital) / initial_capital
    daily_returns = df['Portfolio_Value'].pct_change().dropna()
    sharpe_ratio = (daily_returns.mean() / daily_returns.std()) * (252**0.5) if daily_returns.std() != 0 else 0
    max_drawdown = (df['Portfolio_Value'] / df['Portfolio_Value'].cummax() - 1).min()
    
    return {
        "ticker": ticker,
        "initial_capital": initial_capital,
        "final_value": round(portfolio_values[-1], 2),
        "total_return_pct": round(total_return * 100, 2),
        "sharpe_ratio": round(sharpe_ratio, 2),
        "max_drawdown_pct": round(max_drawdown * 100, 2),
        "sharpe_ratio": round(sharpe_ratio, 2),
        "max_drawdown_pct": round(max_drawdown * 100, 2),
        "equity_curve": df['Portfolio_Value'].tolist()[::5], # Downsample for chart
        "trades": trades
    }
