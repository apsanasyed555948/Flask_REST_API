
from flask import Flask, request, jsonify

app = Flask(__name__)

# Temporary storage for users
users = []


# Home API - GET
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to Flask REST API",
        "status": "Running successfully"
    })


# Add User API - POST
@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json(silent=True)

    if not isinstance(data, dict) or not data:
        return jsonify({
            "error": "Invalid JSON data"
        }), 400

    if "name" not in data or "course" not in data:
        return jsonify({
            "error": "Name and course are required"
        }), 400

    if not isinstance(data["name"], str) or not data["name"].strip():
        return jsonify({"error": "Invalid name"}), 400

    if not isinstance(data["course"], str) or not data["course"].strip():
        return jsonify({"error": "Invalid course"}), 400

    data["id"] = len(users) + 1
    users.append(data)

    return jsonify({
        "message": "User added successfully",
        "user": data
    }), 201


# Get All Users API - GET
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)


# Get User by ID API - GET
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    for user in users:
        if user["id"] == user_id:
            return jsonify(user)

    return jsonify({
        "error": "User not found"
    }), 404


# Run Flask Server
if __name__ == "__main__":
    app.run(debug=True)
