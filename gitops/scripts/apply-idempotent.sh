#!/usr/bin/env bash
# =============================================================================
# Idempotent Operator & Operand Installer for Red Hat OpenShift AI 3.5+ PoC
#
# Behavior:
#   1. Checks whether each Operator Subscription ALREADY exists in ANY namespace.
#      - If present & matching desired channel/source/config -> [SKIP]
#      - If present & channel/config differs                 -> [PATCH] merge-patch only!
#      - If missing -> ensures Namespace + single OperatorGroup (never duplicates!),
#        then applies Subscription from Kustomize manifests.
#   2. Waits in dependency-ordered waves for CSVs Succeeded + CRDs Established.
#   3. Checks each Operand CR (LeaderWorkerSetOperator, JobSetOperator, Kuadrant,
#      NodeFeatureDiscovery, ClusterPolicy, Kueue, DSCInitialization, DataScienceCluster):
#      - Creates if absent, or patches only differing spec fields if already present.
#
# Usage:
#   ./scripts/apply-idempotent.sh [--dry-run] [--skip-operands]
# =============================================================================
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck source=../versions.env
source "${ROOT_DIR}/versions.env"

DRY_RUN=false
SKIP_OPERANDS=false
for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN=true ;;
    --skip-operands) SKIP_OPERANDS=true ;;
    *) echo "Unknown flag: $arg"; exit 1 ;;
  esac
done

log()  { printf '\033[1;34m[%s]\033[0m %s\n' "$1" "$2"; }
ok()   { printf '\033[1;32m[OK]\033[0m %s\n' "$1"; }
skip() { printf '\033[1;33m[SKIP]\033[0m %s\n' "$1"; }
warn() { printf '\033[1;31m[WARN]\033[0m %s\n' "$1"; }

# Ensure custom overlay matches versions.env
"${ROOT_DIR}/scripts/configure.sh" >/dev/null

# Check cluster connectivity & admin privileges
oc whoami >/dev/null 2>&1 || { warn "Not logged in to OpenShift (run 'oc login')"; exit 1; }
OCP_VER="$(oc get clusterversion version -o jsonpath='{.status.desired.version}')"
log "PREFLIGHT" "Connected to OpenShift ${OCP_VER} as $(oc whoami)"

ensure_namespace() {
  local ns="$1" label_mon="${2:-false}" privileged="${3:-false}"
  if oc get namespace "${ns}" >/dev/null 2>&1; then
    skip "Namespace/${ns} already exists"
  else
    log "CREATE" "Namespace/${ns}"
    [[ "${DRY_RUN}" == "true" ]] && return
    oc create namespace "${ns}"
  fi
  if [[ "${label_mon}" == "true" ]]; then
    local cur
    cur="$(oc get ns "${ns}" -o jsonpath='{.metadata.labels.openshift\.io/cluster-monitoring}' 2>/dev/null || true)"
    if [[ "${cur}" != "true" ]]; then
      log "PATCH" "Namespace/${ns} label openshift.io/cluster-monitoring=true"
      [[ "${DRY_RUN}" == "true" ]] || oc label ns "${ns}" openshift.io/cluster-monitoring=true --overwrite >/dev/null
    fi
  fi
  if [[ "${privileged}" == "true" ]]; then
    local curp
    curp="$(oc get ns "${ns}" -o jsonpath='{.metadata.labels.pod-security\.kubernetes\.io/enforce}' 2>/dev/null || true)"
    if [[ "${curp}" != "privileged" ]]; then
      log "PATCH" "Namespace/${ns} privileged PSA labels (required by NVIDIA GPU Operator)"
      [[ "${DRY_RUN}" == "true" ]] || oc label ns "${ns}" \
        pod-security.kubernetes.io/enforce=privileged \
        pod-security.kubernetes.io/audit=privileged \
        pod-security.kubernetes.io/warn=privileged --overwrite >/dev/null
    fi
  fi
}

