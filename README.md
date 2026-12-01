# Astro Lab Backend

Astro Lab Backend is a FastAPI-based application designed for astronomy and astrophysics data processing.

---

The Astro Lab consists of three repos:

- [astro-front](https://github.com/08dhuh/astro-front): the frontend web application
- astro-backend: this repository
- [astro-data](https://github.com/08dhuh/astro-data): the source data and the database build

---

## Features
- API for querying astronomical objects and simulations.
- Support for photometric plots, HR diagrams, and ZAMS fitting.
- Scalable backend built with FastAPI and SQLModel.

---

## Getting Started

## Requirements

- Python >= 3.13
- Poetry >= 2.0
- [astro-data](https://github.com/08dhuh/astro-data) in the same parent folder. Check out and follow its instructions first.

### Installation & Running the Backend

Run these commands in the terminal

```bash
git clone https://github.com/08dhuh/astro-backend.git
cd astro-backend
poetry install
poetry run uvicorn app.main:app
```

## Note

`astro-data` and `astro-backend` must be present at the same level

```
astro-data/
astro-backend/
```

The backend reads the database from `astro-data/data_build/database.db`.


### API LIST

| Address | Returns |
|---|---|
| `/api/db-status` | tables in the database |
| `/api/isochrone/?log_age=7.8&Z=0.0004` | one isochrone |
| `/api/debug/clusters` | all star clusters |
| `/api/debug/cluster-ubvs/{cluster_id}` | stars of one cluster |
| `/api/galaxies` | all galaxies |
| `/api/galaxies/{galaxy_id}/spectrum` | spectrum of one galaxy |
| `/api/reference-lines` | reference lines |