# RELI Roadmap — Expansion to Streamlit & FastAPI

## Current State (v0.1 Prototype)
- Typer + Rich CLI
- Domain models (Location, LocationReport, ReportSection)
- Adapters: Weather (Meteostat), Case Law (stub)
- Structured JSONL logging
- Markdown report generation with sections, sources, tables
- Basic input sanitization

## Streamlit Web App (Target: v0.2)
```
streamlit run src/reli/web/app.py
```
- Interactive location input with map preview (folium or streamlit-folium)
- Live progress bars per section
- Expandable sections with confidence badges
- Download Markdown / PDF buttons
- Sidebar for optional lat/lon override and API key status

## FastAPI Backend (Target: v0.3)
```
uvicorn reli.api.main:app --reload
```
Endpoints:
- `POST /reports` — generate report (async)
- `GET /reports/{id}` — retrieve completed report
- `GET /health` — status + rate-limit headers
- Authentication via API key header (env-configured)

Shared services layer remains identical; CLI, Streamlit, and API are thin adapters.

## Implementation Notes
- Keep domain and services pure (no framework imports)
- Adapters stay behind interfaces for easy mocking/testing
- Use Pydantic models for API request/response
- Rate limiting and circuit breakers at the adapter boundary
- Observability: structured logs + OpenTelemetry (future)

## Next Iteration Priorities
1. Geocoding adapter (Nominatim) so weather works without manual lat/lon
2. CourtListener integration for real case-law snippets
3. Unit tests for domain models and report generation
4. Example report committed to `reports/example_santa_rosa_ca.md`
