"""Masterblog API"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_swagger_ui import get_swaggerui_blueprint

app = Flask(__name__)
CORS(app)

SWAGGER_URL = "/api/docs"
API_URL = "/static/masterblog.json"

swagger_ui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={"app_name": "Masterblog API"},
)
app.register_blueprint(swagger_ui_blueprint, url_prefix=SWAGGER_URL)


POSTS = [
    {"id": 1, "title": "First post", "content": "This is the first post."},
    {"id": 2, "title": "Second post", "content": "This is the second post."},
]


@app.route("/api/posts", methods=["GET"])
def get_posts():
    """Fetch all blog posts, with optional sorting and direction."""

    sort_query = request.args.get("sort").lower() if request.args.get("sort") else None
    direction_query = request.args.get("direction")
    direction_fields = ("asc", "desc")
    sortable_fields = ("title", "content")

    if not sort_query and not direction_query:
        return jsonify(POSTS), 200

    if sort_query and sort_query not in sortable_fields:
        return (
            jsonify(
                {
                    "error": f"Invalid sort field '{sort_query}'. Allowed values are: {', '.join(sortable_fields)}"
                }
            ),
            400,
        )

    if direction_query and direction_query not in direction_fields:
        return (
            jsonify(
                {
                    "error": f"Invalid direction field '{direction_query}'. Allowed values are: {', '.join(direction_fields)}"
                }
            ),
            400,
        )

    if direction_query and not sort_query:
        return (
            jsonify(
                {
                    "error": "Direction query provided without a sort field. Please provide a sort field."
                }
            ),
            400,
        )

    if not direction_query:
        direction_query = "asc"

    sorted_posts = sorted(
        POSTS,
        key=lambda post: (
            post[sort_query].lower()
            if isinstance(post[sort_query], str)
            else post[sort_query]
        ),
        reverse=(direction_query == "desc"),
    )
    return jsonify(sorted_posts), 200


@app.route("/api/posts", methods=["POST"])
def create_post():
    """Create a new blog post."""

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


@app.route("/api/posts/<int:post_id>", methods=["DELETE"])
def delete_post(post_id):
    """Delete a blog post by its ID."""

    post = fetch_post_by_id(post_id)
    if post is None:
        return jsonify({"error": "Post not found."}), 404

    POSTS.remove(post)
    return jsonify(
        {"message": f"Post with id {post_id} has been deleted successfully."}
    ), 200


@app.route("/api/posts/<int:post_id>", methods=["PUT"])
def update_post(post_id):
    """Update a blog post by its ID."""

    post = fetch_post_by_id(post_id)
    if post is None:
        return jsonify({"error": "Post not found."}), 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid or missing JSON object."}), 400

    updates = {}
    invalid_fields = []

    for field in ("title", "content"):
        if field not in data:
            continue

        value = data[field]
        if not isinstance(value, str) or not value.strip():
            invalid_fields.append(field)
        else:
            updates[field] = value.strip()

    if invalid_fields:
        return jsonify(
            {"error": f"Invalid value for: {', '.join(invalid_fields)}"}
        ), 400

    post.update(updates)

    return jsonify(post), 200


@app.route("/api/posts/search", methods=["GET"])
def search_posts():
    """Search for blog posts by title or content."""

    title_query = request.args.get("title")
    content_query = request.args.get("content")

    if not title_query and not content_query:
        return jsonify(POSTS), 200

    results = [
        post
        for post in POSTS
        if (title_query and title_query.lower() in post["title"].lower())
        or (content_query and content_query.lower() in post["content"].lower())
    ]
    return jsonify(results), 200


def fetch_post_by_id(post_id):
    """Fetch a blog post by its ID."""
    for post in POSTS:
        if post["id"] == post_id:
            return post
    return None


if __name__ == "__main__":
    # Run the Flask app on all available IP addresses
    app.run(host="0.0.0.0", port=5002, debug=False)
