from flask import Flask, jsonify, request
from app.logger import setup_logger
import os

app = Flask(__name__)
logger = setup_logger()

# In-memory data store
items = [
    {"id": 1, "name": "Item 1", "description": "First item"},
    {"id": 2, "name": "Item 2", "description": "Second item"}
]

@app.before_request
def log_request():
    logger.info(f"Request: {request.method} {request.path} from {request.remote_addr}")

@app.after_request
def log_response(response):
    logger.info(f"Response: {response.status_code} for {request.method} {request.path}")
    return response

@app.errorhandler(404)
def not_found(error):
    logger.warning(f"404 error: {request.path}")
    return jsonify({"error": "Resource not found", "status": 404}), 404

@app.errorhandler(500)
def internal_error(error):
    logger.error(f"500 error: {str(error)}")
    return jsonify({"error": "Internal server error", "status": 500}), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "flask-microservice",
        "version": "1.0.0"
    }), 200

@app.route('/api/items', methods=['GET'])
def get_items():
    return jsonify({
        "status": "success",
        "data": items,
        "count": len(items)
    }), 200

@app.route('/api/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    item = next((i for i in items if i["id"] == item_id), None)
    if item:
        return jsonify({"status": "success", "data": item}), 200
    return jsonify({"status": "error", "message": "Item not found"}), 404

@app.route('/api/items', methods=['POST'])
def create_item():
    data = request.get_json()
    if not data or 'name' not in data:
        return jsonify({"status": "error", "message": "Name is required"}), 400
    
    new_item = {
        "id": max([i["id"] for i in items]) + 1 if items else 1,
        "name": data["name"],
        "description": data.get("description", "")
    }
    items.append(new_item)
    logger.info(f"Created new item: {new_item['id']}")
    return jsonify({"status": "success", "data": new_item}), 201

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    logger.info(f"Starting Flask microservice on port {port}")
    app.run(host='0.0.0.0', port=port, debug=False)
