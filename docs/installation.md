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

Install the exact Airflow 2.10.5 release with the matching official Python 3.11 constraints file:

```bash
AIRFLOW_VERSION=2.10.5
PYTHON_VERSION=3.11
CONSTRAINT_URL="https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt"
python -m pip install "apache-airflow==${AIRFLOW_VERSION}" --constraint "${CONSTRAINT_URL}"
python -m pip check
airflow version
```

Windows PowerShell:

```powershell
$AirflowVersion = "2.10.5"
$PythonVersion = "3.11"
$ConstraintUrl = "https://raw.githubusercontent.com/apache/airflow/constraints-$AirflowVersion/constraints-$PythonVersion.txt"
python -m pip install "apache-airflow==$AirflowVersion" --constraint $ConstraintUrl
python -m pip check
airflow version
```

Record the constraints URL/content hash and resolved package versions with the test result. Do not use an unconstrained install or reuse a constraints file for another Python/Airflow version. The Python version inside any referenced Airflow container must be independently checked.

## Optional container deployment

Docker Compose is required only for the containerized Airflow deployment pattern. Use the official version-matched [Airflow Docker Compose guide](https://airflow.apache.org/docs/apache-airflow/2.10.5/howto/docker-compose/index.html). Review service accounts, Fernet key, webserver secret key, metadata DB, logs/dags/plugins volumes, exposed ports, and resource requirements. Use generated throwaway secrets and a disposable local environment; do not deploy this sample to production.

**Status: version-specific install source and constraints requirement documented; no runtime or deployment validation claimed.**
