# pandas 3.x / scikit-learn 1.8+ Compatibility Fixes

## pandas 3.x Breaking Changes

### Timestamp.floor() frequency aliases
```python
# OLD (broken in pandas 3.x)
start_ts = (now - pd.DateOffset(months=months)).floor("T")

# NEW
start_ts = (now - pd.DateOffset(months=months)).floor("min")
```
Error: `ValueError: Invalid frequency: T. Failed to parse with error message: KeyError('T'). Did you mean min?`

### Timestamp.utcnow() deprecation
```python
# OLD (deprecated)
now = pd.Timestamp.utcnow().tz_localize("UTC")

# NEW
now = pd.Timestamp.now("UTC")
```
Warning: `Pandas4Warning: Timestamp.utcnow is deprecated`

## scikit-learn 1.8+ Breaking Changes

### LogisticRegression multi_class parameter
```python
# OLD (broken in sklearn 1.8+)
LogisticRegression(max_iter=1000, multi_class='multinomial', class_weight=class_weight)

# NEW (multinomial is now default for multi-class)
LogisticRegression(max_iter=1000, class_weight=class_weight)
```
The `multi_class='multinomial'` was the default behavior and the explicit param was removed.

## xgboost Installation (Debian/Ubuntu)

System Python on Debian/Ubuntu uses externally-managed-environment:
```bash
pip install xgboost --break-system-packages
```
