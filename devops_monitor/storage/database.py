import sqlite3
from pathlib import Path


DB_PATH = Path("devops_monitor.db")


def initialize_database():
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            cpu REAL NOT NULL,
            memory REAL NOT NULL,
            disk REAL NOT NULL
        )
    """)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS api_metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            url TEXT NOT NULL,
            status_code INTEGER,
            response_time_ms REAL NOT NULL,
            healthy BOOLEAN NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_metrics(cpu, memory, disk):
    connection = sqlite3.connect(DB_PATH)

    connection.execute(
        """
        INSERT INTO metrics (cpu, memory, disk)
        VALUES (?, ?, ?)
        """,
        (cpu, memory, disk),
    )

    connection.commit()
    connection.close()
def save_api_metrics(url, status_code, response_time_ms, healthy):
    connection = sqlite3.connect(DB_PATH)

    connection.execute(
        """
        INSERT INTO api_metrics (
            url,
            status_code,
            response_time_ms,
            healthy
        )
        VALUES (?, ?, ?, ?)
        """,
        (url, status_code, response_time_ms, healthy),
    )

    connection.commit()
    connection.close()

def get_metrics(limit=60):
    connection = sqlite3.connect(DB_PATH)

    cursor = connection.execute(
        """
        SELECT timestamp, cpu, memory, disk
        FROM metrics
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,),
    )

    rows = cursor.fetchall()
    connection.close()

    return rows[::-1]
def get_api_metrics(limit=60):
    connection = sqlite3.connect(DB_PATH)

    cursor = connection.execute(
        """
        SELECT timestamp, url, status_code, response_time_ms, healthy
        FROM api_metrics
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,),
    )

    rows = cursor.fetchall()
    connection.close()

    return rows[::-1]