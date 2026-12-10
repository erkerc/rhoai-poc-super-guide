## Prepare the workspace and storage {#cluster-execution}

Use an OpenShift AI installation with MLflow and Model Registry enabled, a default PVC storage class, and NooBaa. The credential helper also needs access to the Qwen MaaS subscription.

~~~bash
oc get crd mlflows.mlflow.opendatahub.io \
  modelregistries.modelregistry.opendatahub.io
oc get namespace rhoai-model-registries
oc apply -f manifests/00-projects.yaml
python3 scripts/prepare_poc_credentials.py
oc apply -f manifests/01-storage.yaml
oc -n redhat-ods-applications wait obc/super-guide-mlflow \
  --for=jsonpath='{.status.phase}'=Bound --timeout=5m
~~~

## Start MLflow and Model Registry {#step-2}

Render the MLflow template using your bucket and S3 route. Wait for PostgreSQL before creating the registry.

~~~bash
export POC_BUCKET=$(oc -n redhat-ods-applications get cm super-guide-mlflow \
  -o jsonpath='{.data.BUCKET_NAME}')
export POC_S3_HOST=$(oc -n openshift-storage get route s3 \
  -o jsonpath='{.spec.host}')

envsubst < manifests/02-mlflow.yaml.in | oc apply -f -
oc -n rhoai-model-registries rollout status deploy/poc-registry-db
oc apply -f manifests/03-model-registry.yaml
oc -n redhat-ods-applications rollout status deploy/mlflow --timeout=10m
oc -n rhoai-model-registries rollout status deploy/poc-registry
~~~

~~~manifest
02-mlflow.yaml.in
~~~

## Log a run and register a version {#step-3}

1. In a workbench connected to MLflow, run the Python cell below. Select the `llm-eval` workspace with an account that can write experiments there.
2. Open **Experiments**, choose **qwen-lab**, and open the run to inspect its parameter and artifact.
3. In **Model registry**, select **poc-registry → Register model**. Enter the model name, version and the storage URI of your model artifact. Open the model’s **Versions** tab.

~~~python Workbench cell
import mlflow

mlflow.set_workspace("llm-eval")
mlflow.set_experiment("qwen-lab")
with mlflow.start_run(run_name="qwen-serving"):
    mlflow.log_param("model", "Qwen3.8-27B-NVFP4")
    mlflow.log_text("Qwen serving configuration", "notes.txt")
~~~

## Important highlights {#highlights}

- MLflow tracking requests use the workspace header `X-MLFLOW-WORKSPACE: llm-eval`. The registry has its own project-local PostgreSQL database.
- Start MLflow before launching [EvalHub](evalhub-runbook.html).
