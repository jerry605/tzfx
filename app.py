from flask import Flask, send_file, request, jsonify, session
from datetime import timedelta
import os

app = Flask(__name__)
app.secret_key = 'tzfx-9f8a2b3c4d5e6f7a8b9c0d1e2f3a4b5c'
app.permanent_session_lifetime = timedelta(hours=24)

USERNAME = 'jerry'
PASSWORD = '123456'

INDEX_DATA = [
    {'name': '沪深300',    'code': 'CSI300',  'yearReturn': 12.5,  'pePct': 35, 'pbPct': 30, 'score': 72},
    {'name': '中证500',    'code': 'CSI500',  'yearReturn': 18.2,  'pePct': 25, 'pbPct': 22, 'score': 78},
    {'name': '中证1000',   'code': 'CSI1000', 'yearReturn': 22.8,  'pePct': 20, 'pbPct': 18, 'score': 83},
    {'name': '创业板指',   'code': 'GEM',     'yearReturn': -7.5,  'pePct': 55, 'pbPct': 48, 'score': 58},
    {'name': '科创50',     'code': 'STAR50',  'yearReturn': 5.2,   'pePct': 42, 'pbPct': 38, 'score': 63},
    {'name': '上证50',     'code': 'SSE50',   'yearReturn': 8.8,   'pePct': 28, 'pbPct': 25, 'score': 70},
    {'name': '恒生指数',   'code': 'HSI',     'yearReturn': 15.3,  'pePct': 18, 'pbPct': 15, 'score': 85},
    {'name': '纳斯达克100','code': 'NDX',     'yearReturn': 24.6,  'pePct': 75, 'pbPct': 80, 'score': 45},
]

PORTFOLIO = {
    'summary': {
        'totalValue': 730000,
        'totalCost':  500000,
        'profit':     230000,
        'profitRate': 46.0,
        'startDate':  '2024-01-01',
        'annualizedReturn': 16.2,
        'duration':   '2年6个月',
    },
    'holdings': [
        {'name': '沪深300ETF',    'code': '510300', 'cost': 100000, 'currentValue': 142000, 'returnRate':  42.0},
        {'name': '中证500ETF',    'code': '510500', 'cost':  80000, 'currentValue': 108800, 'returnRate':  36.0},
        {'name': '创业板ETF',     'code': '159915', 'cost':  60000, 'currentValue':  49200, 'returnRate': -18.0},
        {'name': '纳斯达克100ETF','code': '513100', 'cost': 120000, 'currentValue': 276000, 'returnRate': 130.0},
        {'name': '恒生科技ETF',   'code': '513180', 'cost':  70000, 'currentValue':  56000, 'returnRate': -20.0},
        {'name': '中证红利ETF',   'code': '515080', 'cost':  70000, 'currentValue':  98000, 'returnRate':  40.0},
    ],
}


@app.route('/')
def index():
    return send_file(os.path.join(app.root_path, 'templates', 'index.html'))


@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    if data and data.get('username') == USERNAME and data.get('password') == PASSWORD:
        session.permanent = True
        session['logged_in'] = True
        return jsonify({'success': True})
    return jsonify({'success': False, 'message': '用户名或密码错误'}), 401


@app.route('/api/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'success': True})


@app.route('/api/indexes')
def get_indexes():
    if not session.get('logged_in'):
        return jsonify({'error': '未授权'}), 401
    return jsonify(INDEX_DATA)


@app.route('/api/portfolio')
def get_portfolio():
    if not session.get('logged_in'):
        return jsonify({'error': '未授权'}), 401
    return jsonify(PORTFOLIO)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=False)
