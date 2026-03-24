# Create a Dashboard Page

When the user asks for a dashboard, stats page, or overview (e.g., "create a dashboard", "show me stats", "I want an overview page"), follow this process:

## Steps

1. **Gather requirements** — Ask:
   - What data/metrics should the dashboard show? (counts, totals, recent items, trends)
   - Which models/tables should it pull from?
   - Should it auto-refresh? (if yes, use HTMX polling)
   - Any charts or just numbers and tables?

2. **Create dashboard queries** in `src/crud/dashboard.py`:
   - Write async functions for each metric (counts, sums, recent items)
   - Use SQLAlchemy `func.count()`, `func.sum()`, date filters
   - Example:
     ```python
     async def get_stats(db: AsyncSession) -> dict:
         total = await db.scalar(select(func.count(Note.id)))
         recent = await db.execute(
             select(Note).order_by(Note.created_at.desc()).limit(10)
         )
         return {"total": total, "recent": list(recent.scalars())}
     ```

3. **Create the dashboard route** in `src/web/dashboard.py`:
   - Use `asyncio.gather()` to fetch all metrics in parallel:
     ```python
     stats, recent_items, active_count = await asyncio.gather(
         crud.get_stats(db),
         crud.get_recent(db),
         crud.get_active_count(db),
     )
     ```
   - Pass all data to the template

4. **Create the template** in `templates/dashboard.html`:
   - Extend `base.html`
   - **Stat cards** at the top (Tailwind grid):
     ```html
     <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
         <div class="bg-white shadow rounded-lg p-6">
             <p class="text-sm text-gray-500">Total Notes</p>
             <p class="text-3xl font-bold text-gray-800">{{ total }}</p>
         </div>
         <!-- more cards -->
     </div>
     ```
   - **Data table** below the cards for recent items
   - **Auto-refresh** with HTMX (optional):
     ```html
     <div hx-get="/dashboard/stats" hx-trigger="every 30s" hx-swap="innerHTML">
     ```

5. **Create HTMX partials** (if auto-refresh):
   - `templates/dashboard/_stats.html` — just the stat cards
   - Route: `GET /dashboard/stats` — returns the partial

6. **Register the router** in `src/main.py`

7. **Add a nav link** to the dashboard in `templates/base.html`

8. **Write tests**:
   - Test dashboard page loads (returns 200)
   - Test stats partial returns 200 (if using HTMX refresh)
