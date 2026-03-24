# Connect to an External API

When the user asks to integrate with an external API (e.g., "connect to Jira", "pull data from the weather API", "sync users from ServiceNow"), follow this process:

## Steps

1. **Gather API details** — Ask:
   - What API are you connecting to? (name or URL)
   - What do you need from it? (fetch data, push data, both?)
   - How does it authenticate? (API key, OAuth, bearer token, basic auth)
   - Do you have API documentation or an example request?

2. **Add environment variables** for the integration:
   - `{SERVICE}_API_URL` — base URL of the API
   - `{SERVICE}_API_KEY` or `{SERVICE}_API_TOKEN` — authentication credential
   - `{SERVICE}_TIMEOUT` — request timeout with sensible default (e.g., 30 seconds)
   - Update `.env.example` with descriptions and safe placeholder values

3. **Create the service module** in `src/services/{service_name}.py`:
   - Use `httpx.AsyncClient` for all HTTP calls
   - Read config from environment variables
   - Create an async client with configurable timeout:
     ```python
     timeout = float(os.environ.get("{SERVICE}_TIMEOUT", "30.0"))
     ```
   - Add proper error handling: log failures, raise clear exceptions
   - Add retry logic for transient errors (5xx, timeouts):
     - Simple retry: 3 attempts with exponential backoff
     - Log each retry attempt

4. **Create typed response models** using Pydantic:
   - Parse the API response into Pydantic models
   - This gives type safety and clear documentation of the data shape

5. **Create routes** in `src/api/` or `src/web/`:
   - If the user needs a UI: create web routes + templates to display the data
   - If API-only: create API routes that proxy/transform the external data
   - Use `asyncio.gather()` if fetching from multiple endpoints

6. **If the data should be cached/stored locally**:
   - Create a model in `src/models/` to store the data
   - Create a sync function that fetches and upserts
   - Add `AUTO_SYNC_ON_STARTUP` env var (default `false`)
   - Add a manual sync endpoint: `POST /api/{service}/sync`

7. **Write tests** in `tests/`:
   - Mock the external API responses using `httpx` mock transport or `respx`
   - Test successful response parsing
   - Test error handling (API returns 500, timeout, invalid JSON)
   - Test the routes return expected data

8. **Document the integration**:
   - Add setup instructions to README
   - Document required env vars and where to get API credentials
