# Red Hat AI Enterprise PoC — Kustomize GitOps Repository

> **Interactive HTML Guide:** Open `gitops-guide.html` in any browser for the full interactive step-by-step GitOps & Kustomize walkthrough covering platform operators, all 8 modular PoC submodule installations, and Argo CD sync waves.

Declarative, **idempotent** Kustomize repository to install **Red Hat OpenShift AI 3.6 GA** (and 3.5+) and all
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

## Operator Version Selection & Dependency Matrix (OCP 4.22 / RHOAI 3.6 Verified)

| Operator Package | Catalog | InstallMode | Recommended Channel | Alternative Channels | Dependencies |
|---|---|---|---|---|---|
| `openshift-cert-manager-operator` | `redhat-operators` | AllNamespaces | `stable-v1` (v1.21.0) | `stable-v1.21`, `stable-v1.20`, `stable-v1.19` | None |
| `leader-worker-set` | `redhat-operators` | **OwnNamespace** | `stable-v1.0` (v1.0.1) | — | None |
| `cluster-observability-operator` | `redhat-operators` | AllNamespaces | `stable` (v1.5.5) | `fast` | None |
| `loki-operator` | **`redhat-operators`** | AllNamespaces | `stable-6.7` (v6.7.0) | `stable-6.6`, `stable-6.5` | S3 bucket (ODF/NooBaa) |
| `opentelemetry-product` | `redhat-operators` | AllNamespaces | `stable` (v0.158.0) | — | None |
| `rhcl-operator` | `redhat-operators` | AllNamespaces | `stable-1.5` (**v1.5.1+** for 3.6!) | `stable-1.4` (v1.4.4) | `cert-manager`, GatewayClass `openshift-default` |
| `rhods-operator` | `redhat-operators` | AllNamespaces | **`stable-3.6` (3.6.0 GA)** | `stable-3.x`, `stable-3.5`, `eus-3.5` | `cert-manager`, `rhcl >= 1.5.1`, `lws`, `coo` |
| `nfd` *(optional)* | `redhat-operators` | **OwnNamespace** | `stable` (4.22.0) | — | None |
| `gpu-operator-certified` *(optional)* | `certified-operators` | **OwnNamespace** | `v26.7` (v26.7.3) | `v26.3`, `v25.10`, `v25.3`, `stable` | **`nfd`** + `NodeFeatureDiscovery` CR |
| `job-set` *(optional)* | `redhat-operators` | **OwnNamespace** | `stable-v1.0` (v1.0.1) | — | Required for RHOAI `trainer: Managed` (v2.3) |
| `kueue-operator` *(optional)* | `redhat-operators` | AllNamespaces | `stable-v1.5` (v1.5.1) | `stable-v1.4`, `stable-v1.3` | `cert-manager` (RHBoK 1.4+ for Trainer v2.3) |
| `servicemeshoperator3` *(optional)* | `redhat-operators` | AllNamespaces | `stable-3.5` (v3.5.2) | `stable-3.4`, `stable` | Optional on OCP 4.19+ |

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

## Known KB & RHOAI 3.6 Platform Gotchas Built Into This Repo

1. **RHOAI 3.6 `DataScienceCluster` v3 API:** `operators/required/rhoai/dsc.yaml` now uses `datasciencecluster.opendatahub.io/v3` (`dashboard.standard`, `dashboard.maasPortal`, `aiHub`, `data.featureStore`, `data.dataRegistry`; `trainingoperator`, `llamastackoperator`, and `kserve.wva` removed). Before upgrading 3.5 → 3.6, run `rhai-cli lint --target-version 3.6.0` (container `registry.redhat.io/rhoai/rhai-cli-rhel9:v3.6`).
2. **RHCL 1.5.1+ mandatory for RHOAI 3.6:** RHOAI 3.6 enables `maas-telemetry` `TelemetryPolicy` by default; RHCL 1.5.0 cuts off streams after 45–50s due to Envoy listener drain. Always run RHCL `1.5.1+`.
3. **RHCL `MissingDependency` startup cache:** If RHCL starts before Istio/GatewayClass CRDs exist, policies fail open; restart ONLY `kuadrant-operator-controller-manager` with `-l app=kuadrant,control-plane=controller-manager` (`apply-idempotent.sh` handles this automatically).
4. **RHOAI 2.x vs 3.x channel trap:** `stable` still tracks `2.25.x`. Always select `stable-3.6`, `stable-3.5`, `stable-3.x`, or `eus-3.5`.
5. **Loki dual-catalog trap:** `loki-operator` exists in both `community-operators` and `redhat-operators`. Every manifest pins `source: redhat-operators`.
6. **OwnNamespace OperatorGroup trap:** `leader-worker-set`, `job-set`, `nfd`, and `gpu-operator-certified` fail with `AllNamespaces` — all four use `targetNamespaces`.
7. **RHOAIENG-67534 & 3.6 EvalHub TLS:** Deploy `submodules/05-mlflow` before `submodules/06-evalhub`. In RHOAI 3.6, `MLFLOW_INSECURE_SKIP_VERIFY=true` is removed — use `spec.mlflow.tls.caBundle` for custom/self-signed external MLflow routes.
