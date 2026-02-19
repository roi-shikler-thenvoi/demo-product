# Acme Analytics

Dashboard and reporting platform for business analytics.

## Features

- **Dashboard** — Real-time metrics, customizable widgets, date range filtering
- **CSV Export** — Export dashboard data to CSV files
- **API Access** — RESTful API for programmatic data access
- **SSO** — Enterprise single sign-on integration
- **Audit Log** — Full activity audit trail (Enterprise plan)

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌────────────┐
│   Frontend   │────▶│   API Server  │────▶│  Database   │
│  (React/TS)  │     │  (Python/FastAPI) │  │ (PostgreSQL)│
└─────────────┘     └──────────────┘     └────────────┘
                           │
                    ┌──────┴──────┐
                    │ Export Worker│
                    │  (Celery)   │
                    └─────────────┘
```

## Plans

| Feature | Free | Pro | Enterprise |
|---------|------|-----|-----------|
| Dashboard | Yes | Yes | Yes |
| CSV Export | - | Yes | Yes |
| API Access | - | Yes | Yes |
| SSO | - | - | Yes |
| Audit Log | - | - | Yes |
| Row Limit | 100 | 10,000 | Unlimited |

## Development

```bash
# Install dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Start dev server
uvicorn src.api.main:app --reload
```

## Deployment

See [docs/deployment.md](docs/deployment.md) for production deployment guide.
