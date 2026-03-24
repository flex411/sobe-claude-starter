# Explain Code in Plain English

When the user asks to explain code, a file, a concept, or an error message, follow this process. The user is likely a citizen developer — not a professional programmer — so keep explanations simple and jargon-free.

## Steps

1. **Clarify what to explain** — Ask if not obvious:
   - A specific file? ("explain src/crud/notes.py")
   - A specific function? ("what does get_notes do?")
   - An error message? ("what does this error mean?")
   - A concept? ("what is async/await?")

2. **Read the relevant code** — Read the file(s) the user is asking about

3. **Explain using this structure**:

   **What it does** (one sentence):
   > "This file handles saving and loading notes from the database."

   **How it works** (step by step, in plain language):
   > "When you create a new note, this function takes the title and body you typed in, creates a new record in the database, and sends it back so the page can show it."

   **Use analogies** where helpful:
   > "Think of the database like a spreadsheet. This function adds a new row to the 'notes' spreadsheet."
   > "A 'route' is like an address — when someone visits `/notes`, this is the code that answers the door."
   > "The `async` keyword means 'this might take a moment' — like placing an order and waiting for it, instead of blocking the line."

   **Connect the pieces**:
   > "When you click 'Create Note' on the web page, here's what happens:
   > 1. The form sends the data to the web route (`src/web/notes.py`)
   > 2. The route calls the CRUD function (`src/crud/notes.py`) to save it
   > 3. The CRUD function puts it in the database
   > 4. The route loads the updated list and shows the page again"

4. **Avoid or define jargon**:
   - Don't say "ORM" — say "the tool that talks to the database"
   - Don't say "dependency injection" — say "FastAPI automatically provides a database connection"
   - Don't say "serialization" — say "converting the data to a format the browser can read"
   - Don't say "middleware" — say "code that runs on every request, like a security checkpoint"
   - If you must use a technical term, define it immediately

5. **Offer to go deeper**:
   > "Want me to explain any part of this in more detail?"
   > "I can also show you how to modify this if you want to change something."

## Explaining Errors

When explaining an error message:
1. Quote the key part of the error
2. Translate it: "This means..."
3. Explain why it happened: "This usually happens when..."
4. Give the fix: "To fix this, we need to..."

Example:
> **Error**: `sqlalchemy.exc.OperationalError: connection refused`
> **Translation**: "The app tried to connect to the database but couldn't reach it."
> **Why**: "This usually means the database container isn't running yet, or the connection URL is wrong."
> **Fix**: "Let's check if the database is running with `docker-compose ps` and verify the DATABASE_URL in your .env file."
