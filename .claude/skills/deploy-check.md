# Pre-Deploy Checklist

Run this checklist before any deployment or merge to main.

## Steps

1. **Verify all tests pass**
   - Run the test suite and confirm zero failures
   - Report exact output

2. **Check for secrets**
   - Scan for hardcoded API keys, passwords, tokens
   - Verify `.env` is in `.gitignore`
   - Verify no secrets in docker-compose.yml (should use `${VAR}` syntax)

3. **Check for hardcoded values**
   - No hardcoded ports, IPs, usernames, database names, or timeouts
   - Everything must be configurable via env vars with sensible defaults
   - Default bind host must be `127.0.0.1`, never `0.0.0.0`

4. **Verify Docker build**
   - Run `docker-compose build` and confirm it succeeds
   - Confirm `EXPOSE` directive present in Dockerfile
   - Confirm container runs as non-root user
   - Check that the health check endpoint responds

5. **Review environment variables**
   - Compare `.env.example` against actual usage in code
   - Flag any env vars used in code but missing from `.env.example`
   - Flag any env vars in `.env.example` not used in code

6. **Check async performance**
   - Identify any sequential `await` calls on independent operations
   - These should use `asyncio.gather()` instead

7. **Check frontend assets (if applicable)**
   - Confirm Tailwind CSS is a static build, not CDN
   - Confirm generated CSS is committed and served from `/static/css/`
   - No external CDN dependencies without SRI hashes

8. **Check database migrations**
   - Verify migrations are up to date
   - Confirm no pending schema changes

9. **Lint check**
   - Run `ruff check .` and report any issues
   - Run `ruff format --check .` and report any formatting issues

Report results with clear pass/fail status for each step.
