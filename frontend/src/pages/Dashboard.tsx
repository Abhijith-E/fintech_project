import { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { ml, strategy } from '../services/api';
import RiskGauge from '../components/RiskGauge';
import BacktestChart from '../components/BacktestChart';
import TradeLogTable from '../components/TradeLogTable';
import WatchlistPanel from '../components/WatchlistPanel';
import MarketScanner from '../components/MarketScanner';
import TickerSearch from '../components/TickerSearch';
import { LogOut, Activity, PlayCircle, List } from 'lucide-react';

export default function Dashboard() {
    const { logout } = useAuth();
    const [ticker, setTicker] = useState('AAPL');
    const [riskData, setRiskData] = useState<any>(null);
    const [backtestData, setBacktestData] = useState<any>(null);
    const [loading, setLoading] = useState(false);
    const [stopLoss, setStopLoss] = useState(5); // Default 5%

    const handleAnalysis = async () => {
        setLoading(true);
        try {
            const [rData, bData] = await Promise.all([
                ml.analyze(ticker),
                strategy.backtest(ticker, 10000, stopLoss / 100) // Convert % to decimal
            ]);
            setRiskData(rData.data);
            setBacktestData(bData.data);
        } catch (err) {
            console.error(err);
            alert('Analysis failed. Ensure backend has data (yfinance might be throttled).');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="min-h-screen p-6 space-y-8 bg-primary text-white">
            {/* Header */}
            <div className="flex justify-between items-center bg-secondary p-4 rounded-lg shadow">
                <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-400 to-purple-500 bg-clip-text text-transparent">
                    AI Risk Dashboard
                </h1>
                <button onClick={logout} className="flex items-center gap-2 px-4 py-2 text-sm bg-red-500/10 text-red-400 rounded hover:bg-red-500/20">
                    <LogOut size={16} /> Logout
                </button>
            </div>

            {/* Content Layout */}
            <div className="flex flex-col lg:flex-row gap-6">

                {/* Sidebar - Watchlist */}
                <div className="w-full lg:w-80 shrink-0">
                    <WatchlistPanel onSelectTicker={(t) => setTicker(t)} />
                </div>

                {/* Main Content */}
                <div className="flex-1 space-y-6">

                    {/* Market Scanner */}
                    <MarketScanner onSelectTicker={(t) => setTicker(t)} />

                    {/* Controls */}
                    <div className="flex gap-4 items-end bg-secondary p-6 rounded-lg">
                        <div className="flex-1">
                            <div className="flex gap-4">
                                <div className="flex-1">
                                    <TickerSearch
                                        onSelect={(t) => setTicker(t)}
                                        initialValue={ticker}
                                        placeholder="Search Ticker (e.g. RELIANCE)"
                                    />
                                </div>
                                <div className="flex items-center gap-2 px-4 border border-gray-600 rounded-lg bg-accent">
                                    <span className="text-sm text-gray-400">Stop Loss %</span>
                                    <input
                                        type="number"
                                        value={stopLoss}
                                        onChange={(e) => setStopLoss(Number(e.target.value))}
                                        className="w-16 p-1 text-white bg-transparent border-none focus:outline-none"
                                    />
                                </div>
                                <button
                                    onClick={handleAnalysis}
                                    disabled={loading || !ticker}
                                    className={`px-8 py-3 font-bold rounded-lg transition-colors ${loading ? 'bg-gray-600 cursor-not-allowed' : 'bg-blue-600 hover:bg-blue-700 text-white'
                                        }`}
                                >
                                    {loading ? 'Analyzing...' : 'Run Analysis'}
                                </button>
                            </div>
                        </div>
                    </div>

                    {/* Grid */}
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">

                        {/* Risk Panel */}
                        <div className="bg-secondary p-6 rounded-lg shadow-lg">
                            <div className="flex items-center gap-2 mb-4 text-gray-300">
                                <Activity className="text-blue-400" />
                                <h3 className="text-lg font-semibold">AI Risk Assessment</h3>
                            </div>

                            {riskData ? (
                                <div className="text-center space-y-4">
                                    <RiskGauge score={riskData.risk_score} />
                                    <div className="p-3 rounded bg-primary border border-gray-700">
                                        <div className="text-sm text-gray-400">Recommendation</div>
                                        <div className="text-xl font-bold tracking-wider">{riskData.recommendation}</div>
                                    </div>
                                </div>
                            ) : (
                                <div className="text-center text-gray-500 py-10">Run analysis to see risk metrics</div>
                            )}
                        </div>

                        {/* Strategy Panel */}
                        <div className="bg-secondary p-6 rounded-lg shadow-lg">
                            <div className="flex items-center gap-2 mb-4 text-gray-300">
                                <PlayCircle className="text-green-400" />
                                <h3 className="text-lg font-semibold">Strategy Backtest (Yearly)</h3>
                            </div>

                            {backtestData ? (
                                <div className="space-y-4">
                                    <div className="grid grid-cols-2 gap-4 text-center">
                                        <div className="bg-primary p-2 rounded">
                                            <div className="text-xs text-gray-400">Sharpe Ratio</div>
                                            <div className="text-lg font-mono text-green-400">{backtestData.sharpe_ratio}</div>
                                        </div>
                                        <div className="bg-primary p-2 rounded">
                                            <div className="text-xs text-gray-400">Total Return</div>
                                            <div className="text-lg font-mono text-green-400">{backtestData.total_return_pct}%</div>
                                        </div>
                                    </div>
                                    <BacktestChart data={backtestData.equity_curve} />
                                </div>
                            ) : (
                                <div className="text-center text-gray-500 py-10">Run analysis to see simulation</div>
                            )}
                        </div>
                    </div>

                    {/* Trade Logs Panel */}
                    <div className="bg-secondary p-6 rounded-lg shadow-lg">
                        <div className="flex items-center gap-2 mb-4 text-gray-300">
                            <List className="text-purple-400" />
                            <h3 className="text-lg font-semibold">Algorithmic Trade Log</h3>
                        </div>
                        {backtestData ? (
                            <div className="max-h-96 overflow-y-auto custom-scrollbar border border-gray-700 rounded-lg">
                                <TradeLogTable trades={backtestData.trades || []} />
                            </div>
                        ) : (
                            <div className="text-center text-gray-500 py-10">Run analysis to see trade executions</div>
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
}