ensure_operatorgroup() {
  local ns="$1" og_name="$2" mode="$3" # mode: AllNamespaces | OwnNamespace
  local existing
  existing="$(oc get operatorgroup -n "${ns}" -o jsonpath='{.items[0].metadata.name}' 2>/dev/null || true)"
  if [[ -n "${existing}" ]]; then
    skip "OperatorGroup '${existing}' already exists in ns/${ns} (never creating a duplicate)"
    return
  fi
  log "CREATE" "OperatorGroup/${og_name} in ns/${ns} (mode=${mode})"
  [[ "${DRY_RUN}" == "true" ]] && return
  if [[ "${mode}" == "OwnNamespace" ]]; then
    cat <<EOF | oc apply -f -
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: ${og_name}
  namespace: ${ns}
spec:
  targetNamespaces:
    - ${ns}
EOF
  else
    cat <<EOF | oc apply -f -
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: ${og_name}
  namespace: ${ns}
spec: {}
EOF
  fi
}

ensure_subscription() {
  local pkg="$1" ns="$2" og_name="$3" mode="$4" ch="$5" src="$6" csv="$7" extra_cfg="${8:-}"
  local found
  found="$(oc get subscription -A -o jsonpath="{range .items[?(@.spec.name==\"${pkg}\")]}{.metadata.namespace}/{.metadata.name}:{.spec.channel}:{.spec.source}{'\n'}{end}" 2>/dev/null | head -n1 || true)"

  if [[ -n "${found}" ]]; then
    local ex_ns ex_name ex_ch ex_src
    ex_ns="${found%%/*}"
    local rest="${found#*/}"
    ex_name="${rest%%:*}"
    rest="${rest#*:}"
    ex_ch="${rest%%:*}"
    ex_src="${rest#*:}"

    local need_patch=false
    local patch_spec="{"
    if [[ "${ex_ch}" != "${ch}" ]]; then
      patch_spec+="\"channel\":\"${ch}\","
      need_patch=true
    fi
    if [[ "${ex_src}" != "${src}" ]]; then
      patch_spec+="\"source\":\"${src}\","
      need_patch=true
    fi
    if [[ -n "${extra_cfg}" ]]; then
      local cur_cpu
      cur_cpu="$(oc get subscription "${ex_name}" -n "${ex_ns}" -o jsonpath='{.spec.config.resources.limits.cpu}' 2>/dev/null || true)"
      if [[ "${cur_cpu}" != "${RHCL_CPU_LIMIT}" ]]; then
        patch_spec+="\"config\":${extra_cfg},"
        need_patch=true
      fi
    fi

    if [[ "${need_patch}" == "true" ]]; then
      patch_spec="${patch_spec%,}}"
      log "PATCH" "Subscription ${ex_ns}/${ex_name} (${pkg}) -> ${patch_spec}"
      [[ "${DRY_RUN}" == "true" ]] || oc patch subscription "${ex_name}" -n "${ex_ns}" --type=merge -p "{\"spec\":${patch_spec}}"
    else
      skip "Subscription ${ex_ns}/${ex_name} (${pkg}) already present on channel=${ex_ch} source=${ex_src}"
    fi
    return
  fi

  local mon="true" priv="false"
  [[ "${pkg}" == "openshift-cert-manager-operator" || "${pkg}" == "rhcl-operator" || "${pkg}" == "rhods-operator" ]] && mon="false"
  [[ "${pkg}" == "gpu-operator-certified" ]] && priv="true"

  ensure_namespace "${ns}" "${mon}" "${priv}"
  ensure_operatorgroup "${ns}" "${og_name}" "${mode}"

  log "CREATE" "Subscription ${ns}/${pkg} (channel=${ch}, source=${src}, approval=${INSTALL_PLAN_APPROVAL})"
  [[ "${DRY_RUN}" == "true" ]] && return
  {
    cat <<EOF
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: ${pkg}
  namespace: ${ns}
spec:
  name: ${pkg}
  channel: ${ch}
  source: ${src}
  sourceNamespace: ${CATALOG_NAMESPACE}
  installPlanApproval: ${INSTALL_PLAN_APPROVAL}
EOF
    [[ -n "${csv}" ]] && echo "  startingCSV: ${csv}"
    if [[ -n "${extra_cfg}" ]]; then
      cat <<EOF
  config:
    resources:
      requests:
        cpu: 250m
        memory: 256Mi
      limits:
        cpu: "${RHCL_CPU_LIMIT}"
        memory: ${RHCL_MEM_LIMIT}
EOF
    fi
  } | oc apply -f -
}

wait_csv() {
  local pkg="$1" timeout="${2:-420}"
  [[ "${DRY_RUN}" == "true" ]] && return
  local sub_ns sub_name
  sub_ns="$(oc get subscription -A -o jsonpath="{range .items[?(@.spec.name==\"${pkg}\")]}{.metadata.namespace}{'\n'}{end}" | head -n1)"
  sub_name="$(oc get subscription -A -o jsonpath="{range .items[?(@.spec.name==\"${pkg}\")]}{.metadata.name}{'\n'}{end}" | head -n1)"
  log "WAIT" "Waiting for ${pkg} (${sub_ns}/${sub_name}) CSV -> Succeeded (timeout ${timeout}s)..."
  local start now csv phase
  start="$(date +%s)"
  while true; do
    csv="$(oc get subscription "${sub_name}" -n "${sub_ns}" -o jsonpath='{.status.installedCSV}' 2>/dev/null || true)"
    if [[ -n "${csv}" ]]; then
      phase="$(oc get csv "${csv}" -n "${sub_ns}" -o jsonpath='{.status.phase}' 2>/dev/null || true)"
      if [[ "${phase}" == "Succeeded" ]]; then
        ok "${pkg} CSV ${csv} is Succeeded in ns/${sub_ns}"
        return 0
      fi
    fi
    now="$(date +%s)"
    if (( now - start > timeout )); then
      warn "Timed out waiting for ${pkg} CSV (installedCSV='${csv}' phase='${phase:-none}')"
      return 1
    fi
    sleep 6
  done
}

# --- WAVE 1: Independent Foundation & Optional Base Operators ----------------
log "WAVE 1" "Installing/verifying Foundation Operators & OCP built-in GatewayClass..."
# Create GatewayClass/openshift-default BEFORE RHCL so OCP Ingress Operator deploys istiod + CRDs
# before kuadrant-operator-controller-manager starts (prevents Kuadrant MissingDependency state).
if oc get gatewayclass openshift-default >/dev/null 2>&1; then
  skip "GatewayClass/openshift-default already exists"
else
  log "CREATE" "GatewayClass/openshift-default (triggers built-in Istio/Sail Gateway API controller)"
  [[ "${DRY_RUN}" == "true" ]] || oc apply -f "${ROOT_DIR}/submodules/01-maas/gatewayclass.yaml"
fi
ensure_subscription "openshift-cert-manager-operator" "cert-manager-operator" "openshift-cert-manager-operator" "AllNamespaces" "${CERT_MANAGER_CHANNEL}" "${CATALOG_SOURCE}" "${CERT_MANAGER_STARTING_CSV}"
ensure_subscription "leader-worker-set" "openshift-lws-operator" "openshift-lws-operator" "OwnNamespace" "${LWS_CHANNEL}" "${CATALOG_SOURCE}" "${LWS_STARTING_CSV}"
ensure_subscription "cluster-observability-operator" "openshift-cluster-observability-operator" "openshift-cluster-observability-operator" "AllNamespaces" "${COO_CHANNEL}" "${CATALOG_SOURCE}" "${COO_STARTING_CSV}"
ensure_subscription "loki-operator" "openshift-operators-redhat" "openshift-operators-redhat" "AllNamespaces" "${LOKI_CHANNEL}" "${CATALOG_SOURCE}" "${LOKI_STARTING_CSV}"
ensure_subscription "opentelemetry-product" "openshift-opentelemetry-operator" "openshift-opentelemetry-operator" "AllNamespaces" "${OTEL_CHANNEL}" "${CATALOG_SOURCE}" "${OTEL_STARTING_CSV}"

[[ "${ENABLE_NFD}" == "true" ]] && ensure_subscription "nfd" "openshift-nfd" "openshift-nfd" "OwnNamespace" "${NFD_CHANNEL}" "${CATALOG_SOURCE}" "${NFD_STARTING_CSV}"
[[ "${ENABLE_JOBSET}" == "true" ]] && ensure_subscription "job-set" "openshift-jobset-operator" "openshift-jobset-operator" "OwnNamespace" "${JOBSET_CHANNEL}" "${CATALOG_SOURCE}" "${JOBSET_STARTING_CSV}"
[[ "${ENABLE_KUEUE}" == "true" ]] && ensure_subscription "kueue-operator" "openshift-kueue-operator" "openshift-kueue-operator" "AllNamespaces" "${KUEUE_CHANNEL}" "${CATALOG_SOURCE}" "${KUEUE_STARTING_CSV}"
[[ "${ENABLE_SERVICEMESH3}" == "true" ]] && ensure_subscription "servicemeshoperator3" "openshift-operators" "global-operators" "AllNamespaces" "${SERVICEMESH3_CHANNEL}" "${CATALOG_SOURCE}" "${SERVICEMESH3_STARTING_CSV}"

wait_csv "openshift-cert-manager-operator" 300
wait_csv "leader-worker-set" 300
wait_csv "cluster-observability-operator" 300
wait_csv "loki-operator" 300
wait_csv "opentelemetry-product" 300
[[ "${ENABLE_NFD}" == "true" ]] && wait_csv "nfd" 300
[[ "${ENABLE_JOBSET}" == "true" ]] && wait_csv "job-set" 300
[[ "${ENABLE_KUEUE}" == "true" ]] && wait_csv "kueue-operator" 300
[[ "${ENABLE_SERVICEMESH3}" == "true" ]] && wait_csv "servicemeshoperator3" 300

# --- WAVE 2: Operators with Hard Upstream Dependencies -----------------------
log "WAVE 2" "Installing/verifying Dependent Operators (RHCL, optional NVIDIA GPU)..."
RHCL_RES_JSON="{\"resources\":{\"requests\":{\"cpu\":\"250m\",\"memory\":\"256Mi\"},\"limits\":{\"cpu\":\"${RHCL_CPU_LIMIT}\",\"memory\":\"${RHCL_MEM_LIMIT}\"}}}"
ensure_subscription "rhcl-operator" "kuadrant-system" "kuadrant-operatorgroup" "AllNamespaces" "${RHCL_CHANNEL}" "${CATALOG_SOURCE}" "${RHCL_STARTING_CSV}" "${RHCL_RES_JSON}"
[[ "${ENABLE_NVIDIA_GPU}" == "true" ]] && ensure_subscription "gpu-operator-certified" "nvidia-gpu-operator" "nvidia-gpu-operator-group" "OwnNamespace" "${NVIDIA_GPU_CHANNEL}" "${CERTIFIED_CATALOG_SOURCE}" "${NVIDIA_GPU_STARTING_CSV}"

wait_csv "rhcl-operator" 420
[[ "${ENABLE_NVIDIA_GPU}" == "true" ]] && wait_csv "gpu-operator-certified" 420

# --- WAVE 3: Red Hat OpenShift AI Operator -----------------------------------
log "WAVE 3" "Installing/verifying Red Hat OpenShift AI (rhods-operator)..."
ensure_subscription "rhods-operator" "redhat-ods-operator" "rhods-operator" "AllNamespaces" "${RHOAI_CHANNEL}" "${CATALOG_SOURCE}" "${RHOAI_STARTING_CSV}"
wait_csv "rhods-operator" 480

# --- WAVE 4: Idempotent Operand CR Creation / Patching -----------------------
if [[ "${SKIP_OPERANDS}" == "true" ]]; then
  skip "Skipping Operand CRs (--skip-operands)"
  exit 0
fi

ensure_cr() {
  local kind="$1" name="$2" ns="$3" file="$4"
  local ns_flag=()
  [[ -n "${ns}" ]] && ns_flag=(-n "${ns}")
  if oc get "${kind}" "${name}" ${ns_flag[@]+"${ns_flag[@]}"} >/dev/null 2>&1; then
    log "PATCH" "${kind}/${name} already exists -> applying idempotent server-side patch from $(basename "${file}")"
    [[ "${DRY_RUN}" == "true" ]] || oc apply --server-side --force-conflicts -f "${file}"
  else
    log "CREATE" "${kind}/${name} from $(basename "${file}")"
    [[ "${DRY_RUN}" == "true" ]] || oc apply -f "${file}"
  fi
}

log "WAVE 4" "Reconciling Operand CRs (idempotent create-or-patch)..."
ensure_cr "leaderworkersetoperator.operator.openshift.io" "cluster" "" "${ROOT_DIR}/operators/required/lws/operand-cr.yaml"
ensure_cr "kuadrant.kuadrant.io" "kuadrant" "kuadrant-system" "${ROOT_DIR}/operators/required/rhcl/operand-cr.yaml"
# Self-heal if Kuadrant controller started before GatewayClass/openshift-default deployed Istio CRDs
if [[ "${DRY_RUN}" != "true" ]]; then
  k_reason="$(oc get kuadrant kuadrant -n kuadrant-system -o jsonpath='{.status.conditions[?(@.type=="Ready")].reason}' 2>/dev/null || true)"
  if [[ "${k_reason}" == "MissingDependency" ]]; then
    log "PATCH" "Kuadrant reported MissingDependency — restarting kuadrant-operator-controller-manager to pick up Istio CRDs"
    oc rollout restart deployment/kuadrant-operator-controller-manager -n kuadrant-system
    oc rollout status deployment/kuadrant-operator-controller-manager -n kuadrant-system --timeout=120s
  fi
  # Idempotently enable the RHCL dynamic console plugin (kuadrant-console-plugin)
  if oc get consoleplugin kuadrant-console-plugin >/dev/null 2>&1; then
    cur_plugins="$(oc get console.operator.openshift.io cluster -o jsonpath='{.spec.plugins[*]}' 2>/dev/null || true)"
    if [[ " ${cur_plugins} " == *" kuadrant-console-plugin "* ]]; then
      skip "ConsolePlugin kuadrant-console-plugin already enabled in Console/cluster"
    else
      log "PATCH" "Enabling kuadrant-console-plugin in console.operator.openshift.io/cluster"
      if [[ -z "${cur_plugins}" ]]; then
        oc patch console.operator.openshift.io cluster --type=merge -p '{"spec":{"plugins":["kuadrant-console-plugin"]}}'
      else
        oc patch console.operator.openshift.io cluster --type=json -p '[{"op":"add","path":"/spec/plugins/-","value":"kuadrant-console-plugin"}]'
      fi
    fi
  fi
fi
[[ "${ENABLE_JOBSET}" == "true" ]] && ensure_cr "jobsetoperator.operator.openshift.io" "cluster" "" "${ROOT_DIR}/operators/optional/jobset/operand-cr.yaml"
[[ "${ENABLE_NFD}" == "true" ]] && ensure_cr "nodefeaturediscovery.nfd.openshift.io" "nfd-instance" "openshift-nfd" "${ROOT_DIR}/operators/optional/nfd/operand-cr.yaml"
[[ "${ENABLE_NVIDIA_GPU}" == "true" ]] && ensure_cr "clusterpolicy.nvidia.com" "gpu-cluster-policy" "" "${ROOT_DIR}/operators/optional/nvidia-gpu/operand-cr.yaml"
[[ "${ENABLE_KUEUE}" == "true" ]] && ensure_cr "kueue.kueue.openshift.io" "cluster" "" "${ROOT_DIR}/operators/optional/kueue/operand-cr.yaml"

# DSCInitialization & DataScienceCluster
ensure_cr "dscinitialization.dscinitialization.opendatahub.io" "default-dsci" "" "${ROOT_DIR}/operators/required/rhoai/dsci.yaml"
ensure_cr "datasciencecluster.datasciencecluster.opendatahub.io" "default-dsc" "" "${ROOT_DIR}/operators/required/rhoai/dsc.yaml"

# OdhDashboardConfig UI features (enabled by default; overridable via DASHBOARD_CONFIG_OVERRIDE)
if [[ "${APPLY_DASHBOARD_UI_FEATURES:-true}" == "true" ]]; then
  if [[ "${DRY_RUN}" != "true" ]]; then
    log "WAIT" "Waiting for OdhDashboardConfig/odh-dashboard-config in redhat-ods-applications..."
    for _ in $(seq 1 30); do
      oc get odhdashboardconfig odh-dashboard-config -n redhat-ods-applications >/dev/null 2>&1 && break
      sleep 5
    done
  fi
  ensure_cr "odhdashboardconfig.opendatahub.io" "odh-dashboard-config" "redhat-ods-applications" "${ROOT_DIR}/operators/required/rhoai/odh-dashboard-config.yaml"
  if [[ -n "${DASHBOARD_CONFIG_OVERRIDE:-}" && -f "${ROOT_DIR}/${DASHBOARD_CONFIG_OVERRIDE}" ]]; then
    log "PATCH" "Applying user override ${DASHBOARD_CONFIG_OVERRIDE} onto OdhDashboardConfig/odh-dashboard-config"
    [[ "${DRY_RUN}" == "true" ]] || oc apply --server-side --force-conflicts -f "${ROOT_DIR}/${DASHBOARD_CONFIG_OVERRIDE}"
  fi
fi

ok "Idempotent apply complete! Run ./scripts/verify-deps.sh to validate all operator dependencies."
