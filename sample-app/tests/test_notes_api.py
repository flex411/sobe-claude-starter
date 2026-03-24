"""Tests for the notes API endpoints."""

import pytest
from httpx import ASGITransport, AsyncClient

from src.main import app


@pytest.mark.anyio
async def test_list_notes_empty():
    """GET /api/notes/ returns an empty list initially."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/api/notes/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


@pytest.mark.anyio
async def test_create_note():
    """POST /api/notes/ creates a note and returns 201."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/api/notes/", json={"title": "Test Note", "body": "Hello world"}
        )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Note"
    assert data["body"] == "Hello world"
    assert "id" in data


@pytest.mark.anyio
async def test_get_note_not_found():
    """GET /api/notes/{id} returns 404 for nonexistent note."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get(
            "/api/notes/00000000-0000-0000-0000-000000000000"
        )
    assert response.status_code == 404


@pytest.mark.anyio
async def test_notes_web_page():
    """GET /notes returns the notes list page."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/notes")
    assert response.status_code == 200
    assert "Notes" in response.text


@pytest.mark.anyio
async def test_home_page():
    """GET / returns the home page."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/")
    assert response.status_code == 200
    assert "running" in response.text.lower()
