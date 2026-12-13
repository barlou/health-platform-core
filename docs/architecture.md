# Architecture and dependency boundaries

`health-platform-core` is a shared Python library imported to executable product modules. It's not a scheduler job and does not own an Airflow DAG.

## Runtime dependency 

`health-platform-core` depends on `log_framework` for logging. `log_framework` depends on `cloud_client` according to the current `barlou/tools` package metadata. The core package uses only the `DataLogger` interface and does not instantiable a cloud storage client.

`archive_manager` is intentionally excluded from core. A pipeline component should depend on it only if that component actually reads/writes Parquet or ORC archives through it. 

## Consumers 

Executable repositories (for example `health-data-ingestion`) declare a pinned version of `health-platform-core` in their own dependencies. They also declare the required tools packages and their own provider/data-processing dependencies.

The scheduler remains responsible for creating the per-job virtual environment and running its entry point. The core package is installed into that environment as a dependency; it's not scheduled independently.

