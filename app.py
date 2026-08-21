from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Intentionally insecure for training purposes
PAYMENT_API_KEY = "SecureBank-Demo-Key-12345"


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "service": "securebank-payments"
    })


@app.route("/payments")
def get_payments():
    user_id = request.args.get("user_id")

    connection = sqlite3.connect("payments.db")
    cursor = connection.cursor()

    query = (
        "SELECT id, recipient, amount "
        "FROM payments WHERE user_id = '" + user_id + "'"
    )

    cursor.execute(query)
    payments = cursor.fetchall()

    connection.close()

    return jsonify(payments)


@app.route("/payment/create", methods=["POST"])
def create_payment():
    recipient = request.form.get("recipient")
    amount = request.form.get("amount")

    return jsonify({
        "status": "created",
        "recipient": recipient,
        "amount": amount,
        "api_key": PAYMENT_API_KEY
    })


if __name__ == "__main__":
    app.run(debug=False)