from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample tasks available when the app starts
tasks = [
    {"id": 1, "title": "Learn GitHub Actions", "done": False},
    {"id": 2, "title": "Build CI/CD Pipeline", "done": False},
]


@app.route("/")
def home():
    return jsonify({"message": "Welcome to Task Manager API"}), 200


@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks), 200


@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json(silent=True)

    # Return an error if the request has no JSON body or no title
    if not isinstance(data, dict) or not data.get("title"):
        return jsonify({"error": "Title is required"}), 400

    new_task = {
        "id": len(tasks) + 1,
        "title": data["title"],
        "done": False,
    }

    tasks.append(new_task)

    return jsonify(new_task), 201


if __name__ == "__main__":
    app.run(debug=True)
