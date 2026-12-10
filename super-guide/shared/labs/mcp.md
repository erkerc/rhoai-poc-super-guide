## Enable MCP management {#s1}

Use an OpenShift AI cluster with Red Hat Connectivity Link and the MCP gateway controller installed. Check the DataScienceCluster name before patching it.

~~~bash
oc get datasciencecluster
oc -n openshift-operators get deploy mcp-gateway-controller
oc apply -f manifests/00-projects.yaml
oc patch datasciencecluster.v2 default-dsc --type=merge \
  -p '{"spec":{"components":{"mcplifecycleoperator":{"managementState":"Managed"}}}}'
oc -n redhat-ods-applications patch odhdashboardconfig odh-dashboard-config \
  --type=merge -p '{"spec":{"dashboardConfig":{"mcpCatalog":true}}}'
oc wait crd/mcpservers.mcp.x-k8s.io \
  --for=condition=Established --timeout=5m
~~~

## Deploy the gateway and status tool {#cluster-execution}

Apply the listener, register the tool, and configure the gateway’s trust before opening a client connection.

~~~bash
oc apply -f manifests/08-mcp-gateway.yaml
oc apply -f manifests/07-mcp-server.yaml
oc apply -f manifests/09-mcp-authorino-tls.yaml
oc -n mcp-test wait mcpserverregistration/poc-status \
  --for=condition=Ready --timeout=10m
~~~

~~~manifest
08-mcp-gateway.yaml
~~~

## Call the gateway {#s9}

Keep the port-forward running in the first terminal. Open the second terminal in `ai-poc-super-guide`.

~~~bash Terminal 1
oc -n gateway-system port-forward \
  svc/mcp-gateway-openshift-default 18993:8001
~~~

~~~bash Terminal 2
export POC_MCP_TOKEN=$(oc -n my-agent-project create token poc-client \
  --audience=poc-mcp-gateway --duration=10m)
python3 scripts/check_mcp.py
unset POC_MCP_TOKEN
~~~

## Important highlights {#highlights}

- The backend registration and client traffic use different gateway listeners. Wait for the registration to become Ready.
- Continue to [the Playground connection steps](agent-management-runbook.html#playground-mcp) to use the mortgage or OpenShift tools.
