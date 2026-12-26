# RELI — Real Estate Location Intelligence

Python (>=3.12) CLI prototype that accepts a city/state or address and compiles a targeted portfolio of information for real-estate due diligence.

## Features (Prototype)

- **CLI** (Typer + Rich) for interactive, colorful output
- **Domain models** for Location and structured Report sections
- **Adapters** for data sources (weather via Meteostat; stubs for others)
- **Structured JSON logging** of queries and transactions
- **Markdown report generation** with sections, tables, citations, and sources list
- **Security-conscious design**: no hardcoded keys, input sanitization, rate-limiting stubs, env-based config
- **OWASP-minded**: validate/sanitize inputs, least privilege, audit logging

## Project Layout (Arjan Codes–inspired clean architecture)

```
src/reli/
├── cli.py                 # Typer entrypoint + Rich output
├── domain/                # Pure domain models
│   ├── location.py
│   └── report.py
├── adapters/              # External data sources
│   ├── weather.py
│   ├── case_law.py        # Municipal/state property rights case law
│   └── ...
├── services/              # Orchestration
│   └── report_generator.py
└── utils/
    ├── logging.py         # Structured JSON logs
    └── security.py        # Input sanitization helpers
reports/                   # Generated Markdown files
logs/                      # JSON transaction logs
```

## Quick Start

```bash
uv init --python 3.12
uv sync
# or
pip install -e .

# Run
reli analyze "Santa Rosa, CA"
reli analyze "123 Main St, San Jose, CA" --output ./my-reports
```

Environment variables (see `.env.example`):
- `RELI_LOG_LEVEL`
- API keys for future paid sources (never hardcode)

## Data Sources (Current & Planned)

| Section                  | Source                          | Status     |
|--------------------------|---------------------------------|------------|
| History                  | Wikipedia / local archives      | Stub       |
| Weather (30 years)       | Meteostat (NOAA-based)          | Implemented|
| Taxation History         | County assessor / public records| Stub       |
| Political Climate        | Election + Census data          | Stub       |
| Water / Mineral Rights   | State statutes + case law       | Partial    |
| Industrial Impacts       | EPA Superfund / TRI             | Stub       |
| Crime Summary            | FBI CDE / local PD              | Stub       |
| Property Rights Case Law | CourtListener / state reporters | Stub       |

## Roadmap

### Near-term
- [ ] Full weather summary (decadal averages, extremes)
- [ ] Case-law adapter for water/mineral/property rights (CourtListener API or public reporters)
- [ ] Input validation + rate limiting middleware
- [ ] Example generated Markdown report in `reports/`

### Medium-term
- [ ] Streamlit web UI (`streamlit run app.py`)
- [ ] FastAPI backend for programmatic access
- [ ] Caching layer (diskcache or Redis)
- [ ] Agentic synthesis (LangGraph / CrewAI) for multi-source reasoning

### Long-term
- [ ] Paid data integrations (ATTOM, CoreLogic, etc.) with proper key management
- [ ] PDF export
- [ ] Multi-address batch mode
- [ ] Alerting on significant environmental or legal changes

## Design Principles

Follows Arjan Codes’ Software Design Guide:
1. Understand the problem domain
2. Model the domain
3. Identify boundaries
4. Design the application flow
5. Choose abstractions carefully
6. Write the code
7. Iterate and refine

Security notes:
- Never hardcode secrets
- Sanitize all external inputs
- Rate-limit outbound calls
- Log without PII when possible
- Use least-privilege API keys

## License

MIT — see LICENSE

---

*Prototype generated as part of an iterative real-estate intelligence exploration.*
