# Add Authentication

When the user asks to add login, authentication, or user accounts, follow this process:

## Steps

1. **Confirm scope** — Ask:
   - Do you need registration (sign-up) or just login?
   - Which pages should be protected (require login)?
   - Do you need user roles (admin vs regular user)?

2. **Add dependencies** to `requirements.txt`:
   - `passlib[bcrypt]` for password hashing
   - `itsdangerous` for session signing (if not already via Starlette)

3. **Create the User model** in `src/models/user.py`:
   - Fields: `email` (unique, indexed), `hashed_password`, `display_name`, `is_active` (default True)
   - Use `TimestampMixin` for created_at/updated_at
   - Add import to `src/models/__init__.py`

4. **Create auth utilities** in `src/services/auth.py`:
   - `hash_password(password)` — use passlib bcrypt
   - `verify_password(plain, hashed)` — verify bcrypt
   - `get_current_user(request, db)` — FastAPI dependency that reads session cookie, returns User or None
   - `require_auth(request, db)` — dependency that redirects to `/login` if not authenticated

5. **Create auth CRUD** in `src/crud/users.py`:
   - `get_user_by_email(db, email)` — lookup by email
   - `create_user(db, email, password, display_name)` — hash password and insert
   - `authenticate_user(db, email, password)` — verify credentials, return User or None

6. **Create auth routes** in `src/web/auth.py`:
   - `GET /login` — login form
   - `POST /login` — validate credentials, set session cookie, redirect to home
   - `GET /register` — registration form (if needed)
   - `POST /register` — validate input, create user, redirect to login
   - `POST /logout` — clear session cookie, redirect to login

7. **Create templates** in `templates/auth/`:
   - `login.html` — email + password form, link to register, error messages
   - `register.html` — email + password + confirm password form, validation errors
   - Style with Tailwind, centered card layout

8. **Add session middleware** in `src/main.py`:
   - Add `SessionMiddleware` with `SECRET_KEY` from env vars
   - Register the auth router

9. **Protect existing routes**:
   - Add `current_user: User = Depends(require_auth)` to routes that need protection
   - Pass `current_user` to templates so the nav can show login/logout

10. **Update the base template** (`templates/base.html`):
    - Show user email and logout button in nav when logged in
    - Show login link when not logged in

11. **Update environment variables**:
    - Ensure `SECRET_KEY` is in `.env.example` with a note to generate a strong value
    - Add `SESSION_MAX_AGE` env var (default 86400 = 24 hours)

12. **Write tests**:
    - Test login page loads
    - Test login with invalid credentials shows error
    - Test protected page redirects to login when not authenticated

13. **Set session cookie flags** per SOBE standards:
    - `HttpOnly=True`, `SameSite=lax`, `Secure=True` (in production)
