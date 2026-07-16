# Inventory Management System — SEN 401 Lab 3 / Lab 4

Modular inventory tracker under Software Configuration Management (SCM).
Lab 3 covered maintenance and status accounting. Lab 4 re-engineers the
codebase into layered modules, migrates data to SQLite, and deploys with Docker.

## Folder structure

```
SEN 401 LAB 3/
├── database/              # SQLite DB auto-created here (inventory.db)
├── inventory.py           # Lab 3 seed data (migration source)
├── models.py              # Lab 4 data layer (SQLite)
├── controllers.py         # Lab 4 business logic / reporting
├── utils.py               # Lab 4 helpers (from Lab 3 utils/helpers.py)
├── app.py                 # Application entry point
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Module relationships

```
inventory.py ──seeds──► models.py ──loads──► controllers.py
                             │                      │
                             └─────────► app.py ◄───┘
                                            │
                                        utils.py
```

| Module | Role |
|--------|------|
| `inventory.py` | Baseline item list from Lab 3 (name, quantity, price) |
| `models.py` | Creates SQLite DB, migrates seed data, fetches rows |
| `controllers.py` | Total value, average price, table formatting |
| `utils.py` | Highest / lowest stock helpers |
| `app.py` | Orchestrates migrate → load → print report |

## Run locally

```bash
python app.py
```

On first run, `database/inventory.db` is created and seeded from `inventory.py`.

## Run with Docker Compose

```bash
docker compose up --build
```

The `database/` folder is mounted into the container so SQLite data persists.

## Lab 4 deliverables

1. **Reverse engineering** — Lab 3 logic mapped into models, controllers, and utils.
2. **Refactor** — Calculations in `controllers.py`; DB access in `models.py`.
3. **Migration** — In-memory list → SQLite (`database/inventory.db`).
4. **Deployment** — `Dockerfile` + `docker-compose.yml` with a persistent DB volume.
