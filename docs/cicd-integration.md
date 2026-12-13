# CICD intregration decision 

The supplied `barlou/CICD` implementation currently has an application deployments path:
- `_build.yml` requires `cicd.config.yml`, `src`, `requirements.txt`, and a config template; 
- `_deploy.yml` transfers a deployment archive and invokes `tools/deploy.sh`;
- `deploy.sh` calls `fetch_all_secrets()`, which currently rejects an empty `SECRET_MAP_JSON`;
- the deploy script renders a runtime config and installs/copies deployable modules, but does not publish a versioned python wheel to a package registry

For this reason this repository's workflow intentionally performs CI, tests and wheel build only. It does not call `_ssm_preflight.yml` or `_deploy.yml`. A library has no Airflow DAG, no server-side runtime config and no application secrets of its own.

The `cicd.config.yml` is present and uses the existing parser's known fields. it's metadata for future integration, not a claim that the current deploy workflow supports Python-library publication. Add a dedicated library workflow to CICD before using it for release/development