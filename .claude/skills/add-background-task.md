# Add a Background Task

When the user asks for background processing (e.g., "sync data periodically", "send emails in the background", "run a report nightly"), follow this process:

## Steps

1. **Clarify requirements** — Ask:
   - What should happen in the background? (sync data, send email, generate report, clean up old records)
   - Should it run on a schedule, on startup, or triggered by a user action?
   - How long does it typically take?
   - Does it need to save results to the database?

2. **Create the task service** in `src/services/{task_name}.py`:
   - Async function that does the actual work
   - Add proper logging so the user can monitor progress:
     ```python
     logger = logging.getLogger(__name__)

     async def sync_data() -> int:
         logger.info("Starting data sync...")
         # ... do work ...
         logger.info("Data sync complete: %d records processed", count)
         return count
     ```
   - Handle errors gracefully — log them but don't crash the app

3. **Choose the trigger mechanism**:

   **Option A: On user action (simplest)**
   - Use FastAPI `BackgroundTasks`:
     ```python
     @router.post("/api/sync")
     async def trigger_sync(background_tasks: BackgroundTasks):
         background_tasks.add_task(sync_data)
         return {"status": "started"}
     ```

   **Option B: On app startup**
   - Add `AUTO_SYNC_ON_STARTUP` env var (default `false`):
     ```python
     @app.on_event("startup")
     async def on_startup():
         await init_db()
         if os.environ.get("AUTO_SYNC_ON_STARTUP", "false").lower() == "true":
             asyncio.create_task(sync_data())
     ```

   **Option C: Periodic (simple approach)**
   - Create an async loop that runs on startup:
     ```python
     async def periodic_sync(interval_seconds: int = 3600):
         while True:
             try:
                 await sync_data()
             except Exception:
                 logger.exception("Periodic sync failed")
             await asyncio.sleep(interval_seconds)
     ```
   - Add `SYNC_INTERVAL_SECONDS` env var

4. **Add a status endpoint** (optional but helpful):
   - `GET /api/sync/status` — return last sync time, record count, any errors
   - Store sync status in the database or in-memory

5. **Update environment variables**:
   - Add task-related vars to `.env.example`
   - `AUTO_SYNC_ON_STARTUP=false`
   - `SYNC_INTERVAL_SECONDS=3600` (if periodic)

6. **Register routes** in `src/main.py`

7. **Write tests**:
   - Test the sync function with mocked external data
   - Test the trigger endpoint returns 200
   - Test that AUTO_SYNC_ON_STARTUP=false doesn't trigger sync

## Important Notes

- Always use `asyncio.create_task()` for fire-and-forget background work
- Always wrap background tasks in try/except — an unhandled error in a background task is invisible
- Log start, completion, and errors for every background task
- If the task calls external APIs, make timeouts configurable via env vars
