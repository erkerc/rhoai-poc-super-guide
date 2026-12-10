# Submodule 03 — MCP Management (Catalog, Lifecycle Operator & MCP Gateway)

Creates the `mcp-poc` namespace, an `MCPServer` CR managed by RHOAI 3.5's MCP Lifecycle Operator,
and an `MCPGatewayExtension` + `MCPServerRegistration` + `MCPVirtualServer` (RHCL 1.4.1+/1.5.0).

## Customizable Parameters
- `spec.source.containerImage.ref` in `sample-mcp-server.yaml`: swap with any streamable-HTTP MCP server image.
- `toolPrefix` in `mcp-registration.yaml`: prefix injected by MCP Gateway to prevent tool-name collisions.
- Prerequisites: `DataScienceCluster.spec.components.mcplifecycleoperator.managementState=Managed` (OCP 4.22+) and `OdhDashboardConfig.spec.dashboardConfig.mcpCatalog=true`.
