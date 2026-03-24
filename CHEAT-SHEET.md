# Claude Code Cheat Sheet for Citizen Developers

Copy-paste these prompts into Claude Code to get things done fast.
Replace the `[bracketed parts]` with your own details.

---

## Building Features

### Create a page to manage data (CRUD)
```
Build me a page to manage [employees/projects/invoices/etc].
Each [item] should have: [field1], [field2], [field3].
I want to be able to list, create, edit, and delete them.
```

### Add a form
```
Add a form to collect [user feedback/contact info/survey responses].
Fields: [name, email, message, rating].
Validate that [email is valid] and [name is required].
```

### Add a dashboard
```
Create a dashboard page that shows:
- Total number of [items]
- [Items] created this week
- A table of the 10 most recent [items]
```

### Add search
```
Add a search bar to the [items] page.
It should search by [name] and [description].
Show results as I type.
```

### Add data export
```
Add an "Export to CSV" button on the [items] page.
Include columns: [name, email, created date, status].
```

---

## Authentication & Security

### Add login
```
Add authentication to my app.
I need login, register, and logout pages.
Protect the [notes/dashboard/admin] pages so only logged-in users can access them.
```

---

## External Integrations

### Connect to an API
```
Connect my app to [the weather API / Jira / ServiceNow / etc].
API docs are at [URL].
I need to [fetch tickets / pull weather data / sync users].
Store the API key in an environment variable.
```

### Add background sync
```
Add a background task that syncs [data] from [source] every [time period].
It should also run on startup if AUTO_SYNC_ON_STARTUP is set to true.
```

---

## Database

### Add a new field
```
Add a [status] field to the [notes] table.
It should be a string with options: [draft, published, archived].
Default to [draft].
```

### Run a migration
```
I changed the [notes] model. Help me create and run an Alembic migration.
```

---

## Troubleshooting

### Something is broken
```
I'm getting this error: [paste the error message].
Help me figure out what's wrong and fix it.
```

### Docker won't start
```
My Docker containers won't start. Help me troubleshoot.
```

### Explain code
```
Explain what [src/crud/notes.py] does in plain English.
I'm not a professional developer so keep it simple.
```

---

## Quality & Deployment

### Check my code
```
Run the SOBE standards check on my code.
```

### Pre-deploy check
```
Run the pre-deploy checklist before I merge.
```

### Review my changes
```
Review the changes I made and tell me if anything looks wrong.
```

---

## Quick Reference

| What you want | What to say |
|---|---|
| New data page | "Build a page to manage [X]" |
| New form | "Add a form for [X]" |
| Dashboard | "Create a dashboard showing [X]" |
| Search | "Add search to the [X] page" |
| CSV export | "Add export to the [X] page" |
| Login system | "Add authentication to my app" |
| API connection | "Connect to [API name]" |
| Background job | "Add a background task to [do X]" |
| New DB field | "Add a [field] to [table]" |
| DB migration | "Help me run a migration" |
| Fix an error | "I'm getting this error: [paste it]" |
| Docker issues | "Docker won't start, help me fix it" |
| Understand code | "Explain [file/function] in plain English" |
| Code quality | "Run the SOBE standards check" |
| Pre-deploy | "Run the pre-deploy checklist" |
