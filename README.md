# Airflow Tutorial

A local Apache Airflow tutorial project for learning DAG design, scheduling, orchestration, XComs, branching, and asset dependencies.

This repo uses Docker Compose to run an Airflow 3.2.1 development environment with:
- PostgreSQL as the metadata database
- Redis as the Celery broker
- CeleryExecutor for distributed task execution
- `dags/`, `config/`, `logs/`, and `plugins/` mounted into Airflow containers

---

## Repository structure

- `docker-compose.yaml` — local Airflow stack definition
- `pyproject.toml` — project metadata and Airflow dependency
- `.env` — environment settings used by Docker Compose
- `config/airflow.cfg` — Airflow configuration file
- `dags/` — sample DAG definitions for tutorial workflows
- `logs/` — persisted Airflow logs
- `plugins/` — custom plugin directory (if needed)

## Included DAG examples

This repo includes a number of example DAGs, including:
- `1_first_dag.py` — a simple introductory DAG
- `2_dag_versioning.py` — versioned DAG workflow
- `3_operators.py` — operator examples
- `4_XCOMs_auto.py` and `5_XCOMs_kwargs.py` — XCom examples
- `6_parallel_tasks.py` — parallel task execution
- `7_branches.py` — branching logic
- `8_schedule_preset.py`, `9_schedule_cron.py`, and `10_schedule_delta.py` — scheduling examples
- `11_incremental_load.py` — incremental loading pattern
- `12_special_dates.py` — date-based scheduling logic
- `14_assets_dependent.py` — asset dependency workflow
- `dag_orchestrate_parent.py`, `dag_orchestrate_1.py`, `dag_orchestrate_2.py` — DAG orchestration patterns

## Prerequisites

- Docker Desktop or Docker Engine
- Docker Compose
- Python 3.13+ (for local metadata and optional development use)

## Quick start

1. Open a terminal in the repo root.
2. Ensure `.env` is present and contains `AIRFLOW_UID=50000`.
3. Start the stack:

```bash
docker compose up --build -d
```

4. Confirm services are healthy before using the UI.

## Accessing Airflow

- Airflow UI / API Server: `http://localhost:8080`
- Default credentials:
  - username: `airflow`
  - password: `airflow`

## Useful commands

- View Airflow logs:

```bash
docker compose logs -f airflow-apiserver
```

- List DAGs from the Airflow CLI:

```bash
docker compose exec airflow-cli airflow dags list
```

- Test a task locally:

```bash
docker compose exec airflow-cli airflow tasks test <dag_id> <task_id> <execution_date> --local
```

## Notes

- This repo is intended for local development and tutorial use only.
- The Docker Compose setup is not production-ready.
- The Airflow service definitions are configured for CeleryExecutor with Redis and PostgreSQL.
