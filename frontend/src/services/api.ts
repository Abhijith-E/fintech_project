import axios from 'axios';

const API_URL = 'http://localhost:8000/api/v1';

const api = axios.create({
    baseURL: API_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

api.interceptors.request.use((config) => {
    const token = localStorage.getItem('token');
    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
});

export const auth = {
    login: (data: any) => {
        // Force form-urlencoded for OAuth2
        const params = new URLSearchParams();
        params.append('username', data.username);
        params.append('password', data.password);
        return api.post('/login/access-token', params, {
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded'
            }
        });
    },
    register: (data: any) => api.post('/users/', data),
};

export const ml = {
    analyze: (ticker: string) => api.post('/ml/analysis', { ticker }),
};

export const strategy = {
    backtest: (ticker: string, initial_capital: number = 10000, stop_loss_pct: number = 0.05) =>
        api.post('/strategy/run', { ticker, initial_capital, stop_loss_pct }),
};

export const watchlist = {
    getAll: () => api.get('/watchlist/'),
    add: (ticker: string) => api.post('/watchlist/', { ticker }),
    remove: (ticker: string) => api.delete(`/watchlist/${ticker}`),
};

export const scanner = {
    scan: (top_n: number = 5) => api.get(`/market/scan?top_n=${top_n}`),
    search: (q: string) => api.get(`/market/search?q=${q}`),
};

export default api;
