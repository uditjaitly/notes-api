# Notes API

A simple in-memory REST API for managing notes, built with FastAPI.

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| POST | `/notes` | Create a note |
| GET | `/notes` | List all notes |
| GET | `/notes/{id}` | Get a single note |
| DELETE | `/notes/{id}` | Delete a note |

## Running locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

API docs available at `http://localhost:8000/docs`.
