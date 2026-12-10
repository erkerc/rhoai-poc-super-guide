## Prepare the sandbox and tools {#sandbox}

Use the [MCP gateway](mcp-management-runbook.html), a running Qwen model, and an `llm` Playground with OGX and prompt management enabled. For shared installations, inspect the existing operators before installing one.

~~~bash
oc -n llm get ogxserver lsd-genai-playground
oc -n llm get llminferenceservice qwen3-8-27b-nvfp4
oc get crd sandboxes.agents.x-k8s.io mcpservers.mcp.x-k8s.io
~~~

If the Sandbox CRD is missing, apply [the operator subscription](../manifests/llm-agent-sandbox/00-operator.yaml) and approve its install plan in **Operators → Installed Operators**. Then create the project workloads.

~~~bash
oc apply -f manifests/llm-agent-sandbox/01-workloads.yaml
oc -n llm wait pod/agent-sandbox --for=condition=Ready --timeout=5m
oc -n llm exec -i pod/agent-sandbox -- python3 - \
  < manifests/llm-agent-sandbox/check_from_sandbox.py
~~~

## Register both mortgage tools {#mortgage-3730}

~~~bash
DEMO=manifests/mortgage-3730
oc apply -k "$DEMO"
oc -n llm rollout status deploy/mortgage-tools --timeout=3m
oc apply --server-side --field-manager=mortgage-demo \
  -f "$DEMO/gateway-listener.yaml"
oc apply -f "$DEMO/gateway-resources.yaml"
oc -n llm wait mcpserverregistration/mortgage-tools \
  --for=condition=Ready --timeout=10m
~~~

~~~manifest
mortgage-3730/gateway-resources.yaml
~~~

## Connect the Playground catalog {#catalog}

Run these as a dashboard administrator. The dashboard CA patch rolls the shared `gen-ai-ui` deployment.

~~~bash
D=manifests/playground-mcp
oc apply --validate=strict -k "$D"
oc -n llm rollout status deploy/playground-mcp --timeout=3m
oc -n llm rollout status deploy/openshift-mcp-user --timeout=3m

if ! oc -n llm get ogxserver lsd-genai-playground \
  -o jsonpath='{.spec.workload.overrides.command}' | grep -q ogx-playground-ca.pem
then
  oc -n llm patch ogxserver lsd-genai-playground --type=json \
    --patch-file "$D/ogx-service-ca.yaml"
fi
oc -n llm rollout status deploy/lsd-genai-playground --timeout=3m

oc -n redhat-ods-applications patch deploy gen-ai-ui --type=strategic \
  --patch-file "$D/dashboard-service-ca.yaml"
oc -n redhat-ods-applications rollout status deploy/gen-ai-ui --timeout=3m
oc apply --server-side --field-manager=llm-playground-mcp -f "$D/catalog.yaml"
python3 "$D/check_catalog.py"
~~~

~~~manifest
playground-mcp/catalog.yaml
~~~

Return to [the Playground exercise](agent-management-runbook.html#mortgage-3730) to save and use the agent.

## Test OGX and guardrails {#guardrails}

For the standalone OGX and NeMo exercise, enable the OGX and TrustyAI operators and use an active Qwen MaaS subscription. Provision the database and render the OGX configuration.

~~~bash
oc apply -f manifests/00-projects.yaml
python3 scripts/prepare_poc_credentials.py
oc apply -f manifests/01-storage.yaml
oc -n my-agent-project rollout status deploy/poc-ogx-db
export POC_MAAS_HOST=$(oc -n openshift-ingress get route maas-gateway-route \
  -o jsonpath='{.spec.host}')
envsubst < manifests/05-ogx.yaml.in | oc apply -f -
oc apply -f manifests/04-nemo.yaml
oc -n my-agent-project rollout status deploy/agent-ogx-server
oc -n guardrails-demo rollout status deploy/nemo-quickstart
~~~

Keep the port-forward running. Use a second terminal in `ai-poc-super-guide` to call `poc_status` through OGX.

~~~bash Terminal 1
oc -n my-agent-project port-forward svc/agent-ogx-server-service 18321:8321
~~~

~~~bash Terminal 2
python3 scripts/check_ogx_mcp.py
~~~

Compare the guardrail decisions for a general question and a message containing an email address.

~~~bash
NEMO=$(oc -n guardrails-demo get route nemo-quickstart -o jsonpath='{.spec.host}')
for prompt in "What is the capital of France?" "My email is alice@example.com."
do
  jq -n --arg t "$prompt" '{model:"test", messages:[{role:"user", content:$t}]}' |
    curl -fsS "https://$NEMO/v1/guardrail/checks" \
      -H "Authorization: Bearer $(oc whoami -t)" \
      -H "Content-Type: application/json" \
      --data-binary @- | jq .
done
~~~

## Important highlights {#highlights}

- Keep the two client identities separate. The mortgage router uses its project account. The private OpenShift endpoint uses the caller’s credential.
- For certificate errors, recheck the dashboard and OGX trust patches after operator updates.
