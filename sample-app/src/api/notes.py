"""API routes for notes — JSON endpoints."""

import uuid

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from src.crud import notes as crud
from src.database import get_db

router = APIRouter(prefix="/api/notes", tags=["notes"])


class NoteCreate(BaseModel):
    title: str
    body: str = ""


class NoteResponse(BaseModel):
    id: uuid.UUID
    title: str
    body: str

    model_config = {"from_attributes": True}


@router.get("/", response_model=list[NoteResponse])
async def list_notes(db: AsyncSession = Depends(get_db)) -> list[NoteResponse]:
    """List all notes."""
    notes = await crud.get_notes(db)
    return [NoteResponse.model_validate(n) for n in notes]


@router.post("/", response_model=NoteResponse, status_code=201)
async def create_note(
    data: NoteCreate, db: AsyncSession = Depends(get_db)
) -> NoteResponse:
    """Create a new note."""
    note = await crud.create_note(db, title=data.title, body=data.body)
    return NoteResponse.model_validate(note)


@router.get("/{note_id}", response_model=NoteResponse)
async def get_note(
    note_id: uuid.UUID, db: AsyncSession = Depends(get_db)
) -> NoteResponse:
    """Get a single note."""
    note = await crud.get_note(db, note_id)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return NoteResponse.model_validate(note)


@router.put("/{note_id}", response_model=NoteResponse)
async def update_note(
    note_id: uuid.UUID, data: NoteCreate, db: AsyncSession = Depends(get_db)
) -> NoteResponse:
    """Update an existing note."""
    note = await crud.update_note(db, note_id, title=data.title, body=data.body)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return NoteResponse.model_validate(note)


@router.delete("/{note_id}", status_code=204)
async def delete_note(
    note_id: uuid.UUID, db: AsyncSession = Depends(get_db)
) -> None:
    """Delete a note."""
    deleted = await crud.delete_note(db, note_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Note not found")
