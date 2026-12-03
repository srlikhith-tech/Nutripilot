import os
import sqlite3
from flask import g
from config import DATABASE_URL, DB_PATH

DEFAULTS = dict(name="Friend", age="28", sex="male", height="172", weight="70",
                activity="1.55", goal="maintain", diet="nonveg", allergies="",
                water_goal="8", theme="dark", accent="#7c5cff", api_key="")


class _PgConnection:
    """Thin adapter matching the sqlite3 connection interface used by the app."""

    def __init__(self, conn):
        self._conn = conn

    def execute(self, sql, params=()):
        cur = self._conn.cursor()
        cur.execute(sql.replace("?", "%s"), params)
        return cur

    def commit(self):
        self._conn.commit()

    def close(self):
        self._conn.close()


def _is_postgres():
    return DATABASE_URL.startswith("postgresql://")


def _connect():
    if _is_postgres():
        import psycopg2
        from psycopg2.extras import RealDictCursor
        return _PgConnection(psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor))
    db_dir = os.path.dirname(os.path.abspath(DB_PATH))
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, timeout=30)
    conn.row_factory = sqlite3.Row
    return conn


def get_db():
    if "db" not in g:
        g.db = _connect()
    return g.db


def close_db(_=None):
    d = g.pop("db", None)
    if d:
        d.close()


def init_db():
    c = _connect()
    try:
        if _is_postgres():
            c.execute("SELECT pg_advisory_lock(8421001)")
        else:
            c.execute("PRAGMA journal_mode=WAL")
        c.execute("CREATE TABLE IF NOT EXISTS settings(k TEXT PRIMARY KEY, v TEXT)")
        if _is_postgres():
            c.execute("""CREATE TABLE IF NOT EXISTS log(id SERIAL PRIMARY KEY,
                day TEXT, slot TEXT, name TEXT, kcal DOUBLE PRECISION, p DOUBLE PRECISION, c DOUBLE PRECISION, f DOUBLE PRECISION)""")
        else:
            c.execute("""CREATE TABLE IF NOT EXISTS log(id INTEGER PRIMARY KEY AUTOINCREMENT,
                day TEXT, slot TEXT, name TEXT, kcal REAL, p REAL, c REAL, f REAL)""")
        c.execute("CREATE TABLE IF NOT EXISTS water(day TEXT PRIMARY KEY, glasses INTEGER)")
        if _is_postgres():
            c.execute("SELECT pg_advisory_unlock(8421001)")
        c.commit()
    finally:
        c.close()


def get_settings():
    s = dict(DEFAULTS)
    s.update({r["k"]: r["v"] for r in get_db().execute("SELECT k,v FROM settings")})
    return s


def save_settings(d):
    db = get_db()
    for k, v in d.items():
        db.execute(
            "INSERT INTO settings(k, v) VALUES(?, ?) ON CONFLICT(k) DO UPDATE SET v = excluded.v",
            (k, v),
        )
    db.commit()
