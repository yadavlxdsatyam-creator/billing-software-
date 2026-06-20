import sqlite3
from src.config import DB_PATH

def get_connection():
    """Establishes a reliable connection to the local database file."""
    return sqlite3.connect(DB_PATH)

def init_db():
    """Initializes tables for customers and products if they do not exist."""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Create customer memory ledger
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            address TEXT,
            gstin TEXT,
            state_code TEXT
        )
    ''')
    
    # Create product memory ledger
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT UNIQUE,
            hsn_code TEXT,
            rate REAL
        )
    ''')
    
    conn.commit()
    conn.close()

def save_customer(name, address, gstin, state_code):
    """Saves a new customer or updates an existing customer's records."""
    if not name.strip():
        return
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO customers (name, address, gstin, state_code)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(name) DO UPDATE SET
            address=excluded.address,
            gstin=excluded.gstin,
            state_code=excluded.state_code
    ''', (name.strip(), address.strip(), gstin.strip(), state_code.strip()))
    conn.commit()
    conn.close()

def save_product(description, hsn_code, rate):
    """Saves a unique product line description and stores its latest baseline rate."""
    if not description.strip():
        return
    conn = get_connection()
    cursor = conn.cursor()
    try:
        rate_val = float(rate)
    except ValueError:
        rate_val = 0.0
        
    cursor.execute('''
        INSERT INTO products (description, hsn_code, rate)
        VALUES (?, ?, ?)
        ON CONFLICT(description) DO UPDATE SET
            hsn_code=excluded.hsn_code,
            rate=excluded.rate
    ''', (description.strip(), hsn_code.strip(), rate_val))
    conn.commit()
    conn.close()

def search_customers(query):
    """Fetches matching client names matching the user's typing query."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT name, address, gstin, state_code FROM customers WHERE name LIKE ?", 
        ('%' + query + '%',)
    )
    results = cursor.fetchall()
    conn.close()
    return results

def search_products(query):
    """Fetches matching product description templates matching user input."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT description, hsn_code, rate FROM products WHERE description LIKE ?", 
        ('%' + query + '%',)
    )
    results = cursor.fetchall()
    conn.close()
    return results