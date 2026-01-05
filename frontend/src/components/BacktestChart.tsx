import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';

export default function BacktestChart({ data }: { data: number[] }) {
    const chartData = data.map((val, idx) => ({ index: idx, value: val }));

    return (
        <div className="w-full h-64 bg-accent/30 rounded p-4">
            <ResponsiveContainer width="100%" height="100%">
                <LineChart data={chartData}>
                    <XAxis dataKey="index" hide />
                    <YAxis domain={['auto', 'auto']} stroke="#8884d8" />
                    <Tooltip
                        contentStyle={{ backgroundColor: '#1A1A2E', border: 'none' }}
                        itemStyle={{ color: '#fff' }}
                    />
                    <Line
                        type="monotone"
                        dataKey="value"
                        stroke="#00ff88"
                        strokeWidth={2}
                        dot={false}
                    />
                </LineChart>
            </ResponsiveContainer>
        </div>
    );
}
