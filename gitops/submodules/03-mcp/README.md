# Submodule 03 — MCP Management (OpenShift MCP, OpenShift AI MCP, RHCL 1.5 Gateway & Zero-Token Playground)

Creates the `mcp-poc` namespace and deploys the full RHOAI 3.6 MCP stack:

1. **RHCL 1.5 Federated MCP Gateway (`mcp-gateway.yaml`):**
   - Self-signed cert-manager TLS cert (`mcp-gateway-tls`), single hostname-less HTTPS `Gateway/mcp-gateway` (`openshift-default`), `MCPGatewayExtension/mcp-poc-gateway` (`publicHost`), and passthrough `Route/mcp-gateway`.
2. **OpenShift MCP Server (`sample-mcp-server.yaml`, `mcp.x-k8s.io/v1beta1`):**
   - Official signed `registry.redhat.io/openshift-mcp/openshift-mcp-server-rhel9` running read-only (`core`, `config` toolsets) with its own `ServiceAccount/openshift-mcp-server` (`view` ClusterRole) — **zero client token required**.
   - Auto-registered on the MCP Gateway via `spec.gateway` (`prefix: ocp_`).
3. **Red Hat OpenShift AI MCP Server (`rhoai-mcp-server.yaml`, `mcp.x-k8s.io/v1beta1`):**
   - Official signed `registry.redhat.io/rhoai/odh-rhoai-mcp-rhel9` running read-only (`RHOAI_MCP_READ_ONLY_MODE=true`, `RHOAI_MCP_OIDC_ENABLED=false`) with its own `ServiceAccount/rhoai-mcp-server` + `ClusterRole/rhoai-mcp-server-readonly`, `service-ca.crt` for Model Catalog / llm-d Planner, and `/tmp` EmptyDir — **zero client token required**.
   - Auto-registered on the MCP Gateway via `spec.gateway` (`prefix: rhoai_`).
4. **Zero-Token Gen AI Studio Playground Registration (`playground-mcp-configmap.yaml`):**
   - Creates `ConfigMap/gen-ai-aa-mcp-servers` in `redhat-ods-applications` exposing **OpenShift-MCP-Server**, **OpenShift-AI-MCP-Server**, and **Federated-MCP-Gateway** directly in Playground with no bearer token prompt.
   - Both `MCPServer` CRs set `spec.network.ingressFrom` for `redhat-ods-applications`, `mcp-poc`, `openshift-ingress`, `llm`, and any Data Science Project (`opendatahub.io/dashboard: "true"`).

## Apply Command
```bash
CLUSTER_DOMAIN=$(oc get ingresses.config/cluster -o jsonpath='{.spec.domain}')
kustomize build submodules/03-mcp | sed "s/REPLACE_CLUSTER_DOMAIN/${CLUSTER_DOMAIN}/g" | oc apply -f -
```

## Customizable Parameters
- `REPLACE_CLUSTER_DOMAIN`: replaced via `sed` with `oc get ingresses.config/cluster -o jsonpath='{.spec.domain}'`.
- `RHOAI_MCP_OIDC_ENABLED`: set to `"false"` (default here) for zero-token Playground demos; switch to `"true"` with `token-review` + `user-token` for multi-user production RBAC passthrough.
- Prerequisites: `DataScienceCluster` v3 `spec.components.mcplifecycleoperator.managementState=Managed` (GA in RHOAI 3.6) and `OdhDashboardConfig.spec.dashboardConfig.mcpCatalog=true`.
