import { useState, useEffect, useRef } from 'react';
import { scanner } from '../services/api';
import { Search } from 'lucide-react';

interface SearchResult {
    symbol: string;
    name: string;
}

interface TickerSearchProps {
    onSelect: (ticker: string) => void;
    placeholder?: string;
    initialValue?: string;
}

export default function TickerSearch({ onSelect, placeholder = "Search Stocks...", initialValue = "" }: TickerSearchProps) {
    const [query, setQuery] = useState(initialValue);
    const [results, setResults] = useState<SearchResult[]>([]);
    const [isOpen, setIsOpen] = useState(false);
    const wrapperRef = useRef<HTMLDivElement>(null);

    // Debounce Search
    useEffect(() => {
        const timer = setTimeout(async () => {
            if (query.length >= 2) {
                try {
                    const res = await scanner.search(query);
                    setResults(res.data);
                    setIsOpen(true);
                } catch (e) {
                    console.error(e);
                }
            } else {
                setResults([]);
                setIsOpen(false);
            }
        }, 300);

        return () => clearTimeout(timer);
    }, [query]);

    // Click Outside to Close
    useEffect(() => {
        function handleClickOutside(event: MouseEvent) {
            if (wrapperRef.current && !wrapperRef.current.contains(event.target as Node)) {
                setIsOpen(false);
            }
        }
        document.addEventListener("mousedown", handleClickOutside);
        return () => document.removeEventListener("mousedown", handleClickOutside);
    }, []);

    const handleSelect = (ticker: string) => {
        setQuery(ticker);
        setIsOpen(false);
        onSelect(ticker);
    };

    return (
        <div ref={wrapperRef} className="relative w-full">
            <div className="relative">
                <input
                    type="text"
                    value={query}
                    onChange={(e) => setQuery(e.target.value)}
                    placeholder={placeholder}
                    className="w-full pl-10 pr-4 py-3 text-white border border-gray-600 rounded-lg bg-accent focus:outline-none focus:ring-2 focus:ring-blue-500"
                />
                <Search className="absolute left-3 top-3.5 text-gray-400" size={18} />
            </div>

            {isOpen && results.length > 0 && (
                <div className="absolute z-50 w-full mt-1 bg-secondary border border-gray-700 rounded-lg shadow-xl max-h-60 overflow-y-auto custom-scrollbar">
                    {results.map((item) => (
                        <div
                            key={item.symbol}
                            onClick={() => handleSelect(item.symbol)}
                            className="px-4 py-2 hover:bg-primary cursor-pointer transition-colors border-b border-gray-800 last:border-none"
                        >
                            <div className="font-bold text-white">{item.symbol}</div>
                            <div className="text-xs text-gray-400">{item.name}</div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
