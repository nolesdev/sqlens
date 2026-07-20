# sqlens

Slow SQL queries kill app performance and developers have no easy way to understand EXPLAIN plans.
sqlens is a CLI + web tool that analyzes SQL queries, shows EXPLAIN/EXPLAIN ANALYZE output visually, suggests indexes, and detects anti-patterns.

## Features
- Connect to PostgreSQL, MySQL, SQLite
- Parse EXPLAIN ANALYZE output and display as visual tree
- Detect anti-patterns: SELECT *, missing WHERE index, N+1 patterns
- Suggest CREATE INDEX statements
- Query history and performance tracking
- Dark-themed web dashboard

## Installation

```bash
pip install -r requirements.txt
pip install -e .
```

## Usage

CLI usage:
- `sqlens analyze "SELECT * FROM users WHERE email = 'x'" --db postgres://...`
- `sqlens watch --db postgres://... --slow-threshold 100ms` — monitor slow queries
- `sqlens serve --port 8080` — web UI
