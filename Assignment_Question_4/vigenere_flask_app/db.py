import sqlite3

def init_db():
    conn = sqlite3.connect('keys.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS keys (
            file_id TEXT PRIMARY KEY,
            secret_key TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def save_key(file_id, key):
    conn = sqlite3.connect('keys.db')
    c = conn.cursor()
    c.execute('INSERT INTO keys (file_id, secret_key) VALUES (?, ?)', (file_id, key))
    conn.commit()
    conn.close()

def get_key(file_id):
    conn = sqlite3.connect('keys.db')
    c = conn.cursor()
    c.execute('SELECT secret_key FROM keys WHERE file_id = ?', (file_id,))
    row = c.fetchone()
    conn.close()
    return row[0] if row else None
