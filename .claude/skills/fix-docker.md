# Fix Docker Issues

When the user reports Docker problems (e.g., "Docker won't start", "container keeps crashing", "can't connect to the database"), follow this process:

## Steps

1. **Ask what's happening** (if not clear):
   - What command did you run?
   - What error do you see?
   - Did it work before? What changed?

2. **Run diagnostics** — Check in this order:

### Container Status
```bash
docker-compose ps
```
- Are all services running? ("Up" vs "Exit" or "Restarting")
- If a service exited, check its exit code

### App Logs
```bash
docker-compose logs --tail=50 app
```
- Look for Python tracebacks
- Look for "Connection refused" or "Permission denied"

### Database Logs
```bash
docker-compose logs --tail=50 db
```
- Look for startup errors
- Check if the database is accepting connections

3. **Common problems and fixes**:

### "Container won't build"
- **Missing file**: Check that all files in `COPY` directives exist
- **Package install fails**: Check `requirements.txt` for typos or version conflicts
- **Fix**: Read the build error, fix the issue, run `docker-compose build --no-cache`

### "Database connection refused"
- **DB not ready yet**: The app starts before the database is ready
  - Check that `docker-compose.yml` has `depends_on` with `condition: service_healthy`
  - Check that the DB has a `healthcheck` configured
- **Wrong DATABASE_URL**: Check `.env` — the hostname should be the service name (e.g., `db`), not `localhost`
- **Wrong credentials**: Check POSTGRES_USER and POSTGRES_PASSWORD match between services

### "Port already in use"
- Something else is using the port
- **Find it**: `lsof -i :8000` (or whatever port)
- **Fix**: Either stop the other process or change `APP_PORT` in `.env`

### "Permission denied"
- Container runs as `appuser` but files are owned by root
- **Fix**: Add `RUN chown -R appuser:appuser /app` before `USER appuser` in Dockerfile

### "Container keeps restarting"
- The app is crashing on startup
- **Check logs**: `docker-compose logs --tail=100 app`
- Usually a missing env var, import error, or DB connection issue

### "Changes not showing up"
- Docker cached the old build
- **Fix**: `docker-compose build --no-cache && docker-compose up -d`

### "Volume / data issues"
- Database data persists in a Docker volume
- **Reset everything**: `docker-compose down -v` (warning: deletes all data)
- **Just restart**: `docker-compose restart`

### "Out of disk space"
- Docker images and volumes accumulate
- **Clean up**: `docker system prune` (removes unused images/containers)

4. **After fixing**:
   - Restart: `docker-compose down && docker-compose up -d`
   - Verify health: `curl http://localhost:${APP_PORT:-8000}/health`
   - Check logs are clean: `docker-compose logs --tail=20 app`

5. **Explain what went wrong** in simple terms so the user can avoid it next time
