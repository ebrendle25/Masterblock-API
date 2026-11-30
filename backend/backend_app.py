from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # This will enable CORS for all routes

POSTS = [
    {"id": 1, "title": "First post", "content": "This is the first post."},
    {"id": 2, "title": "Second post", "content": "This is the second post."},
]


@app.route("/api/posts", methods=["GET"])
def get_posts():
    return jsonify(POSTS)


@app.route("/api/posts", methods=["POST"])
def create_post():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid or missing JSON object."}), 400

    title = data.get("title")
    content = data.get("content")

    missing_fields = []

    if not isinstance(title, str) or not title.strip():
        missing_fields.append("title")

    if not isinstance(content, str) or not content.strip():
        missing_fields.append("content")

    if missing_fields:
        return jsonify(
            {"error": f"The following fields are required: {', '.join(missing_fields)}"}
        ), 400

    new_id = max(post["id"] for post in POSTS) + 1 if POSTS else 1

    new_post = {
        "id": new_id,
        "title": title.strip(),
        "content": content.strip(),
    }
    POSTS.append(new_post)

    return jsonify(new_post), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
