# Intelligent AI-Driven Investment Platform

## Overview
This is a full-stack web application designed for individual investors to analyze risk and simulate algorithmic trading strategies. It uses Machine Learning to predict risk levels and a rule-based engine to backtest strategies.

**Disclaimer**: This project is for educational purposes only. No real money trading is involved.

## Architecture
- **Frontend**: React (Vite), TypeScript, Tailwind CSS, Recharts
- **Backend**: Python FastAPI, SQLAlchemy, Pandas, Scikit-Learn
- **Database**: SQLite (Development) / PostgreSQL (Production ready)

## Features
- **Authentication**: Secure Login/Register (JWT + Argon2).
- **Risk Analysis**: AI-powered risk score (0-100) and recommendation (Buy/Hold/Sell).
- **Strategy Backtesting**: Simulate "Low Volatility + Uptrend" strategy on historical data.
- **Visualizations**: Interactive Equity Curve charts and Risk Gauges.

## Prerequisites
- Node.js (v18+)
- Python (v3.10+)

## Setup & Run

### 1. Automated Run (Recommended)
Run the helper script in the root directory:
```bash
bash run.sh
```
This will install all dependencies (including `email-validator` and `argon2-cffi`), start the backend on port 8000, and the frontend on port 5173.

### 2. Manual Setup

**Backend:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py
```
Server runs at `http://localhost:8000`. API Docs at `/docs`.

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```
Client runs at `http://localhost:5173`.

## Usage
1. Open Frontend at `http://localhost:5173`.
2. Register a new account (Wait a second for auto-login).
3. Enter a ticker (e.g., AAPL) in the Dashboard.
4. Click "Run Analysis" to see AI predictions and Backtest results.
