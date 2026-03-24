"""CRUD operations for notes."""

import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.models.note import Note


async def get_notes(db: AsyncSession) -> list[Note]:
    """Return all notes ordered by most recently updated."""
    result = await db.execute(select(Note).order_by(Note.updated_at.desc()))
    return list(result.scalars().all())


async def get_note(db: AsyncSession, note_id: uuid.UUID) -> Note | None:
    """Return a single note by ID, or None."""
    return await db.get(Note, note_id)


async def create_note(db: AsyncSession, title: str, body: str) -> Note:
    """Create and return a new note."""
    note = Note(title=title, body=body)
    db.add(note)
    await db.commit()
    await db.refresh(note)
    return note


async def update_note(
    db: AsyncSession, note_id: uuid.UUID, title: str, body: str
) -> Note | None:
    """Update an existing note. Returns None if not found."""
    note = await db.get(Note, note_id)
    if note is None:
        return None
    note.title = title
    note.body = body
    await db.commit()
    await db.refresh(note)
    return note


async def delete_note(db: AsyncSession, note_id: uuid.UUID) -> bool:
    """Delete a note by ID. Returns True if deleted, False if not found."""
    note = await db.get(Note, note_id)
    if note is None:
        return False
    await db.delete(note)
    await db.commit()
    return True
