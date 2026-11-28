import sqlite3

def create_connection():
    return sqlite3.connect('data.db')

def create_db_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tracks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            artist TEXT NOT NULL,
            album TEXT,
            year INTEGER
        )
    ''')
    conn.commit()
    conn.close()

def insert_item(title, artist, album, year):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tracks (title, artist, album, year) VALUES (?, ?, ?, ?)",
        (title, artist, album, year)
    )
    conn.commit()
    conn.close()

def get_all_items():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tracks")
    items = cursor.fetchall()
    conn.close()
    return items

def get_item_by_id(item_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tracks WHERE id = ?", (item_id,))
    item = cursor.fetchone()
    conn.close()
    return item

def update_item(item_id, title, artist, album, year):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tracks SET title = ?, artist = ?, album = ?, year = ? WHERE id = ?",
        (title, artist, album, year, item_id)
    )
    conn.commit()
    conn.close()

def delete_item(item_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tracks WHERE id = ?", (item_id,))
    conn.commit()
    conn.close()
