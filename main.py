"""\nNotes API — simple in-memory CRUD service.\n"""

from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from models import Note, NoteCreate

app = FastAPI(title="Notes API", version="1.0.0")

# In-memory store
_notes: dict[int, Note] = {}
_next_id: int = 1


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/notes", response_model=Note, status_code=201)
def create_note(payload: NoteCreate):
    global _next_id
    note = Note(id=_next_id, title=payload.title, body=payload.body)
    _notes[_next_id] = note
    _next_id += 1
    return note


@app.get("/notes", response_model=list[Note])
def list_notes(q: Optional[str] = Query(default=None, description="Filter notes by keyword (searches title and body)")):
    notes = list(_notes.values())
    if q is not None:
        keyword = q.lower()
        notes = [
            note for note in notes
            if keyword in note.title.lower() or keyword in note.body.lower()
        ]
    return notes


@app.get("/notes/{note_id}", response_model=Note)
def get_note(note_id: int):
    note = _notes.get(note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int):
    if note_id not in _notes:
        raise HTTPException(status_code=404, detail="Note not found")
    del _notes[note_id]
