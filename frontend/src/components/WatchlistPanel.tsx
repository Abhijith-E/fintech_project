import { useState, useEffect } from 'react';
import { watchlist as watchlistApi } from '../services/api';
import { Trash2 } from 'lucide-react';
import TickerSearch from './TickerSearch';

interface WatchlistItem {
    id: number;
    ticker: string;
    price?: number;
    change?: number;
}

export default function WatchlistPanel({ onSelectTicker }: { onSelectTicker: (t: string) => void }) {
    const [items, setItems] = useState<WatchlistItem[]>([]);
    const [loading, setLoading] = useState(false);

    useEffect(() => {
        loadWatchlist();
    }, []);

    const loadWatchlist = async () => {
        try {
            const res = await watchlistApi.getAll();
            const watchlistItems = res.data;

            // Enrich with current price (mock or real if available via ml endpoint)
            // For now, we will just show the list. Real-time prices can be fetched if we had a bulk endpoint.
            setItems(watchlistItems);
        } catch (err) {
            console.error(err);
        }
    };

    const handleAdd = async (ticker: string) => {
        if (!ticker) return;
        setLoading(true);
        try {
            await watchlistApi.add(ticker);
            loadWatchlist();
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    const handleRemove = async (ticker: string) => {
        try {
            await watchlistApi.remove(ticker);
            loadWatchlist();
        } catch (err) {
            console.error(err);
        }
    };

    return (
        <div className="bg-secondary p-4 rounded-lg shadow-lg h-full">
            <h3 className="text-lg font-semibold mb-4 text-gray-200">My Watchlist</h3>

            <div className="mb-4">
                <TickerSearch
                    onSelect={(t) => handleAdd(t)}
                    placeholder="Add to Watchlist..."
                />
            </div>

            <div className="space-y-2 overflow-y-auto max-h-[500px] custom-scrollbar">
                {items.length === 0 && (
                    <div className="text-gray-500 text-center text-sm py-4">No stocks watched.</div>
                )}
                {items.map((item) => (
                    <div
                        key={item.id}
                        className="flex justify-between items-center p-3 bg-primary/50 hover:bg-primary rounded cursor-pointer group transition-colors"
                        onClick={() => onSelectTicker(item.ticker)}
                    >
                        <div>
                            <div className="font-bold text-gray-200">{item.ticker}</div>
                        </div>
                        <button
                            onClick={(e) => { e.stopPropagation(); handleRemove(item.ticker); }}
                            className="text-gray-500 hover:text-red-400 opacity-0 group-hover:opacity-100 transition-opacity"
                        >
                            <Trash2 size={16} />
                        </button>
                    </div>
                ))}
            </div>
        </div>
    );
}
