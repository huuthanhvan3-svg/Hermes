# Process Management & Output Buffering

## Problem: Background Process Output Buffering

When running long Python scripts as background processes through Hermes, output buffering makes it impossible to track progress:

```bash
# BAD: pipe through tee causes full buffering
python3 script.py 2>&1 | tee /tmp/log.txt

# GOOD: use python3 -u with direct redirect
python3 -u script.py > /tmp/log.txt 2>&1
```

Even with `python -u`, some output may still be buffered by the shell. The most reliable approach is to use `nohup`:

```bash
nohup python3 -u script.py > /tmp/log.txt 2>&1 &
echo "PID: $!"
```

## Checking Process Health

Don't rely on log output alone. Always verify with:
```bash
ps aux | grep script_name | grep -v grep
# Check CPU% — should be >100% for multi-core
# Check TIME — how long it's been running
```

## Killing Stale Processes

Before starting a new run, check for and kill leftover processes:
```bash
pkill -9 -f optimize_trading_model
# or
kill -9 <PID>
```

## Process Timeout

Hermes background processes may be killed after session timeout (~30-60 min). For runs that take longer:
- Use `nohup` to detach from session
- Or use `screen`/`tmux` for persistent sessions
- Or break the pipeline into smaller stages

## Relative Path Issues

Cronjobs and background processes may have a different CWD than expected. Always use absolute paths:
```python
# BAD
DATA_CSV = 'data/btcusdt_perp_5m_with_indicators.csv'

# GOOD
DATA_CSV = '/home/laciasupperai/ml-btc-gpt5/data/btcusdt_perp_5m_with_indicators.csv'
```
