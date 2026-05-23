import sqlite3
from config import DATABASE_NAME
def init_db():
    conn=sqlite3.connect(DATABASE_NAME)
    return conn
def create_table():
    try:
        conn=init_db()
        cursor=conn.cursor()
        cursor.execute("""
                   CREATE TABLE IF NOT EXISTS items(
                       id INTEGER PRIMARY KEY AUTOINCREMENT ,
                       item VARCHAR(20),
                       status VARCHAR(20))""" )
        conn.commit()
        conn.close()
        print("table created/already exits")
    except Exception as e:
        print(f"error creating table:{e}")
def add_item(item_name):
    try:
        conn=init_db()
        cursor=conn.cursor()
        cursor.execute("INSERT INTO items(item,status) VALUES(?,?)",(item_name,"pending"))
        item_id = cursor.lastrowid
        conn.commit()
       
        conn.close()
        return item_id
     
    except Exception as e:
        print(f"error inserting item:{e}")       
        return None
def mark_completed(item_id):
    try:
        conn=init_db()
        cursor=conn.cursor()
        cursor.execute("UPDATE items SET status=? WHERE id=?",("completed",item_id))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"error updating item{item_id}:{e}")
        return False
    
    
