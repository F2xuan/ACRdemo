import sqlite3


def find_user(username):
    conn = sqlite3.connect("shop.db")
    cur = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return cur.execute(query).fetchall()


def delete_order(order_id):
    conn = sqlite3.connect("shop.db")
    cur = conn.cursor()
    sql = "DELETE FROM orders WHERE id = " + order_id
    cur.execute(sql)
    conn.commit()
