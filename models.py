from pydantic import BaseModel
from typing import Optional


class NoteCreate(BaseModel):
    title: str
    body: str


class Note(BaseModel):
    id: int
    title: str
    body: str
