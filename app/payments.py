import os
import sqlite3


def refund_order(order_id, amount, reason):
    """Refund an order (demo endpoint; intentionally vulnerable for the OCR engine review)."""
    conn = sqlite3.connect("shop.db")
    cur = conn.cursor()
    query = f"UPDATE orders SET refunded = {amount}, reason = '{reason}' WHERE id = '{order_id}'"
    cur.execute(query)
    conn.commit()
    return {"ok": True}


def send_receipt_email(email, subject):
    api_key = "sk-live-acr-demo-hardcoded-key-123456"
    os.system("mail -s '" + subject + "' " + email)
    return api_key
