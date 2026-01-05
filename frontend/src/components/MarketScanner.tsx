import { useState } from 'react';
import { scanner } from '../services/api';
import { Rocket, RefreshCw } from 'lucide-react';

interface ScanResult {
    ticker: string;
    price: number;
    risk_score: number;
    sentiment_label: string;
    recommendation: string;
    score: number;
}

export default function MarketScanner({ onSelectTicker }: { onSelectTicker: (t: string) => void }) {
    const [results, setResults] = useState<ScanResult[]>([]);
    const [loading, setLoading] = useState(false);

    const runScan = async () => {
        setLoading(true);
        try {
            const res = await scanner.scan(5);
            setResults(res.data);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="bg-secondary p-6 rounded-lg shadow-lg">
            <div className="flex justify-between items-center mb-6">
                <div className="flex items-center gap-2">
                    <Rocket className="text-pink-500" />
                    <h3 className="text-xl font-bold bg-gradient-to-r from-pink-500 to-orange-400 bg-clip-text text-transparent">
                        AI Market Scanner (NIFTY 50)
                    </h3>
                </div>
                <button
                    onClick={runScan}
                    disabled={loading}
                    className="flex items-center gap-2 px-4 py-2 bg-pink-600/20 text-pink-400 rounded hover:bg-pink-600/30 transition-colors disabled:opacity-50"
                >
                    <RefreshCw size={18} className={loading ? "animate-spin" : ""} />
                    {loading ? 'Scanning Market...' : 'Auto-Rank Top Picks'}
                </button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4">
                {results.length === 0 ? (
                    <div className="col-span-full text-center text-gray-500 py-8 border border-dashed border-gray-700 rounded-lg">
                        Click "Auto-Rank" to let AI find the best opportunities in the Indian Market.
                    </div>
                ) : (
                    results.map((stock, idx) => (
                        <div
                            key={stock.ticker}
                            onClick={() => onSelectTicker(stock.ticker)}
                            className="bg-primary hover:bg-primary/80 transition-colors p-4 rounded-lg cursor-pointer border border-gray-700 relative overflow-hidden group"
                        >
                            <div className="absolute top-0 right-0 bg-gray-800 text-xs px-2 py-1 rounded-bl text-gray-400">#{idx + 1}</div>

                            <div className="flex justify-between items-start mb-2">
                                <span className="font-bold text-lg text-white">{stock.ticker}</span>
                                <span className={`text-xs font-bold px-2 py-0.5 rounded ${stock.recommendation === 'BUY' ? 'bg-green-900 text-green-400' : 'bg-yellow-900 text-yellow-400'
                                    }`}>
                                    {stock.recommendation}
                                </span>
                            </div>

                            <div className="space-y-2 text-sm">
                                <div className="flex justify-between">
                                    <span className="text-gray-400">Price</span>
                                    <span className="text-white">₹{stock.price.toFixed(2)}</span>
                                </div>
                                <div className="flex justify-between">
                                    <span className="text-gray-400">Risk</span>
                                    <span className={stock.risk_score > 0.6 ? "text-red-400" : "text-green-400"}>
                                        {(stock.risk_score * 100).toFixed(0)}%
                                    </span>
                                </div>
                                <div className="flex justify-between">
                                    <span className="text-gray-400">Sentiment</span>
                                    <span className={stock.sentiment_label === 'POSITIVE' ? "text-green-400" : "text-gray-200"}>
                                        {stock.sentiment_label}
                                    </span>
                                </div>
                            </div>
                        </div>
                    ))
                )}
            </div>
        </div>
    );
}
