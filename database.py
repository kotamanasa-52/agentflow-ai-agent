
import sqlite3
from pathlib import Path
from datetime import datetime

# Database file location
DB_PATH = Path(__file__).resolve().parent / "agentflow.db"


def get_connection():
    """Connect to the SQLite database."""
    return sqlite3.connect(DB_PATH)


def init_db():
    """Create the required database tables."""

    conn = get_connection()
    cursor = conn.cursor()

    # Store user memories
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            memory_key TEXT UNIQUE NOT NULL,
            memory_value TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    # Store conversation history
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def save_memory(key, value):
    """Save or update information in memory."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO memories (memory_key, memory_value, created_at)
        VALUES (?, ?, ?)
        ON CONFLICT(memory_key)
        DO UPDATE SET
            memory_value = excluded.memory_value,
            created_at = excluded.created_at
    """, (key, value, datetime.now().isoformat()))

    conn.commit()
    conn.close()

    return "Memory saved successfully!"


def get_memory(key):
    """Retrieve a specific memory."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT memory_value FROM memories WHERE memory_key = ?",
        (key,)
    )

    result = cursor.fetchone()
    conn.close()

    return result[0] if result else None


def get_all_memories():
    """Retrieve all saved memories."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT memory_key, memory_value FROM memories")
    results = cursor.fetchall()

    conn.close()
    return results


def save_chat(role, message):
    """Save a conversation message."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO chat_history (role, message, created_at)
        VALUES (?, ?, ?)
    """, (role, message, datetime.now().isoformat()))

    conn.commit()
    conn.close()


def get_chat_history():
    """Retrieve conversation history."""

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT role, message FROM chat_history
        ORDER BY id ASC
    """)

    results = cursor.fetchall()
    conn.close()

    return results
def search_memory(keyword):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT memory_key, memory_value
        FROM memories
        WHERE LOWER(memory_key) LIKE ?
           OR LOWER(memory_value) LIKE ?
    """, (f"%{keyword.lower()}%", f"%{keyword.lower()}%"))

    results = cursor.fetchall()
    conn.close()

    return results
