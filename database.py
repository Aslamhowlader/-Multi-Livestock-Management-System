import mysql.connector
from mysql.connector import Error, pooling
from datetime import datetime, date
import time

# ---------- Database Configuration ----------
DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "",
    "database": "livestock_db",
    "connection_timeout": 10,
    "autocommit": False,
    "charset": "utf8mb4",
    "use_unicode": True,
}

# ---------- Connection Pool ----------
_pool = None


def _init_pool():
    global _pool
    if _pool is not None:
        return _pool
    try:
        _pool = pooling.MySQLConnectionPool(
            pool_name="livestock_pool",
            pool_size=5,
            pool_reset_session=True,
            **DB_CONFIG,
        )
    except Error as e:
        raise RuntimeError(
            f"Could not create database pool: {e}\n"
            "Make sure XAMPP MySQL is running and 'livestock_db' exists."
        ) from e
    return _pool


def get_connection(retries=3):
    for i in range(retries):
        try:
            return _init_pool().get_connection()
        except Error as e:
            if i == retries - 1:
                raise RuntimeError(
                    f"Could not connect to database: {e}\n"
                    "Check: XAMPP MySQL running? Port 3306 free? 'livestock_db' exists?"
                ) from e
            time.sleep(0.2)


# ---------- Query Executor ----------
def execute(query, params=(), fetch=False, many=False):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        if many:
            cursor.executemany(query, params)
        else:
            cursor.execute(query, params)

        if fetch:
            return cursor.fetchall()

        conn.commit()
        if cursor.lastrowid:
            return cursor.lastrowid
        return cursor.rowcount
    except Error as e:
        try:
            conn.rollback()
        except Exception:
            pass
        raise RuntimeError(f"SQL error: {e}\nQuery: {query}") from e
    except Exception as e:
        try:
            conn.rollback()
        except Exception:
            pass
        raise RuntimeError(f"Unexpected error: {e}\nQuery: {query}") from e
    finally:
        try:
            cursor.close()
        finally:
            conn.close()


# ---------- Transactions ----------
def execute_transaction(statements):
    """
    Execute multiple statements in one transaction.
    Returns list of lastrowid/rowcount per statement.
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    results = []
    try:
        for query, params in statements:
            cursor.execute(query, params or ())
            results.append(cursor.lastrowid or cursor.rowcount)
        conn.commit()
        return results
    except Error as e:
        try:
            conn.rollback()
        except Exception:
            pass
        raise RuntimeError(f"Transaction failed: {e}") from e
    except Exception as e:
        try:
            conn.rollback()
        except Exception:
            pass
        raise RuntimeError(f"Transaction failed: {e}") from e
    finally:
        cursor.close()
        conn.close()


# ---------- Helpers ----------
def validate_date(s):
    if not s:
        return None
    if isinstance(s, datetime):
        return s.strftime("%Y-%m-%d")
    if isinstance(s, date):
        return s.strftime("%Y-%m-%d")
    try:
        datetime.strptime(str(s).strip(), "%Y-%m-%d")
        return str(s).strip()
    except Exception:
        return None


def validate_datetime(s):
    if not s:
        return None
    if isinstance(s, datetime):
        return s.strftime("%Y-%m-%d %H:%M:%S")
    try:
        datetime.strptime(str(s).strip(), "%Y-%m-%d %H:%M:%S")
        return str(s).strip()
    except Exception:
        return None


def to_float(s, name="Value"):
    if s is None or str(s).strip() == "":
        return None
    try:
        return float(s)
    except Exception:
        raise ValueError(f"{name} must be numeric (got: {s!r})")


def to_int(s, name="Value"):
    if s is None or str(s).strip() == "":
        return None
    try:
        return int(s)
    except Exception:
        raise ValueError(f"{name} must be an integer (got: {s!r})")