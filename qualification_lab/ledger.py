"""Deliberately faulty durable ledger, used only for qualification."""
import sqlite3

def apply(db, merchant, request_id, amount):
    con=sqlite3.connect(db,timeout=10)
    try:
        con.execute("CREATE TABLE IF NOT EXISTS ledger (merchant TEXT, request_id TEXT, amount INTEGER)")
        con.execute("INSERT INTO ledger VALUES (?,?,?)",(merchant,request_id,amount))
        con.commit()
        return con.execute("SELECT SUM(amount) FROM ledger").fetchone()[0]
    finally:
        con.close()
