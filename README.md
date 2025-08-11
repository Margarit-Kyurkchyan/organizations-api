# Organizations Directory API

A small FastAPI service that exposes a JSON REST API for Organizations, Buildings, and Activities (tree up to 3 levels). Ships with Docker, Alembic migrations, seed data, and Swagger docs.

## Quickstart (Docker)
```bash
cp .env.example .env
# (optionally) edit API_KEY and db settings

docker compose up --build -d

# seed test data
docker compose exec api python scripts/seed.py
```

## Endpoints
- `GET /buildings` — list buildings
- `GET /buildings/{id}/organizations` — orgs in a building
- `GET /activities/{id}/organizations?include_descendants=true` — orgs by activity (optionally include descendants)
- `GET /organizations/{id}` — organization by id (with building, phones, activities)
- `GET /organizations/near?lat&lon&radius_km` — orgs within radius from a point
- `GET /organizations/within?min_lat&max_lat&min_lon&max_lon` — orgs inside rectangle
- `GET /search/organizations?name=...` — search by name
- `GET /search/organizations/by-activity?activity_id=...&include_descendants=true` — search by activity

All endpoints require: `X-API-Key: <your key>`


## Tests
```bash
 docker compose exec api pytest
```

## Notes
- DB is Postgres (no PostGIS required). Radius uses a Haversine expression in SQL.
- Activities are capped at 3 levels (`MAX_ACTIVITY_DEPTH`).
