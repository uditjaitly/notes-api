# Notes API

A simple in-memory REST API for managing notes, built with FastAPI.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| POST | `/notes` | Create a note |
| GET | `/notes` | List all notes (supports `?q=keyword` search) |
| GET | `/notes/{id}` | Get a single note |
| DELETE | `/notes/{id}` | Delete a note |

## Search

You can filter notes by keyword using the `q` query parameter:

```
GET /notes?q=keyword
```

The search is case-insensitive and matches against both the `title` and `body` fields.

**Example:**

```bash
curl "http://localhost:8000/notes?q=meeting"
```

This returns all notes where "meeting" appears in the title or body.

## Running locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

API docs available at `http://localhost:8000/docs`.
