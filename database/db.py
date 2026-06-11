import sqlite3

def init_db():
    conn = sqlite3.connect('acme.db')
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            is_admin BOOLEAN DEFAULT 0
        )
    ''')
    
    # Create comments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            content TEXT NOT NULL
        )
    ''')
    
    # Insert some dummy data
    try:
        cursor.execute("INSERT INTO users (username, password, is_admin) VALUES ('admin', 'password123', 1)")
        cursor.execute("INSERT INTO users (username, password, is_admin) VALUES ('jdoe', 'qwerty', 0)")
        cursor.execute("INSERT INTO users (username, password, is_admin) VALUES ('asmith', '123456', 0)")
        cursor.execute("INSERT INTO comments (username, content) VALUES ('jdoe', 'This is a great site!')")
    except sqlite3.IntegrityError:
        pass # Users already exist
        
    conn.commit()
    conn.close()

def get_db_connection():
    conn = sqlite3.connect('acme.db')
    conn.row_factory = sqlite3.Row
    return conn
