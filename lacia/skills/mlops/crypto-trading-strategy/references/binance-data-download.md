# Binance Public Data Download

## Source
```
https://data.binance.vision/data/futures/um/monthly/klines/{symbol}/{interval}/
```

## Top 8 Coins (Futures Pairs)
BTCUSDT, ETHUSDT, BNBUSDT, SOLUSDT, XRPUSDT, ADAUSDT, DOGEUSDT, TRXUSDT

## All Timeframes (12)
1m, 3m, 5m, 15m, 30m, 1h, 2h, 4h, 6h, 8h, 12h, 1d

## Script (`download_data.py`)
- Uses ThreadPoolExecutor (10 workers) for parallel download
- Range: 2019-01 to current (~89 months)
- Total files: ~8,544 (8 × 12 × 89)
- Size: ~1.6GB compressed, ~33GB uncompressed (2.6x ratio)
- Time: ~6 min with threading
- Handles 404 gracefully (months that don't exist for some coins)
- Skips already-downloaded files based on size > 100 bytes

## Storage
```
/home/laciasupperai/trading_data/          # Compressed ZIPs
/home/laciasupperai/trading_data_unpacked/  # Uncompressed CSVs
```

## Download Script Template
```python
BASE_URL = "https://data.binance.vision/data/futures/um/monthly/klines"
OUT_DIR = "/home/laciasupperai/trading_data"

def download_file(sym, tf, month):
    filename = f"{sym}-{tf}-{month}.zip"
    filepath = os.path.join(OUT_DIR, sym, tf, filename)
    if os.path.exists(filepath) and os.path.getsize(filepath) > 100:
        return  # Already downloaded
    url = f"{BASE_URL}/{sym}/{tf}/{filename}"
    resp = requests.get(url, timeout=30)
    if resp.status_code == 200:
        with open(filepath, 'wb') as f:
            f.write(resp.content)
```

## CSV Format (after unzip)
```
open_time,open,high,low,close,volume,close_time,quote_volume,count,taker_buy_volume,taker_buy_quote_volume,ignore
1772323200000,66937.00,67000.00,66932.80,66962.30,127.955,...
```
- open_time: milliseconds (convert with `pd.to_datetime(ts, unit='ms', utc=True)`)
- Columns 0-5: timestamp, open, high, low, close, volume
- Monthly files, one file per month
