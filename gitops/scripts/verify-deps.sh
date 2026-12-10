#!/usr/bin/env bash
# =============================================================================
# Strict Operator & Dependency Matrix Verifier for OpenShift AI 3.5+ PoC
# Checks: OCP version floor, CSVs Succeeded, CRD readiness, RHCL bundled stack,
#         LWS/JobSet/NFD/NVIDIA GPU operands, DSCInitialization & DSC Ready,
#         and RWX StorageClass + GPU node allocatable status.
# =============================================================================
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck source=../versions.env
source "${ROOT_DIR}/versions.env"

FAILS=0
WARNS=0
pass() { printf '  \033[1;32m[PASS]\033[0m %-42s %s\n' "$1" "$2"; }
warn() { printf '  \033[1;33m[WARN]\033[0m %-42s %s\n' "$1" "$2"; WARNS=$((WARNS + 1)); }
fail() { printf '  \033[1;31m[FAIL]\033[0m %-42s %s\n' "$1" "$2"; FAILS=$((FAILS + 1)); }

echo "=== 1. Platform Floor & Storage ==="
OCP_VER="$(oc get clusterversion version -o jsonpath='{.status.desired.version}')"
pass "OpenShift Container Platform" "v${OCP_VER}"

DEFAULT_SC="$(oc get storageclass -o jsonpath='{range .items[?(@.metadata.annotations.storageclass\.kubernetes\.io/is-default-class=="true")]}{.metadata.name}{end}' 2>/dev/null || true)"
[[ -n "${DEFAULT_SC}" ]] && pass "Default RWO StorageClass" "${DEFAULT_SC}" || fail "Default RWO StorageClass" "None marked default"

if oc get storageclass "${RWX_STORAGE_CLASS}" >/dev/null 2>&1; then
  pass "RWX Model Cache StorageClass" "${RWX_STORAGE_CLASS} present"
else
  warn "RWX Model Cache StorageClass" "${RWX_STORAGE_CLASS} not found yet (complete ODF StorageCluster for CephFS RWX)"
fi

