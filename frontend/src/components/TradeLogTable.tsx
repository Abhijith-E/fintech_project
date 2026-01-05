import React from 'react';

interface Trade {
    date: string;
    action: string;
    price: number;
    shares: number;
    value: number;
}

interface TradeLogTableProps {
    trades: Trade[];
}

export default function TradeLogTable({ trades }: TradeLogTableProps) {
    // Reverse to show newest trades first
    const reversedTrades = [...trades].reverse();

    return (
        <div className="overflow-x-auto">
            <table className="w-full text-left text-sm text-gray-400">
                <thead className="bg-primary text-gray-200 uppercase font-medium">
                    <tr>
                        <th className="px-4 py-3">Date</th>
                        <th className="px-4 py-3">Action</th>
                        <th className="px-4 py-3">Price</th>
                        <th className="px-4 py-3">Shares</th>
                        <th className="px-4 py-3 text-right">Value</th>
                    </tr>
                </thead>
                <tbody className="divide-y divide-gray-700">
                    {reversedTrades.length === 0 ? (
                        <tr>
                            <td colSpan={5} className="px-4 py-4 text-center">No trades executed in this period.</td>
                        </tr>
                    ) : (
                        reversedTrades.map((trade, idx) => (
                            <tr key={idx} className="hover:bg-primary/50 transition-colors">
                                <td className="px-4 py-3 font-mono">{new Date(trade.date).toLocaleDateString()}</td>
                                <td className="px-4 py-3">
                                    <span className={`px-2 py-1 rounded text-xs font-bold ${trade.action.includes('BUY')
                                            ? 'bg-green-900/40 text-green-400'
                                            : trade.action.includes('STOP')
                                                ? 'bg-red-900/40 text-red-400'
                                                : 'bg-blue-900/40 text-blue-400'
                                        }`}>
                                        {trade.action}
                                    </span>
                                </td>
                                <td className="px-4 py-3">${trade.price.toFixed(2)}</td>
                                <td className="px-4 py-3">{trade.shares.toFixed(2)}</td>
                                <td className="px-4 py-3 text-right text-white">${trade.value.toLocaleString()}</td>
                            </tr>
                        ))
                    )}
                </tbody>
            </table>
        </div>
    );
}
