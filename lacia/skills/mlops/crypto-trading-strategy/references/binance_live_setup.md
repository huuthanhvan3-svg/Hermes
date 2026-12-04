# Binance Futures Live Setup (Testnet)

## API Key Setup

1. Login: https://testnet.binancefuture.com/
2. Dashboard → API → Create API Key
3. Save key + secret to `.env` file:
```
BINANCE_TESTNET_API_KEY=xxx
BINANCE_TESTNET_SECRET=xxx
```

## Critical: Margin Type Order

**Binance defaults to CROSS margin. MUST change to ISOLATED before trading.**

```python
# Step order matters:
futures_request('POST', '/fapi/v1/marginType', 
    {'symbol':'SOLUSDT', 'marginType':'ISOLATED'}, signed=True)  # 1st
futures_request('POST', '/fapi/v1/leverage', 
    {'symbol':'SOLUSDT', 'leverage':3}, signed=True)              # 2nd
```

If position exists: close with market order, wait 2s, retry.

## Position Sizing

```python
actual_bal = get_balance()         # Balance thật từ API
MARGIN_PCT = 0.10                   # 10% = $500 (với $5k balance)
RISK_PCT = 0.02                     # 2% risk = $100
sl_dist = 1.5 * atr(14)
qty_by_risk = round(RISK_PCT * actual_bal / sl_dist * LEV, 1)
qty_by_margin = round(MARGIN_PCT * actual_bal * LEV / price, 1)
qty = min(qty_by_risk, qty_by_margin) if qty_by_risk > 0 else qty_by_margin
```

## API Signature (URL must be built manually)

```python
server_time = requests.get(BASE + '/fapi/v1/time').json()['serverTime']
params['timestamp'] = server_time
params['recvWindow'] = 10000
query = '&'.join(f'{k}={v}' for k,v in sorted(params.items()))
sig = hmac.new(SECRET.encode(), query.encode(), hashlib.sha256).hexdigest()
url = BASE + path + '?' + query + '&signature=' + sig
requests.request(method, url, headers={'X-MBX-APIKEY': API_KEY})
```

## Files

- Script: `/home/laciasupperai/ml-btc-gpt5/live_smc.py`
- API keys: `/home/laciasupperai/ml-btc-gpt5/.env`
- Market query: `/home/laciasupperai/ml-btc-gpt5/query_market.py`

## Testnet Notes

- Resets periodically → balance về $0 → Faucet: testnet.binancefuture.com
- Price mirrors real Binance, delay ~1-5s
- SOLUSDT min qty: 0.1