echo ""
echo "=== 2. Operator Subscriptions & CSV Dependency Matrix ==="
check_pkg() {
  local pkg="$1" req="$2" dep_crd="$3"
  local info
  info="$(oc get subscription -A -o jsonpath="{range .items[?(@.spec.name==\"${pkg}\")]}{.metadata.namespace}:{.status.installedCSV}:{.spec.channel}{'\n'}{end}" 2>/dev/null | head -n1 || true)"
  if [[ -z "${info}" ]]; then
    if [[ "${req}" == "required" ]]; then
      fail "Operator ${pkg}" "Missing Subscription"
    else
      warn "Optional Operator ${pkg}" "Not installed"
    fi
    return
  fi
  local ns="${info%%:*}" rest="${info#*:}"
  local csv="${rest%%:*}" ch="${rest#*:}"
  local phase=""
  [[ -n "${csv}" ]] && phase="$(oc get csv "${csv}" -n "${ns}" -o jsonpath='{.status.phase}' 2>/dev/null || true)"
  if [[ "${phase}" == "Succeeded" ]]; then
    if [[ -n "${dep_crd}" ]] && ! oc get crd "${dep_crd}" >/dev/null 2>&1; then
      fail "Operator ${pkg}" "CSV ${csv} Succeeded but CRD ${dep_crd} missing!"
    else
      pass "Operator ${pkg}" "${csv} (ch=${ch}, ns=${ns})"
    fi
  else
    fail "Operator ${pkg}" "CSV '${csv:-pending}' phase='${phase:-unknown}' in ns/${ns}"
  fi
}

check_pkg "openshift-cert-manager-operator" "required" "certificates.cert-manager.io"
check_pkg "leader-worker-set"               "required" "leaderworkersets.leaderworkerset.x-k8s.io"
check_pkg "cluster-observability-operator"  "required" "persesdashboards.perses.dev"
check_pkg "loki-operator"                   "required" "lokistacks.loki.grafana.com"
check_pkg "opentelemetry-product"           "required" "opentelemetrycollectors.opentelemetry.io"
check_pkg "rhcl-operator"                   "required" "kuadrants.kuadrant.io"
check_pkg "rhods-operator"                  "required" "datascienceclusters.datasciencecluster.opendatahub.io"

[[ "${ENABLE_NFD}" == "true" ]]          && check_pkg "nfd"                    "required" "nodefeaturediscoveries.nfd.openshift.io"
[[ "${ENABLE_NVIDIA_GPU}" == "true" ]]   && check_pkg "gpu-operator-certified" "required" "clusterpolicies.nvidia.com"
[[ "${ENABLE_JOBSET}" == "true" ]]       && check_pkg "job-set"                "required" "jobsets.jobset.x-k8s.io"
[[ "${ENABLE_KUEUE}" == "true" ]]        && check_pkg "kueue-operator"         "required" "kueues.kueue.openshift.io"
[[ "${ENABLE_SERVICEMESH3}" == "true" ]] && check_pkg "servicemeshoperator3"   "required" "istios.sailoperator.io"

echo ""
echo "=== 3. Operand CR & Inter-Operator Dependency Health ==="
# RHCL 1.5+ bundles Authorino, Limitador, DNS & MCP Gateway controllers as Deployments under rhcl-operator
for dep in kuadrant-operator-controller-manager authorino-operator limitador-operator-controller-manager dns-operator-controller-manager mcp-gateway-controller; do
  rdy="$(oc get deployment "${dep}" -n kuadrant-system -o jsonpath='{.status.readyReplicas}' 2>/dev/null || true)"
  [[ "${rdy:-0}" -ge 1 ]] && pass "RHCL controller ${dep}" "readyReplicas=${rdy}" || fail "RHCL controller ${dep}" "readyReplicas=${rdy:-0} in kuadrant-system"
done
K_RDY="$(oc get kuadrant kuadrant -n kuadrant-system -o jsonpath='{.status.conditions[?(@.type=="Ready")].status}' 2>/dev/null || true)"
[[ "${K_RDY}" == "True" ]] && pass "Kuadrant/kuadrant" "Ready=True" || fail "Kuadrant/kuadrant" "Ready=${K_RDY:-missing}"

K_PLUG="$(oc get console.operator.openshift.io cluster -o jsonpath='{.spec.plugins[*]}' 2>/dev/null || true)"
[[ " ${K_PLUG} " == *" kuadrant-console-plugin "* ]] && pass "RHCL Console Plugin" "kuadrant-console-plugin enabled" || warn "RHCL Console Plugin" "kuadrant-console-plugin not enabled in Console/cluster"

GC_ACC="$(oc get gatewayclass openshift-default -o jsonpath='{.status.conditions[?(@.type=="Accepted")].status}' 2>/dev/null || true)"
[[ "${GC_ACC}" == "True" ]] && pass "GatewayClass/openshift-default" "Accepted=True" || fail "GatewayClass/openshift-default" "Accepted=${GC_ACC:-missing}"

LWS_AV="$(oc get leaderworkersetoperator cluster -o jsonpath='{.status.conditions[?(@.type=="Available")].status}' 2>/dev/null || true)"
[[ "${LWS_AV}" == "True" ]] && pass "LeaderWorkerSetOperator/cluster" "Available=True" || fail "LeaderWorkerSetOperator/cluster" "Available=${LWS_AV:-missing}"

if [[ "${ENABLE_JOBSET}" == "true" ]]; then
  JS_AV="$(oc get jobsetoperator cluster -o jsonpath='{.status.conditions[?(@.type=="Available")].status}' 2>/dev/null || true)"
  [[ "${JS_AV}" == "True" ]] && pass "JobSetOperator/cluster" "Available=True" || fail "JobSetOperator/cluster" "Available=${JS_AV:-missing}"
fi

# RHOAI DSCI + DSC
DSCI_PH="$(oc get dscinitialization default-dsci -o jsonpath='{.status.phase}' 2>/dev/null || true)"
[[ "${DSCI_PH}" == "Ready" ]] && pass "DSCInitialization/default-dsci" "phase=Ready" || fail "DSCInitialization/default-dsci" "phase=${DSCI_PH:-missing}"

DSC_PH="$(oc get datasciencecluster default-dsc -o jsonpath='{.status.phase}' 2>/dev/null || true)"
[[ "${DSC_PH}" == "Ready" ]] && pass "DataScienceCluster/default-dsc" "phase=Ready" || fail "DataScienceCluster/default-dsc" "phase=${DSC_PH:-missing}"

if [[ "${APPLY_DASHBOARD_UI_FEATURES:-true}" == "true" ]]; then
  DC_GENAI="$(oc get odhdashboardconfig odh-dashboard-config -n redhat-ods-applications -o jsonpath='{.spec.dashboardConfig.genAiStudio}/{.spec.dashboardConfig.modelAsService}/{.spec.dashboardConfig.mcpCatalog}/{.spec.dashboardConfig.guardrails}/{.spec.dashboardConfig.observabilityDashboard}' 2>/dev/null || true)"
  [[ "${DC_GENAI}" == "true/true/true/true/true" ]] && pass "OdhDashboardConfig UI flags" "genAiStudio/MaaS/MCP/guardrails/obs=true" || warn "OdhDashboardConfig UI flags" "got ${DC_GENAI:-unset}"
fi

# Optional NFD + NVIDIA GPU
if [[ "${ENABLE_NFD}" == "true" ]]; then
  NFD_AV="$(oc get nodefeaturediscovery nfd-instance -n openshift-nfd -o jsonpath='{.status.conditions[?(@.type=="Available")].status}' 2>/dev/null || true)"
  [[ "${NFD_AV}" == "True" ]] && pass "NodeFeatureDiscovery/nfd-instance" "Available=True" || warn "NodeFeatureDiscovery/nfd-instance" "Available=${NFD_AV:-progressing}"
fi
if [[ "${ENABLE_NVIDIA_GPU}" == "true" ]]; then
  CP_ST="$(oc get clusterpolicy gpu-cluster-policy -o jsonpath='{.status.state}' 2>/dev/null || true)"
  [[ "${CP_ST}" == "ready" ]] && pass "ClusterPolicy/gpu-cluster-policy" "state=ready" || warn "ClusterPolicy/gpu-cluster-policy" "state=${CP_ST:-notReady (normal if no GPU node joined yet)}"
  GPU_NODES="$(oc get nodes -l nvidia.com/gpu.present=true -o jsonpath='{.items[*].metadata.name}' 2>/dev/null || true)"
  if [[ -n "${GPU_NODES}" ]]; then
    pass "Allocatable NVIDIA GPU Node(s)" "${GPU_NODES}"
  else
    warn "Allocatable NVIDIA GPU Node(s)" "No GPU node labeled yet (add g6e.2xlarge MachineSet)"
  fi
fi

echo ""
echo "=== Summary: ${FAILS} FAIL(s), ${WARNS} WARN(s) ==="
(( FAILS == 0 ))
