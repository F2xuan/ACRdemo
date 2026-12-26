from flask import Flask, request

from app.auth import issue_token, login
from app.db import delete_order, find_user
from app.orders import export_receipt, load_rules, read_receipt
from app.payments import refund_order, send_receipt_email

app = Flask(__name__)


@app.route("/login", methods=["POST"])
def login_view():
    data = request.get_json()
    user = find_user(data["username"])
    if not user:
        return {"error": "user not found"}, 404
    login(data["username"], data["password"])
    return {"token": issue_token(user["id"], user["role"])}


@app.route("/orders/<order_id>", methods=["DELETE"])
def delete_order_view(order_id):
    delete_order(order_id)
    return {"deleted": order_id}


@app.route("/receipts/<name>")
def receipt_view(name):
    return {"content": read_receipt(name)}


@app.route("/export", methods=["POST"])
def export_view():
    data = request.get_json()
    return {"file": export_receipt(data["order_id"], data["filename"])}


@app.route("/rules", methods=["POST"])
def rules_view():
    return {"rules": load_rules(request.get_data(as_text=True))}


@app.route("/refund", methods=["POST"])
def refund_view():
    data = request.get_json()
    return refund_order(data["order_id"], data["amount"], data["reason"])


@app.route("/email-receipt", methods=["POST"])
def email_view():
    data = request.get_json()
    return {"result": send_receipt_email(data["email"], data["subject"])}


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
