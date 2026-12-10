# Submodule 05 — MLflow & Model Registry

Deploys a minimal cluster-scoped `MLflow` CR (`mlflow.opendatahub.io/v1`) using a persistent RWO PVC
(SQLite backend for fast PoC; swap to PostgreSQL + S3 for production) so Workbenches, Agents,
and EvalHub immediately gain experiment tracking and GenAI tracing.

## Customizable Parameters
- `storage.resources.requests.storage` in `mlflow-cr.yaml` (default `5Gi`).
- For production HA, replace `backendStoreUri` / `artifactsDestination` with PostgreSQL + S3 credentials.
