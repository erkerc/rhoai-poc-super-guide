## Find the model and gateway {#platform}

Use an existing MaaS installation and a ready Qwen deployment in `llm`. For a new MaaS installation, follow the [installation phases](https://rh-aiservices-bu.github.io/rhoai-maas-guide/modules/main/index.html) first.

~~~bash
oc -n openshift-ingress get gateway maas-default-gateway
oc -n llm get llminferenceservice qwen3-8-27b-nvfp4
oc get maasmodelref,maassubscription,maasauthpolicy -A
~~~

## Publish the model {#publish}

If `qwen3-8-27b-poc` already grants your account access, skip to discovery. Otherwise set the authorized OpenShift group and service account for your PoC before processing the [publishing template](../../maas-guide/templates/maas-publish-template.yaml).

~~~bash
read -r -p "Authorized OpenShift group: " POC_GROUP
read -r -p "Authorized service account (system:serviceaccount:namespace:name): " POC_SA
oc label namespace llm maas.opendatahub.io/gateway-access=true --overwrite
oc process --local -f maas-guide/templates/maas-publish-template.yaml \
  -p MODEL_NAME=qwen3-8-27b-nvfp4 \
  -p MODEL_REF_NAME=qwen3-8-27b-nvfp4 \
  -p MODEL_DISPLAY_NAME="Qwen3.8 27B NVFP4" \
  -p MODEL_DESCRIPTION="Qwen3.8 NVFP4 on one L40S" \
  -p CONTEXT_WINDOW=8192 \
  -p SUBSCRIPTION_NAME=qwen3-8-27b-poc \
  -p AUTH_POLICY_NAME=qwen3-8-27b-poc \
  -p GROUP="$POC_GROUP" \
  -p SERVICE_ACCOUNT="$POC_SA" | oc apply -f -
~~~

## Discover Qwen {#discovery}

Issue a workload key and list models using the same subscription as the agent and benchmark labs.

~~~bash
oc apply -f manifests/00-projects.yaml
python3 scripts/prepare_poc_credentials.py
HOST=$(oc -n openshift-ingress get route maas-gateway-route \
  -o jsonpath='{.spec.host}')
KEY=$(oc -n llm-eval get secret poc-qwen-key \
  -o jsonpath='{.data.api-key}' | base64 -d)
curl -fsS "https://$HOST/maas-api/v1/models" \
  -H "Authorization: Bearer $KEY" | jq '.data[] | {id, ready}'
unset KEY
~~~

## Important highlights {#highlights}

- The model reference, subscription and access policy must name the same model.
- On a shared cluster, reuse the existing platform components. The helper provisions dedicated PoC secrets and leaves existing keys in place.
