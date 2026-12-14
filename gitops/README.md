# Red Hat AI Enterprise PoC — Kustomize GitOps Repository

> **Interactive HTML Guide:** Open `gitops-guide.html` in any browser for the full interactive step-by-step GitOps & Kustomize walkthrough covering platform operators, all 8 modular PoC submodule installations, and Argo CD sync waves.

Declarative, **idempotent** Kustomize repository to install Red Hat OpenShift AI 3.5+ and all
required & optional dependent operators, verify every inter-operator dependency, and deploy all
8 modular PoC capabilities (`MaaS`, `GPU`, `MCP`, `Agents`, `MLflow`, `EvalHub`, `Workbenches`, `External Models`).

## Quick Start

```bash
# 1. (Optional) Choose operator channels/versions & optional modules interactively
./scripts/configure.sh --interactive

#    Or edit versions.env directly and regenerate overlays/custom:
./scripts/configure.sh

# 2. Preview generated Kustomize manifests
kustomize build overlays/custom

# 3. Run idempotent check-or-patch operator + operand installation
#    (Never duplicates existing Subscriptions or OperatorGroups; patches only diffs!)
./scripts/apply-idempotent.sh

# 4. Verify CSVs, CRDs, RHCL bundled sub-operators, DSC, RWX storage & GPU readiness
./scripts/verify-deps.sh
```

## Pure Kustomize Overlays (Argo CD / `oc apply -k`)

| Overlay | Included Operators | Command |
|---|---|---|
| `overlays/poc-minimal` | Core only (`cert-manager`, `lws`, `coo`, `loki`, `otel`, `rhcl`, `rhoai`) | `oc apply -k overlays/poc-minimal` |
| `overlays/poc-gpu-full` | Core + `nfd` + `nvidia-gpu` + `jobset` | `oc apply -k overlays/poc-gpu-full` |
| `overlays/custom` | Generated from `versions.env` with custom channels/CSVs/toggles | `oc apply -k overlays/custom` |

> **Important for raw `oc apply -k`:** Because OLM installs Operators asynchronously and CRDs
> (`Kuadrant`, `LeaderWorkerSetOperator`, `ClusterPolicy`, `DataScienceCluster`) only exist after
> their Operator CSV reaches `Succeeded`, use `./scripts/apply-idempotent.sh` for single-pass CLI
> installs, or Argo CD Sync Waves (`argocd.argoproj.io/sync-wave`) when using GitOps.

## Operator Version Selection & Dependency Matrix (OCP 4.22 Verified)

| Operator Package | Catalog | InstallMode | Recommended Channel | Alternative Channels | Dependencies |
|---|---|---|---|---|---|
| `openshift-cert-manager-operator` | `redhat-operators` | AllNamespaces | `stable-v1` (v1.21.0) | `stable-v1.21`, `stable-v1.20`, `stable-v1.19` | None |
| `leader-worker-set` | `redhat-operators` | **OwnNamespace** | `stable-v1.0` (v1.0.1) | — | None |
| `cluster-observability-operator` | `redhat-operators` | AllNamespaces | `stable` (v1.5.5) | `fast` | None |
| `loki-operator` | **`redhat-operators`** | AllNamespaces | `stable-6.7` (v6.7.0) | `stable-6.6`, `stable-6.5` | S3 bucket (ODF/NooBaa) |
| `opentelemetry-product` | `redhat-operators` | AllNamespaces | `stable` (v0.158.0) | — | None |
| `rhcl-operator` | `redhat-operators` | AllNamespaces | `stable-1.5` (v1.5.0) | `stable-1.4` (v1.4.4), `stable` (v1.4.3) | `cert-manager`, GatewayClass `openshift-default` |
| `rhods-operator` | `redhat-operators` | AllNamespaces | `stable-3.5` (3.5.4) | `stable-3.x`, `eus-3.5`, `stable-3.4`, `beta` | `cert-manager`, `rhcl`, `lws`, `coo` |
| `nfd` *(optional)* | `redhat-operators` | **OwnNamespace** | `stable` (4.22.0) | — | None |
| `gpu-operator-certified` *(optional)* | `certified-operators` | **OwnNamespace** | `v26.7` (v26.7.3) | `v26.3`, `v25.10`, `v25.3`, `stable` | **`nfd`** + `NodeFeatureDiscovery` CR |
| `job-set` *(optional)* | `redhat-operators` | **OwnNamespace** | `stable-v1.0` (v1.0.1) | — | Required for RHOAI `trainer: Managed` |
| `kueue-operator` *(optional)* | `redhat-operators` | AllNamespaces | `stable-v1.5` (v1.5.1) | `stable-v1.4`, `stable-v1.3` | `cert-manager` |
| `servicemeshoperator3` *(optional)* | `redhat-operators` | AllNamespaces | `stable-3.5` (v3.5.1) | `stable-3.4`, `stable` | Optional on OCP 4.19+ |

