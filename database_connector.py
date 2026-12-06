import sqlite3

DB_NAME = "data.db"


def create_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_db_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT NOT NULL DEFAULT 'Середній',
            status TEXT NOT NULL DEFAULT 'Нове'
        )
    ''')
    conn.commit()
    conn.close()


def insert_item(title, description, priority, status):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tasks (title, description, priority, status) VALUES (?, ?, ?, ?)",
        (title, description, priority, status)
    )
    conn.commit()
    conn.close()


def get_all_items():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
    items = cursor.fetchall()
    conn.close()
    return items


def get_item_by_id(item_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (item_id,))
    item = cursor.fetchone()
    conn.close()
    return item


def update_item(item_id, title, description, priority, status):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tasks SET title = ?, description = ?, priority = ?, status = ? WHERE id = ?",
        (title, description, priority, status, item_id)
    )
    conn.commit()
    conn.close()


def delete_item(item_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (item_id,))
    conn.commit()
    conn.close()