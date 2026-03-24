"""Web UI routes for notes — HTMX-powered pages."""

import uuid

from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.ext.asyncio import AsyncSession

from src.crud import notes as crud
from src.database import get_db

router = APIRouter(tags=["notes-ui"])
templates = Jinja2Templates(directory="templates")


@router.get("/notes", response_class=HTMLResponse)
async def notes_list(request: Request, db: AsyncSession = Depends(get_db)) -> HTMLResponse:
    """Display the notes list page."""
    notes = await crud.get_notes(db)
    return templates.TemplateResponse(
        "notes/list.html", {"request": request, "notes": notes}
    )


@router.get("/notes/rows", response_class=HTMLResponse)
async def notes_rows(request: Request, db: AsyncSession = Depends(get_db)) -> HTMLResponse:
    """HTMX partial: just the table rows (for refreshing the list)."""
    notes = await crud.get_notes(db)
    return templates.TemplateResponse(
        "notes/_rows.html", {"request": request, "notes": notes}
    )


@router.get("/notes/new", response_class=HTMLResponse)
async def notes_new(request: Request) -> HTMLResponse:
    """Display the new-note form."""
    return templates.TemplateResponse(
        "notes/form.html", {"request": request, "note": None, "errors": {}}
    )


@router.post("/notes/new", response_class=HTMLResponse)
async def notes_create(
    request: Request,
    title: str = Form(""),
    body: str = Form(""),
    db: AsyncSession = Depends(get_db),
) -> HTMLResponse:
    """Handle new-note form submission."""
    errors: dict[str, str] = {}
    if not title.strip():
        errors["title"] = "Title is required."
    if len(title) > 200:
        errors["title"] = "Title must be 200 characters or fewer."

    if errors:
        return templates.TemplateResponse(
            "notes/form.html",
            {"request": request, "note": {"title": title, "body": body}, "errors": errors},
        )

    await crud.create_note(db, title=title.strip(), body=body.strip())
    notes = await crud.get_notes(db)
    return templates.TemplateResponse(
        "notes/list.html",
        {"request": request, "notes": notes, "message": "Note created."},
    )


@router.get("/notes/{note_id}/edit", response_class=HTMLResponse)
async def notes_edit(
    request: Request, note_id: uuid.UUID, db: AsyncSession = Depends(get_db)
) -> HTMLResponse:
    """Display the edit-note form."""
    note = await crud.get_note(db, note_id)
    if note is None:
        return HTMLResponse("Note not found", status_code=404)
    return templates.TemplateResponse(
        "notes/form.html", {"request": request, "note": note, "errors": {}}
    )


@router.post("/notes/{note_id}/edit", response_class=HTMLResponse)
async def notes_update(
    request: Request,
    note_id: uuid.UUID,
    title: str = Form(""),
    body: str = Form(""),
    db: AsyncSession = Depends(get_db),
) -> HTMLResponse:
    """Handle edit-note form submission."""
    errors: dict[str, str] = {}
    if not title.strip():
        errors["title"] = "Title is required."
    if len(title) > 200:
        errors["title"] = "Title must be 200 characters or fewer."

    if errors:
        return templates.TemplateResponse(
            "notes/form.html",
            {"request": request, "note": {"id": note_id, "title": title, "body": body}, "errors": errors},
        )

    note = await crud.update_note(db, note_id, title=title.strip(), body=body.strip())
    if note is None:
        return HTMLResponse("Note not found", status_code=404)

    notes = await crud.get_notes(db)
    return templates.TemplateResponse(
        "notes/list.html",
        {"request": request, "notes": notes, "message": "Note updated."},
    )


@router.delete("/notes/{note_id}", response_class=HTMLResponse)
async def notes_delete(
    request: Request, note_id: uuid.UUID, db: AsyncSession = Depends(get_db)
) -> HTMLResponse:
    """Handle note deletion (HTMX delete)."""
    await crud.delete_note(db, note_id)
    notes = await crud.get_notes(db)
    return templates.TemplateResponse(
        "notes/_rows.html", {"request": request, "notes": notes}
    )
