import sqlite3

def initialize(conn):
    conn.execute('CREATE TABLE IF NOT EXISTS payments (request_id TEXT, amount INTEGER)')
    conn.commit()

def charge(conn, request_id, amount):
    if amount <= 0:
        raise ValueError('amount must be positive')
    conn.execute('INSERT INTO payments(request_id, amount) VALUES (?, ?)', (request_id, amount))
    conn.commit()
    return amount

def total(conn):
    return conn.execute('SELECT COALESCE(SUM(amount), 0) FROM payments').fetchone()[0]
