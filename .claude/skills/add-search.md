# Add Search Functionality

When the user asks to add search (e.g., "add search to the notes page", "I need to find items by name", "add a search bar"), follow this process:

## Steps

1. **Clarify requirements** — Ask:
   - Which page/model should be searchable?
   - Which fields should be searched? (name, title, description, email, etc.)
   - Should it search as you type or on submit?

2. **Add the search query** to the CRUD module in `src/crud/`:
   ```python
   async def search(db: AsyncSession, query: str) -> list[Model]:
       """Search items by matching fields."""
       search_term = f"%{query}%"
       result = await db.execute(
           select(Model)
           .where(
               or_(
                   Model.title.ilike(search_term),
                   Model.body.ilike(search_term),
               )
           )
           .order_by(Model.updated_at.desc())
           .limit(50)
       )
       return list(result.scalars().all())
   ```
   - Use `ilike` for case-insensitive search
   - Search multiple fields with `or_()`
   - Limit results to prevent huge queries

3. **Add a search route** in `src/web/`:
   ```python
   @router.get("/{entity}/search", response_class=HTMLResponse)
   async def search_items(
       request: Request,
       q: str = "",
       db: AsyncSession = Depends(get_db),
   ):
       results = await crud.search(db, q) if q else []
       return templates.TemplateResponse(
           "{entity}/_rows.html",
           {"request": request, "items": results},
       )
   ```

4. **Add the search bar** to the list template:
   ```html
   <div class="mb-4">
       <input type="search"
              name="q"
              placeholder="Search..."
              hx-get="/{entity}/search"
              hx-trigger="keyup changed delay:300ms"
              hx-target="#results-table"
              hx-swap="innerHTML"
              hx-include="this"
              class="w-full border border-gray-300 rounded-lg px-4 py-2
                     focus:ring-2 focus:ring-blue-500 focus:border-blue-500">
   </div>
   ```
   - `delay:300ms` waits for the user to stop typing before searching
   - `hx-target` points to the table body for live results
   - Results use the existing `_rows.html` partial

5. **Update the existing `_rows.html`** partial if needed to handle both regular listing and search results

6. **Add an API search endpoint** (optional):
   ```python
   @router.get("/api/{entity}/search")
   async def api_search(q: str = "", db=Depends(get_db)):
       results = await crud.search(db, q)
       return [ResponseModel.model_validate(r) for r in results]
   ```

7. **Write tests**:
   - Test search with a matching term returns results
   - Test search with no match returns empty
   - Test empty query returns empty (or all items)

## For Large Datasets

If the table has thousands of rows, consider PostgreSQL full-text search instead of ILIKE:
```python
from sqlalchemy import func
# Add a tsvector column or use to_tsvector inline
.where(func.to_tsvector('english', Model.title).match(query))
```
