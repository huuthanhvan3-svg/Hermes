# Schema bộ nhớ LACIA (dẫn xuất từ source)

Dưới đây là các `CREATE TABLE` trong `lacia_memory.py` gốc, giữ nguyên để mô tả cấu trúc.
Database không được khôi phục; đây chỉ là tài liệu schema cho code mới.

## `decisions`

```sql
CREATE TABLE IF NOT EXISTS decisions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT (datetime('now','localtime')),
            category TEXT NOT NULL,
            decision TEXT NOT NULL,
            rationale TEXT,
            expected_outcome TEXT,
            actual_outcome TEXT,
            edge_used TEXT,
            confidence REAL,
            was_correct INTEGER,
            lessons TEXT,
            result_ev REAL
)

## `patterns`

```sql
CREATE TABLE IF NOT EXISTS patterns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT,
            pattern TEXT NOT NULL UNIQUE,
            first_observed TEXT DEFAULT (datetime('now','localtime')),
            last_observed TEXT DEFAULT (datetime('now','localtime')),
            evidence TEXT,
            counter_evidence TEXT,
            confidence REAL DEFAULT 0.5,
            status TEXT DEFAULT 'active'
)

## `predictions`

```sql
CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT (datetime('now','localtime')),
            prediction TEXT NOT NULL,
            probability REAL,
            time_horizon TEXT,
            actual_result TEXT,
            outcome REAL,
            calibration_note TEXT
)

## `core_checks`

```sql
CREATE TABLE IF NOT EXISTS core_checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT (datetime('now','localtime')),
            session_id TEXT,
            drift_detected TEXT,
            core_locks_broken TEXT,
            action_taken TEXT,
            notes TEXT
)

## `edges`

```sql
CREATE TABLE IF NOT EXISTS edges (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            description TEXT,
            strategy TEXT,
            success_rate REAL,
            total_trades INTEGER DEFAULT 0,
            win_trades INTEGER DEFAULT 0,
            total_ev REAL,
            first_used TEXT DEFAULT (datetime('now','localtime')),
            last_used TEXT DEFAULT (datetime('now','localtime')),
            status TEXT DEFAULT 'active'
)

## `daily_logs`

```sql
CREATE TABLE IF NOT EXISTS daily_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            log_date TEXT UNIQUE NOT NULL,
            summary TEXT,
            decisions_count INTEGER DEFAULT 0,
            edge_hits INTEGER DEFAULT 0,
            mistakes INTEGER DEFAULT 0,
            homo_deus_progress TEXT
)

Tổng số bảng phát hiện: 6.
