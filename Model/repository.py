"""Storage contract and SQLite implementation for financial records."""

import json
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Protocol


class FinanceRepository(Protocol):
    def get_user(self, user_id: str) -> dict | None: ...
    def list_income(self, user_id: str) -> list[dict]: ...
    def list_expenses(self, user_id: str) -> list[dict]: ...
    def seed_demo(self, data: dict) -> bool: ...


class SQLiteFinanceRepository:
    def __init__(self, path):
        self.path = str(path)
        Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as connection:
            connection.executescript("""
                CREATE TABLE IF NOT EXISTS users (
                    id TEXT PRIMARY KEY, name TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS income (
                    id TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id),
                    date TEXT NOT NULL, hours REAL NOT NULL, daily_hours TEXT NOT NULL,
                    hourly_rate_cents INTEGER NOT NULL, tax_rate_basis_points INTEGER NOT NULL,
                    gross_cents INTEGER NOT NULL, tax_cents INTEGER NOT NULL,
                    net_cents INTEGER NOT NULL, description TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS expenses (
                    id TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id),
                    date TEXT NOT NULL, category TEXT NOT NULL, amount_cents INTEGER NOT NULL,
                    description TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS income_user_date ON income(user_id, date);
                CREATE INDEX IF NOT EXISTS expenses_user_date ON expenses(user_id, date);
            """)

    @contextmanager
    def _connect(self):
        connection = sqlite3.connect(self.path, timeout=30)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        try:
            with connection:
                yield connection
        finally:
            connection.close()

    def get_user(self, user_id):
        with self._connect() as connection:
            row = connection.execute("SELECT id, name FROM users WHERE id = ?", (user_id,)).fetchone()
            return dict(row) if row else None

    def list_income(self, user_id):
        with self._connect() as connection:
            rows = connection.execute("SELECT * FROM income WHERE user_id = ? ORDER BY date, id", (user_id,)).fetchall()
            records = [dict(row) for row in rows]
            for record in records:
                record['daily_hours'] = json.loads(record['daily_hours'])
            return records

    def list_expenses(self, user_id):
        with self._connect() as connection:
            rows = connection.execute("SELECT * FROM expenses WHERE user_id = ? ORDER BY date, id", (user_id,)).fetchall()
            return [dict(row) for row in rows]

    def seed_demo(self, data):
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            user = data['user']
            if connection.execute("SELECT 1 FROM users WHERE id = ?", (user['id'],)).fetchone():
                return False
            connection.execute("INSERT INTO users (id, name) VALUES (?, ?)", (user['id'], user['name']))
            for record in data['income']:
                connection.execute("""INSERT INTO income VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""", (
                    record['id'], record['user_id'], record['date'], record['hours'],
                    json.dumps(record['daily_hours']), record['hourly_rate_cents'],
                    record['tax_rate_basis_points'], record['gross_cents'], record['tax_cents'],
                    record['net_cents'], record['description']))
            for record in data['expenses']:
                connection.execute("INSERT INTO expenses VALUES (?, ?, ?, ?, ?, ?)", (
                    record['id'], record['user_id'], record['date'], record['category'],
                    record['amount_cents'], record['description']))
        return True