## Submodules

| Directory | Capability | Apply Command |
|---|---|---|
| `submodules/01-maas/` | GatewayClass, Gateway, OPT-125M Simulator, MaaS Governance | `oc apply -k submodules/01-maas` |
| `submodules/02-gpu/` | `NVidia GPU L40s 48GB` HardwareProfile, RWX CephFS PVC, Qwen3.8 NVFP4 | `oc apply -k submodules/02-gpu` |
| `submodules/03-mcp/` | MCP Lifecycle `MCPServer` + MCP Gateway integration | `oc apply -k submodules/03-mcp` |
| `submodules/04-agents/` | `NemoGuardrails` + Agent safety config | `oc apply -k submodules/04-agents` |
| `submodules/05-mlflow/` | Managed `MLflow` CR (minimal SQLite PoC / S3 ready) | `oc apply -k submodules/05-mlflow` |
| `submodules/06-evalhub/` | TrustyAI `EvalHub` CR + tenant namespace | `oc apply -k submodules/06-evalhub` |
| `submodules/07-workbenches/` | Data Science Project + JupyterLab `Notebook` CR | `oc apply -k submodules/07-workbenches` |
| `submodules/08-external-models/` | Native `ExternalProvider` + `ExternalModel` (OpenAI, Claude, API Passthrough) + MaaS Governance | `oc apply -k submodules/08-external-models` |

## OdhDashboardConfig UI Features (Enabled by Default, Overridable)

`operators/required/rhoai/odh-dashboard-config.yaml` enables all 28 RHOAI 3.5.4 UI feature flags (`genAiStudio`, `modelAsService`, `vLLMDeploymentOnMaaS`, `mcpCatalog`, `mcpRegistry`, `guardrails`, `agentOps`, `agentsCatalog`, `promptManagement`, `globalProjectPrompts`, `autorag`, `automl`, `observabilityDashboard`, `projectRBAC`, `roleManagement`, `externalModels`, `aiAssetCustomEndpoints`, etc.) and `genAiStudioConfig.aiAssetCustomEndpoints.externalProviders: true` by default.

To override any flag without editing the base manifest:
1. Create a minimal override YAML (e.g. `overlays/custom/patches/odh-dashboard-config.yaml`) containing only the fields you want to change.
2. Set `DASHBOARD_CONFIG_OVERRIDE="overlays/custom/patches/odh-dashboard-config.yaml"` in `versions.env` (or set `APPLY_DASHBOARD_UI_FEATURES="false"` to disable the default patch entirely).
3. Re-run `./scripts/apply-idempotent.sh`.

## Known KB & Platform Gotchas Built Into This Repo

1. **RHOAI 2.x vs 3.x channel trap:** `stable` still tracks `2.25.x`. Always select `stable-3.5`, `stable-3.x`, or `eus-3.5`.
2. **Loki dual-catalog trap:** `loki-operator` exists in both `community-operators` and `redhat-operators`. Every manifest pins `source: redhat-operators`.
3. **OwnNamespace OperatorGroup trap:** `leader-worker-set`, `job-set`, `nfd`, and `gpu-operator-certified` fail with `AllNamespaces` — all four use `targetNamespaces`.
4. **RHCL 1.5 CPU starvation fix:** Default `200m` CPU causes `kuadrant-operator-controller-manager` liveness `exitCode 137` restarts; `rhcl/subscription.yaml` bumps limits to `1` CPU / `1Gi` RAM.
5. **OLMv1 redirect on OCP 4.21/4.22:** CLI `Subscription` avoids the Console OLMv1 `ClusterExtensions` redirect when installing NFD / NVIDIA GPU Operator.
6. **RHOAIENG-67534 (MLflow before EvalHub):** Deploy `submodules/05-mlflow` before `submodules/06-evalhub`.
