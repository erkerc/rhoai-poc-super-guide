## Start EvalHub {#cluster-execution}

Use a ready MLflow deployment, the Qwen MaaS subscription and the TrustyAI operator. Run the following commands in one shell so the route variables carry across steps.

~~~bash
oc -n redhat-ods-applications rollout status deploy/mlflow --timeout=10m
oc get crd evalhubs.trustyai.opendatahub.io
oc apply -f manifests/00-projects.yaml
python3 scripts/prepare_poc_credentials.py

export POC_AI_HOST=$(oc -n openshift-ingress get route data-science-gateway \
  -o jsonpath='{.spec.host}')
envsubst < manifests/06-evalhub.yaml.in | oc apply -f -
oc -n evalhub rollout status deploy/evalhub --timeout=5m
oc -n evalhub logs deploy/evalhub -c evalhub | grep 'MLflow workspace support probed'
~~~

~~~manifest
06-evalhub.yaml.in
~~~

## Submit a GuideLLM benchmark {#step-4}

Look for `workspaces_enabled=true` before submitting. The supplied request sends up to eight requests at concurrency one.

~~~bash
export POC_MAAS_HOST=$(oc -n openshift-ingress get route maas-gateway-route \
  -o jsonpath='{.spec.host}')
EVAL_HOST=$(oc -n evalhub get route evalhub -o jsonpath='{.spec.host}')
JOBS="https://$EVAL_HOST/api/v1/evaluations/jobs"
JOB_ID=$(
  envsubst < manifests/10-qwen-guidellm.json.in |
    curl -fsS "$JOBS" \
      -H "Authorization: Bearer $(oc whoami -t)" \
      -H "X-Tenant: llm-eval" \
      -H "Content-Type: application/json" \
      --data-binary @- |
    jq -er '.resource.id'
)
~~~

~~~manifest
10-qwen-guidellm.json.in
~~~

## Read your results {#step-5}

Run the query again while the job is active. Open its MLflow run in the **llm-eval** workspace and download **evaluation-card.json** from **Artifacts**.

~~~bash
curl -fsS "$JOBS/$JOB_ID" \
  -H "Authorization: Bearer $(oc whoami -t)" \
  -H "X-Tenant: llm-eval" | jq '{status, results}'
~~~

## Important highlights {#highlights}

- The PoC uses temporary SQLite storage for EvalHub. Archive job results before restarting it.
- If the 24-hour workload keys expire, renew them with `python3 scripts/prepare_poc_credentials.py --renew-maas-keys`.
