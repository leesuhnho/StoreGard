# StoreGard API

FastAPI backend for StoreGard.

## Local Run

```powershell
cd apps/api
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

## Health Check

```txt
GET /health
GET /api/v1/health
```

Both endpoints return a minimal service status response.

