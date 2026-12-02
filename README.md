# Masterblog API

A small blog application with a Flask REST API backend and a simple Flask frontend.
Posts can be listed, sorted, searched, created, updated and deleted.
The API is documented with Swagger UI.

## Features

- List all posts, optionally sorted by `title` or `content` (`asc` / `desc`)
- Create, update and delete posts
- Search posts by title and/or content (case-insensitive)
- Input validation with meaningful error messages (`400`, `404`)
- CORS enabled, so the frontend can talk to the backend on a different port
- Interactive API documentation via Swagger UI

## Project structure

```
Masterblog-API/
├── backend/
│   ├── backend_app.py        # REST API (port 5002)
│   └── static/
│       └── masterblog.json   # Swagger / OpenAPI definition
├── frontend/
│   ├── frontend_app.py       # Serves the web UI (port 5001)
│   ├── templates/
│   │   └── index.html
│   └── static/
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone https://github.com/ebrendle25/Masterblog-API.git
cd Masterblog-API

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

## Running the app

Backend and frontend run as two separate servers. Start each in its own terminal:

```bash
# Terminal 1 – backend
python backend/backend_app.py
```

```bash
# Terminal 2 – frontend
python frontend/frontend_app.py
```

Then open:

- Frontend: <http://127.0.0.1:5001>
- API docs (Swagger UI): <http://127.0.0.1:5002/api/docs>

In the frontend, enter `http://127.0.0.1:5002/api` as the API base URL and click **Load Posts**.

## API endpoints

| Method   | Endpoint                | Description                          |
|----------|-------------------------|--------------------------------------|
| `GET`    | `/api/posts`            | List all posts (optional sorting)    |
| `POST`   | `/api/posts`            | Create a new post                    |
| `PUT`    | `/api/posts/<post_id>`  | Update an existing post              |
| `DELETE` | `/api/posts/<post_id>`  | Delete a post                        |
| `GET`    | `/api/posts/search`     | Search posts by title and/or content |

### List posts

```
GET /api/posts?sort=title&direction=desc
```

| Parameter   | Values               | Required | Default |
|-------------|----------------------|----------|---------|
| `sort`      | `title`, `content`   | no       | –       |
| `direction` | `asc`, `desc`        | no       | `asc`   |

Without parameters the posts are returned in their original order.
Invalid values, or `direction` without `sort`, return `400`.

### Create a post

```
POST /api/posts
Content-Type: application/json

{
  "title": "My new post",
  "content": "Some content."
}
```

Both fields are required. Returns the new post with status `201`.
Missing or empty fields return `400` with a list of the missing fields.

### Update a post

```
PUT /api/posts/1
Content-Type: application/json

{
  "title": "Updated title"
}
```

Both fields are optional; fields that are not sent keep their current value.
Returns the updated post with status `200`, or `404` if the post does not exist.

### Delete a post

```
DELETE /api/posts/1
```

Returns `200` with a confirmation message, or `404` if the post does not exist.

### Search posts

```
GET /api/posts/search?title=flask&content=api
```

A post matches if the title term appears in its title **or** the content term appears in its content.
Returns a (possibly empty) list with status `200`.

## Tech stack

- Python 3
- Flask
- Flask-CORS
- flask-swagger-ui

## Note

Posts are stored in memory. All changes are lost when the backend restarts.
