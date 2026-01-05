
export default function RiskGauge({ score }: { score: number }) {
    // Simple CSS gauge
    const rotation = (score / 100) * 180;

    const getColor = (s: number) => {
        if (s < 33) return 'text-green-500';
        if (s < 66) return 'text-yellow-500';
        return 'text-red-500';
    };

    return (
        <div className="relative flex flex-col items-center justify-center p-4">
            <div className="w-32 h-16 overflow-hidden bg-gray-700 rounded-t-full">
                <div
                    className="w-full h-full origin-bottom transform transition-transform duration-1000 bg-gradient-to-r from-green-500 via-yellow-500 to-red-500"
                    style={{ transform: `rotate(${rotation - 180}deg)` }}
                />
            </div>
            <div className={`mt-2 text-2xl font-bold ${getColor(score)}`}>
                {score.toFixed(1)} / 100
            </div>
            <div className="text-xs text-gray-400">Risk Score</div>
        </div>
    );
}
