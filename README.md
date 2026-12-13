# Health Platform Core

Python common basis for Personal Health Intelligence 

## Perimeter 
This package provide conf, structured logs, common exceptions, utils, ids, and a local healthcheck.
No Garmin logic, health, kpi, storage or database access

## Prerequisites
- python 3.11+
- pip

## Local installation 
```bash
python -m venv .venv 
source .venv/bin/activate
pip install -e ".[dev]"
```

## Config 
Paste `config/config.template.json` to `config/config.json`, and change values as needed. Secrets never placed in files. Used of env variable or secret manager.

Priority of config: default values < JSON file < Env variables 
Values taking into account:
—— `PHI_APPLICATION_NAME`
—— `PHI_ENVIRONMENT`
—— `PHI_LOG_LEVEL`
—— `PHI_STORAGE_PROVIDER`
—— `PHI_STORAGE_BUCKET`
—— `PHI_DATABASE_HOST`
—— `PHI_DATABASE_PORT`
—— `PHI_DATABASE_NAME`

## Example
```python
from health_platform_core.config import load_config
from health_platform_core.logging import configure_logging, get_logger
from health_platform_core.utils.identifier import new_run_id

config = load_config("config/config.json")
configure_logging(config.application.log_level)
logger = get_logger("example")
logger.info("Application démarrée", extra={"run_id": new_run_id()})
```

## Tests
```bash
pytest
```

## Principles 
- technical hour in UTC
- No secrets in git 
- functional errors are coming from functional components
- personal data never write in logs 