# Vitalion IT Assignment Scraper

A modular, Dockerized **FastAPI + Playwright** scraper that collects Dutch IT assignments from multiple platforms, normalizes them for automated CV matching, stores in **PostgreSQL**, and delivers to **n8n** via secure webhook. Runs daily incremental updates with login handling, anti-ban strategies, and includes a minimal monitoring dashboard.

---

## Key Features
- Modular **adapters** for each source (Freelance.nl, Hinttech, Striive, Circle8, TenderNed)
- **Login support** with cookies & CSRF handling
- **Anti-ban** measures: smart waits, randomized delays, retries with jitter
- Incremental runs with deduplication by `(source, source_id)` + `content_hash`
- **PostgreSQL** as the primary data store
- Secure **n8n webhook** delivery (HMAC-signed, retry & DLQ)
- Minimal dashboard: run now, view recent jobs, counts, and errors
- Daily scheduling with **APScheduler**
- Structured JSON logs without PII

---

## Quickstart
1. **Clone & Configure**
   ```bash
   cp .env.example .env  # fill credentials & webhook secret
   ```
2. **Run with Docker**
   ```bash
   docker compose up --build
   ```
3. **Access**
   - API Docs → http://localhost:8000/docs  
   - Dashboard → http://localhost:8000/

---

## Endpoints Overview
- `GET /health` – Liveness check
- `POST /run` – Trigger incremental run for all enabled sources
- `GET /jobs/recent` – Recent job summaries
- `GET /assignments` – Paginated recent assignments
- `POST /deliver/{assignment_id}` – Re-deliver to n8n

---

## Data Model & Schema
See `schema.sql` for full details.  
**Assignments table** includes:
- `id` (uuid), `source`, `source_id`, `url`
- `title`, `company`, `location`, `remote`, `contract_type`
- `rate_min`, `rate_max`, `currency`
- `lang`, `skills` (text[]), `description_html`
- `posted_at`, `deadline_at`, `content_hash`
- `created_at`, `updated_at`

---

## Adapter Structure
Each adapter in `src/adapters/` implements:
- `login()` – if needed
- `collect_since(since_dt)` – yields normalized `Assignment` dicts
- Robust selectors, retries, and pacing

---

## Delivery to n8n
Webhook:  
- Method: `POST` JSON  
- Header: `X-Signature: sha256=<hmac>`  
- Retry on `429/5xx`, fallback to DLQ

---

## Development
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.main:app --reload
```

---

## Notes
- Proxies supported via `HTTP_PROXY`/`HTTPS_PROXY`.
- For CAPTCHA handling, integrate an external solver or manual fallback.
- Please respect each site's Terms of Service and robots.txt — use official APIs when available.

---

## License
MIT
