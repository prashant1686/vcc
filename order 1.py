# order.py (On VM 2)
from flask import Flask, jsonify
import requests

app = Flask(__name__)

VM1_IP_ADDRESS = "192.168.100.3" 
INVENTORY_URL = f"http://{VM1_IP_ADDRESS}:5000/inventory"

@app.route('/get-all-items', methods=['GET'])
def get_items_from_store():
    try:
        # 1. Connect to VM 1
        response = requests.get(INVENTORY_URL)
        
        if response.status_code == 200:
            return jsonify({
                "message": "Successfully fetched from Inventory VM",
                "available_stock": response.json()
            })
        else:
            return jsonify({"error": "Failed to fetch data from Inventory VM"}), 500
            
    except requests.exceptions.ConnectionError:
        return jsonify({"error": f"Could not connect to {VM1_IP_ADDRESS}. Is VM 1 running?"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)