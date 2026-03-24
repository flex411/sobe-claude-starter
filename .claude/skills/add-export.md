# Add CSV/Excel Data Export

When the user asks to export data (e.g., "add a CSV export", "I need to download the data", "add an export button"), follow this process:

## Steps

1. **Clarify requirements** — Ask:
   - Which data should be exported? (notes, users, reports, etc.)
   - What columns? (all fields or a subset?)
   - Any filters? (date range, status, search term?)
   - CSV or Excel? (CSV is simpler and usually sufficient)

2. **Create the export route** in `src/api/` or `src/web/`:
   ```python
   import csv
   import io
   from fastapi.responses import StreamingResponse

   @router.get("/{entity}/export")
   async def export_csv(db: AsyncSession = Depends(get_db)):
       """Export all items as a CSV file."""
       items = await crud.get_all(db)

       output = io.StringIO()
       writer = csv.writer(output)

       # Header row
       writer.writerow(["Title", "Body", "Created", "Updated"])

       # Data rows
       for item in items:
           writer.writerow([
               item.title,
               item.body,
               item.created_at.strftime("%Y-%m-%d %H:%M"),
               item.updated_at.strftime("%Y-%m-%d %H:%M"),
           ])

       output.seek(0)
       return StreamingResponse(
           iter([output.getvalue()]),
           media_type="text/csv",
           headers={
               "Content-Disposition": f"attachment; filename={entity}_export.csv"
           },
       )
   ```

3. **Add optional date filters** (if requested):
   ```python
   @router.get("/{entity}/export")
   async def export_csv(
       start_date: str | None = None,
       end_date: str | None = None,
       db: AsyncSession = Depends(get_db),
   ):
       items = await crud.get_filtered(db, start_date, end_date)
       # ... same CSV generation
   ```

4. **Add the export button** to the list page template:
   ```html
   <a href="/{entity}/export"
      class="inline-flex items-center px-4 py-2 border border-gray-300
             rounded-lg text-sm font-medium text-gray-700 bg-white
             hover:bg-gray-50 transition">
       Export CSV
   </a>
   ```
   - Place it next to the "+ New" button in the header
   - If date filters exist, add start/end date inputs that update the href

5. **For Excel format** (if specifically requested):
   - Add `openpyxl` to `requirements.txt`
   - Use `openpyxl` to create an xlsx file:
     ```python
     from openpyxl import Workbook
     wb = Workbook()
     ws = wb.active
     ws.append(["Title", "Body", "Created"])  # header
     for item in items:
         ws.append([item.title, item.body, item.created_at])
     ```
   - Return with `media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"`

6. **Write tests**:
   - Test export endpoint returns 200 with `text/csv` content type
   - Test CSV has correct headers
   - Test CSV data matches database content
   - Test Content-Disposition header has filename

## Notes

- Use `StreamingResponse` for large datasets to avoid loading everything into memory
- Always include a header row in CSV exports
- Format dates consistently (ISO format or human-readable)
- Sanitize data that might contain commas or newlines (the `csv` module handles this)
