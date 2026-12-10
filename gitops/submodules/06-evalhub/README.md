# Submodule 06 — TrustyAI EvalHub & Benchmarking

Deploys a minimal `EvalHub` CR (`trustyai.opendatahub.io/v1`) in `redhat-ods-applications`
and labels a tenant namespace (`eval-poc`) with `evalhub.trustyai.opendatahub.io/tenant: "true"`.

## Prerequisite (RHOAIENG-67534)
Create the `MLflow` CR (`submodules/05-mlflow`) BEFORE deploying `EvalHub` so MLflow experiment
integration (`MLFLOW_TRACKING_URI`) initializes cleanly without `mlflow_required_for_experiment`.
