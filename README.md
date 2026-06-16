# energy-retrofit-api

FastAPI service for managing properties, retrofit catalog entries, and retrofit recommendations.

## Stack

- Python 3.13
- FastAPI
- PostgreSQL 17
- SQLAlchemy 2.x
- Pydantic v2
- Alembic
- Docker and Docker Compose
- Pytest

## Architecture

Clean Architecture style split into:

- `app/main.py` for application bootstrap
- `app/core/` for configuration and database session handling
- `app/models/` for SQLAlchemy models
- `app/schemas/` for Pydantic request/response schemas
- `app/repositories/` for persistence access
- `app/services/` for business rules and calculations
- `app/api/v1/` for REST routes

## Environment

Copy `.env.example` to `.env` and adjust values if needed.

Important variables:

- `DATABASE_URL`
- `ELECTRICITY_PRICE`
- `AUTO_CREATE_TABLES`

## Install

```bash
pip install -e ".[dev]"
```

## Database

Create and migrate the database:

```bash
alembic upgrade head
```

## Run

```bash
uvicorn app.main:app --reload
```

## Docker

Start API and PostgreSQL:

```bash
docker compose up --build
```

## API Examples

### Create property

```bash
curl -X POST http://localhost:8000/api/v1/properties \
  -H "Content-Type: application/json" \
  -d '{
    "address": "1 Main Street",
    "area_m2": 180.5,
    "construction_year": 1988,
    "energy_class": "F",
    "annual_energy_consumption": 12000,
    "heating_type": "Gas boiler"
  }'
```

### Create retrofit

```bash
curl -X POST http://localhost:8000/api/v1/retrofits \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Triple-glazed windows",
    "description": "Better thermal performance",
    "cost": 7000,
    "energy_saving_percent": 12,
    "carbon_reduction_percent": 9
  }'
```

### Generate recommendations

```bash
curl -X POST http://localhost:8000/api/v1/recommendations/1
```

## Business Rules

- Energy class `E`, `F`, or `G`: recommend Wall insulation, Heat pump, and Solar panels
- Area greater than `150 m2`: recommend Solar panels
- Construction year before `2000`: recommend Double-glazed windows and Roof insulation

## Savings Calculations

- `saved_kwh = annual_consumption * saving_percent / 100`
- `money_saved = saved_kwh * electricity_price`
- `payback_years = installation_cost / money_saved_per_year`

## Tests

```bash
pytest
```

