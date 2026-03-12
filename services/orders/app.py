import os
import sys
from flask import Flask, request, jsonify
import requests
import logging

app = Flask(__name__)

logging.basicConfig(stream=sys.stdout, level=logging.INFO)

USERS_SERVICE_URL = os.getenv('USERS_SERVICE_URL', 'http://users-service:5000')

orders = []

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"}), 200

@app.route('/orders', methods=['POST'])
def create_order():
    data = request.get_json()
    user_id = data.get('user_id')
    item = data.get('item')
    if not user_id or not item:
        return jsonify({"error": "user_id and item are required"}), 400

    try:
        resp = requests.get(f"{USERS_SERVICE_URL}/users/{user_id}")
        if resp.status_code != 200:
            return jsonify({"error": "User not found"}), 404
        user_data = resp.json()
    except requests.exceptions.RequestException as e:
        app.logger.error(f"Error calling users service: {e}")
        return jsonify({"error": "Users service unavailable"}), 503

    order_id = len(orders) + 1
    order = {
        "id": order_id,
        "user_id": user_id,
        "user_name": user_data['name'],
        "item": item
    }
    orders.append(order)
    return jsonify(order), 201

@app.route('/orders', methods=['GET'])
def list_orders():
    return jsonify(orders)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=False)