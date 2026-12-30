# Installation and runtime prerequisites

## Current scope

Apache Airflow 2.10.5 is the documented reference version; Python 3.11+ is required for local tooling. Full Airflow runtime validation remains pending. Examples use synthetic data and do not require a live database for their core logic.

## Install in an isolated Python environment

Airflow requires version-specific Python constraints. Do not install it with an unconstrained `pip install apache-airflow`. Follow the official [Airflow 2.10.5 installation documentation](https://airflow.apache.org/docs/apache-airflow/2.10.5/installation/index.html) and use the constraints file matching both Airflow 2.10.5 and the selected Python version.

Create an isolated environment first:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Then use the official constraints-based installation command for Airflow 2.10.5 and Python 3.11. Record the exact constraints URL/content hash and resolved package versions. The Python version inside any referenced Airflow container must be independently checked.

## Optional container deployment

Docker Compose is required only for the containerized Airflow deployment pattern. Use the official version-matched [Airflow Docker Compose guide](https://airflow.apache.org/docs/apache-airflow/2.10.5/howto/docker-compose/index.html). Review service accounts, Fernet key, webserver secret key, metadata DB, logs/dags/plugins volumes, exposed ports, and resource requirements. Use generated throwaway secrets and a disposable local environment; do not deploy this sample to production.

**Status: version-specific install source and constraints requirement documented; no runtime or deployment validation claimed.**
