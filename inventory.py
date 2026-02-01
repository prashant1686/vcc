from flask import Flask, jsonify

app = Flask(__name__)

inventory_db = {
    "1": {"name": "Laptop", "stock": 10},
    "2": {"name": "Mouse", "stock": 50},
    "3": {"name": "KeyBoard", "stock": 30}
}

@app.route('/inventory', methods=['GET'])
def get_inventory():
    return jsonify(inventory_db)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)