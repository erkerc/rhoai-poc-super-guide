#!/usr/bin/env python3
"""Build Module 00: Platform Foundation & Operator Installation (Pure oc CLI & Console Import YAML).

Zero external wrapper scripts — every command is directly copy-pasteable into
the CLI (`oc`) and every YAML manifest can be imported directly via OpenShift
Web Console (+ Import YAML) or `oc apply -f -`.

Generates:
  deliverables/rhoai-poc-super-guide/guides/platform-operators-runbook.html
"""
from __future__ import annotations

import sys
from pathlib import Path

SUPER_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SUPER_DIR / "shared"))

import poc_theme as pt  # noqa: E402

OUT_PATH = SUPER_DIR / "guides/platform-operators-runbook.html"


def phase_band(kicker: str, title: str, dur: str) -> str:
    return (
        f'<div class="phase-band">'
        f'<div><div class="pk">{kicker}</div><div class="pt">{title}</div></div>'
        f'<div class="pd">{dur}</div>'
        f'</div>'
    )


def sec_head(ico_placeholder: str, kicker: str, title: str, step_id: str | None = None) -> str:
    check = ""
    if step_id:
        check = (
            f'<label class="check-pill">'
            f'<input type="checkbox" aria-label="Mark {title} complete"> Done'
            f'</label>'
        )
    return (
        f'<div class="sec-head">'
        f'<div class="sec-title-box">'
        f'<div class="sec-ico"><img class="rh-ico s24" src="{ico_placeholder}" alt=""></div>'
        f'<div><div class="sec-kicker">{kicker}</div><h2>{title}</h2></div>'
        f'</div>'
        f'{check}'
        f'</div>'
    )


# ---------------------------------------------------------------------------
# SVG Diagram 1: 4-Wave Operator Dependency Graph
# ---------------------------------------------------------------------------
SVG_DEP_DAG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 350" role="img" aria-label="4-Wave OpenShift AI 3.5 Operator Dependency Graph">
  <defs>
    <marker id="arr-d" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1 L9 5 L0 9 z" fill="#4d4d4f"/>
    </marker>
    <marker id="arr-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1 L9 5 L0 9 z" fill="#ee0000"/>
    </marker>
  </defs>

  <text x="115" y="16" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#666666">WAVE 1 · FOUNDATION</text>
  <text x="345" y="16" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#666666">WAVE 2 · DEPENDENT</text>
  <text x="575" y="16" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#a60000">WAVE 3 · RHOAI CORE</text>
  <text x="805" y="16" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#2e6b24">WAVE 4 · OPERANDS</text>

  <!-- Connectors -->
  <line x1="214" y1="62" x2="246" y2="62" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-r)"/>
  <line x1="214" y1="138" x2="246" y2="138" stroke="#4d4d4f" stroke-width="1.5" marker-end="url(#arr-d)"/>
  <line x1="214" y1="214" x2="246" y2="214" stroke="#0066cc" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#arr-d)"/>
  <line x1="444" y1="78" x2="476" y2="128" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-r)"/>
  <line x1="444" y1="148" x2="476" y2="148" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-r)"/>
  <line x1="444" y1="214" x2="476" y2="168" stroke="#0066cc" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#arr-d)"/>
  <line x1="674" y1="148" x2="706" y2="90" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-r)"/>
  <line x1="674" y1="148" x2="706" y2="165" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-r)"/>
  <line x1="674" y1="148" x2="706" y2="242" stroke="#3e8635" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#arr-d)"/>

  <!-- Wave 1 boxes -->
  <g class="arch-node" data-title="GatewayClass + cert-manager (Wave 1)" data-sub="openshift-default · cert-manager-operator" data-tip="Create GatewayClass/openshift-default BEFORE RHCL so OCP Ingress Operator deploys istiod + Gateway CRDs before Kuadrant starts. cert-manager provides TLS for KServe, RHCL, and Kueue.">
    <rect x="16" y="28" width="198" height="66" rx="6" fill="#ffffff" stroke="#151515" stroke-width="1.5"/>
    <rect x="16" y="28" width="198" height="20" rx="6" fill="#151515"/>
    <text x="115" y="42" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#ffffff">GatewayClass &amp; cert-manager</text>
    <text x="115" y="65" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">openshift-default · v1.21</text>
    <text x="115" y="83" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">Create before RHCL</text>
  </g>

  <g class="arch-node" data-title="LWS + COO + Loki + OTel (Wave 1)" data-sub="Serving &amp; Telemetry Operators" data-tip="LWS (OwnNamespace! stable-v1.0) powers llm-d; COO (stable v1.5.5) powers Perses dashboards; Loki (redhat-operators stable-6.7) + OTel (v0.158) power MaaS usage logging.">
    <rect x="16" y="106" width="198" height="66" rx="6" fill="#ffffff" stroke="#151515" stroke-width="1.5"/>
    <rect x="16" y="106" width="198" height="20" rx="6" fill="#4d4d4f"/>
    <text x="115" y="120" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#ffffff">LWS · COO · Loki · OTel</text>
    <text x="115" y="143" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">Serving &amp; Observability</text>
    <text x="115" y="161" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">LWS=OwnNS · Loki=rh-ops</text>
  </g>

  <g class="arch-node" data-title="Optional Wave 1: NFD, JobSet, Kueue" data-sub="Selectable Operators" data-tip="NFD (OwnNamespace) discovers PCI GPU devices for NVIDIA GPU Operator. JobSet (OwnNamespace) enables RHOAI Trainer v2. Kueue (stable-v1.5) enables GPU quotas. ServiceMesh 3 is optional on OCP 4.22.">
    <rect x="16" y="184" width="198" height="72" rx="6" fill="#ffffff" stroke="#0066cc" stroke-width="1.5" stroke-dasharray="5 3"/>
    <rect x="16" y="184" width="198" height="20" rx="6" fill="#0066cc"/>
    <text x="115" y="198" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#ffffff">Optional: NFD · JobSet · Kueue</text>
    <text x="115" y="221" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">Selectable Operators</text>
    <text x="115" y="241" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">NFD &amp; JobSet = OwnNS</text>
  </g>

  <!-- Wave 2 boxes -->
  <g class="arch-node" data-title="Red Hat Connectivity Link (RHCL 1.5)" data-sub="kuadrant-system · 5 Bundled Controllers" data-tip="Installs RHCL + Authorino + Limitador + DNS + MCP Gateway controllers plus kuadrant-console-plugin. Patch Subscription to 1 CPU / 1Gi RAM to prevent controller liveness OOM.">
    <rect x="248" y="28" width="196" height="80" rx="6" fill="#ffffff" stroke="#ee0000" stroke-width="1.6"/>
    <rect x="248" y="28" width="196" height="20" rx="6" fill="#ee0000"/>
    <text x="346" y="42" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#ffffff">Connectivity Link (RHCL)</text>
    <text x="346" y="65" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">stable-1.5 (v1.5.0)</text>
    <text x="346" y="82" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">Kuadrant + Console Plugin</text>
    <text x="346" y="98" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#a60000">1 CPU / 1Gi limit patch</text>
  </g>

  <g class="arch-node" data-title="ODF CephFS RWX Storage" data-sub="ocs-storagecluster-cephfs" data-tip="ODF StorageCluster provides ocs-storagecluster-cephfs (ReadWriteMany) for shared LLM weights and team workbenches, plus NooBaa S3 for Loki and MLflow.">
    <rect x="248" y="120" width="196" height="56" rx="6" fill="#f7f7f7" stroke="#4d4d4f" stroke-width="1.4"/>
    <text x="346" y="142" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">ODF CephFS RWX</text>
    <text x="346" y="160" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">ocs-storagecluster-cephfs</text>
  </g>

  <g class="arch-node" data-title="NVIDIA GPU Operator (Optional)" data-sub="nvidia-gpu-operator · certified-operators" data-tip="Depends on NFD + NodeFeatureDiscovery CR. Uses OwnNamespace OperatorGroup and privileged PSA labels. v26.7.3 ClusterPolicy requires spec.daemonsets.">
    <rect x="248" y="188" width="196" height="68" rx="6" fill="#ffffff" stroke="#0066cc" stroke-width="1.5" stroke-dasharray="5 3"/>
    <rect x="248" y="188" width="196" height="20" rx="6" fill="#0066cc"/>
    <text x="346" y="202" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#ffffff">Optional: NVIDIA GPU Op</text>
    <text x="346" y="224" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">v26.7 (v26.7.3) · OwnNS</text>
    <text x="346" y="242" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">Depends on NFD · ClusterPolicy</text>
  </g>

  <!-- Wave 3 box -->
  <g class="arch-node" data-title="Red Hat OpenShift AI 3.5.4 (rhods-operator)" data-sub="redhat-ods-operator · AllNamespaces" data-tip="CRITICAL: Channel 'stable' still points to RHOAI 2.25.x! Always pick stable-3.5, stable-3.x, or eus-3.5 for RHOAI 3.5.4 (or beta for 3.6 EA).">
    <rect x="478" y="88" width="196" height="120" rx="6" fill="#151515" stroke="#ee0000" stroke-width="2"/>
    <rect x="478" y="88" width="196" height="24" rx="6" fill="#ee0000"/>
    <text x="576" y="104" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">Red Hat OpenShift AI</text>
    <text x="576" y="134" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="#ffffff">rhods-operator</text>
    <text x="576" y="154" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="#f56e6e">stable-3.5 / eus-3.5 (3.5.4)</text>
    <text x="576" y="174" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#c7c7c7">DSCI + DSC (v2) +</text>
    <text x="576" y="190" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#c7c7c7">OdhDashboardConfig</text>
  </g>

  <!-- Wave 4 boxes -->
  <g class="arch-node" data-title="Serving &amp; Gateway Operands" data-sub="Kuadrant · LWS · KServe · MaaS" data-tip="Reconciles Kuadrant/kuadrant, LeaderWorkerSetOperator/cluster, and DSC components: kserve, aigateway, modelsAsAService, mcplifecycleoperator.">
    <rect x="708" y="42" width="196" height="66" rx="6" fill="#ffffff" stroke="#3e8635" stroke-width="1.5"/>
    <text x="806" y="65" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">MaaS · KServe · MCP</text>
    <text x="806" y="83" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#2e6b24">Kuadrant · LWS · llm-d</text>
    <text x="806" y="99" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">Modules 01, 02, 03</text>
  </g>

  <g class="arch-node" data-title="MLOps, Safety &amp; Dashboard UI" data-sub="MLflow · ModelRegistry · TrustyAI · OGX" data-tip="DSC Managed components: mlflowoperator (3.14), modelregistry (v0.3.10), trustyai (EvalHub v0.3 + NeMo), ogx (v1beta1), workbenches, and 28 OdhDashboardConfig UI flags.">
    <rect x="708" y="128" width="196" height="66" rx="6" fill="#ffffff" stroke="#3e8635" stroke-width="1.5"/>
    <text x="806" y="151" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">Agents · MLflow · Eval</text>
    <text x="806" y="169" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#2e6b24">OGX · TrustyAI · Dashboard</text>
    <text x="806" y="185" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">Modules 04, 05, 06, 07</text>
  </g>

  <g class="arch-node" data-title="Optional GPU &amp; Training Operands" data-sub="NFD · ClusterPolicy · JobSet · Kueue" data-tip="Reconciles NodeFeatureDiscovery, ClusterPolicy/gpu-cluster-policy, JobSetOperator/cluster, and Kueue/cluster when enabled.">
    <rect x="708" y="214" width="196" height="66" rx="6" fill="#ffffff" stroke="#0066cc" stroke-width="1.4" stroke-dasharray="5 3"/>
    <text x="806" y="237" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">GPU · JobSet · Kueue</text>
    <text x="806" y="255" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#0066cc">NFD · ClusterPolicy · L40S</text>
    <text x="806" y="271" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">Optional Accelerators</text>
  </g>

  <!-- Bottom Verify Bar -->
  <g class="arch-node" data-title="Step 07: Direct oc Dependency Verification" data-sub="CSV Succeeded · CRD Established · Operand Ready" data-tip="Direct copy-pasteable oc commands verify every operator CSV, CRD, RHCL controller Deployment, Kuadrant, DSC, OdhDashboardConfig, ConsolePlugin, CephFS RWX, and GPU node.">
    <rect x="16" y="294" width="888" height="44" rx="6" fill="#f2f2f2" stroke="#151515" stroke-width="1.4"/>
    <text x="460" y="314" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Direct oc Dependency Verification Gate (Step 07)</text>
    <text x="460" y="330" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">OCP 4.22 · CSV Succeeded · CRDs · RHCL 5 Controllers · DSCI/DSC Ready · Dashboard Flags · CephFS RWX · nvidia.com/gpu</text>
  </g>
</svg>"""

# ---------------------------------------------------------------------------
# SVG Diagram 2: Idempotent Check-or-Patch Decision Flow (CLI / Console YAML)
# ---------------------------------------------------------------------------
SVG_IDEMPOTENT = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 260" role="img" aria-label="Idempotent Check-or-Patch Decision Flow using direct oc and Console YAML">
  <defs>
    <marker id="arr-i1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1 L9 5 L0 9 z" fill="#4d4d4f"/>
    </marker>
    <marker id="arr-i2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1 L9 5 L0 9 z" fill="#ee0000"/>
    </marker>
  </defs>

  <!-- Connectors -->
  <line x1="206" y1="126" x2="248" y2="126" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-i2)"/>
  <line x1="448" y1="126" x2="490" y2="126" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-i2)"/>
  <line x1="654" y1="98" x2="692" y2="54" stroke="#3e8635" stroke-width="1.6" marker-end="url(#arr-i1)"/>
  <line x1="654" y1="126" x2="692" y2="126" stroke="#f0561d" stroke-width="1.6" marker-end="url(#arr-i1)"/>
  <line x1="654" y1="154" x2="692" y2="200" stroke="#ee0000" stroke-width="1.6" marker-end="url(#arr-i2)"/>

  <!-- Stage 1 -->
  <g class="arch-node" data-title="1. Inspect Existing Subscriptions" data-sub="oc get subscription -A" data-tip="Query all namespaces by spec.name BEFORE creating any OperatorGroup or Subscription so you never duplicate pre-installed operators such as cert-manager or ODF.">
    <rect x="16" y="76" width="190" height="100" rx="6" fill="#ffffff" stroke="#151515" stroke-width="1.6"/>
    <rect x="16" y="76" width="190" height="22" rx="6" fill="#151515"/>
    <text x="111" y="91" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">1 · Check Cluster First</text>
    <text x="111" y="118" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">oc get sub,og,cr -A</text>
    <text x="111" y="138" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">Match by spec.name</text>
    <text x="111" y="156" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#666666">Inspect channel &amp; source</text>
  </g>

  <!-- Stage 2 -->
  <g class="arch-node" data-title="2. Pick Channel &amp; Execution Mode" data-sub="CLI (oc) or Console (+ Import YAML)" data-tip="Select operator channels in Step 02, then either copy the oc command to your terminal or paste the standalone YAML block directly into OpenShift Console (+ Import YAML).">
    <rect x="250" y="76" width="198" height="100" rx="6" fill="#ffffff" stroke="#ee0000" stroke-width="1.6"/>
    <rect x="250" y="76" width="198" height="22" rx="6" fill="#ee0000"/>
    <text x="349" y="91" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">2 · Copy CLI or Import YAML</text>
    <text x="349" y="118" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Direct oc / Console UI</text>
    <text x="349" y="138" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">Zero wrapper scripts</text>
    <text x="349" y="156" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#666666">Self-contained YAML</text>
  </g>

  <!-- Stage 3 -->
  <g class="arch-node" data-title="3. Already Present?" data-sub="Idempotent Decision" data-tip="Avoids destructive overwrites and OLM MultipleOperatorGroup errors by checking before creating.">
    <rect x="492" y="76" width="162" height="100" rx="6" fill="#151515" stroke="#ee0000" stroke-width="1.8"/>
    <text x="573" y="108" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#f56e6e">3 · IDEMPOTENT</text>
    <text x="573" y="130" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12.5" font-weight="700" fill="#ffffff">Exists Already?</text>
    <text x="573" y="152" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#c7c7c7">Skip · Patch · Create</text>
  </g>

  <!-- Outcomes -->
  <g class="arch-node" data-title="Skip: Already Matching" data-sub="No changes applied" data-tip="When Subscription or CR already exists with matching channel/source/config (e.g., pre-installed cert-manager), leave untouched.">
    <rect x="694" y="24" width="210" height="58" rx="6" fill="#edf7e9" stroke="#3e8635" stroke-width="1.5"/>
    <text x="799" y="48" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#2e6b24">[SKIP] Already Compliant</text>
    <text x="799" y="66" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#2e6b24">Leave untouched</text>
  </g>

  <g class="arch-node" data-title="Patch: Update Diff Only" data-sub="oc patch / --server-side" data-tip="When channel, RHCL CPU/RAM limits, Console plugins, or OdhDashboardConfig flags differ, merge-patch only the changed fields.">
    <rect x="694" y="97" width="210" height="58" rx="6" fill="#fef0eb" stroke="#f0561d" stroke-width="1.5"/>
    <text x="799" y="121" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#b83d10">[PATCH] Merge Update Only</text>
    <text x="799" y="139" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#b83d10">oc patch / --server-side</text>
  </g>

  <g class="arch-node" data-title="Create: Install Missing" data-sub="NS + 1 OperatorGroup + Sub" data-tip="Create Namespace, verify zero existing OperatorGroups (using OwnNamespace where required), apply Subscription, and wait for CSV Succeeded.">
    <rect x="694" y="170" width="210" height="58" rx="6" fill="#fcebeb" stroke="#ee0000" stroke-width="1.5"/>
    <text x="799" y="194" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#a60000">[CREATE] Apply YAML</text>
    <text x="799" y="212" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#a60000">oc apply -f - / Console +</text>
  </g>
</svg>"""

# ---------------------------------------------------------------------------
# Pure Direct CLI & Standalone Console-Importable YAML Snippets
# ---------------------------------------------------------------------------
CMD_PREFLIGHT = """# 1. Confirm OpenShift version (>= 4.20 for llm-d; >= 4.22 for MCP Lifecycle Operator)
oc get clusterversion version -o jsonpath='OCP {.status.desired.version} (channel={.spec.channel})\\n'

# 2. Check worker capacity (>= 2 workers with >= 8 vCPU & >= 32 GiB RAM) and GPU nodes
oc get nodes -o custom-columns=NAME:.metadata.name,TYPE:.metadata.labels.node\\.kubernetes\\.io/instance-type,GPU:.status.allocatable.nvidia\\.com/gpu

# 3. Check StorageClasses (RWO default + ODF CephFS RWX for shared model PVCs)
oc get storageclass

# 4. List already-installed Operator Subscriptions across all namespaces (never duplicate!)
oc get subscription -A -o custom-columns=NS:.metadata.namespace,NAME:.metadata.name,PKG:.spec.name,CH:.spec.channel,SRC:.spec.source

# 5. Query live available channels for multi-channel operators directly from OLM
for pkg in rhods-operator rhcl-operator openshift-cert-manager-operator loki-operator kueue-operator; do
  echo "=== $pkg (redhat-operators) ==="
  oc get packagemanifest -n openshift-marketplace -l catalog=redhat-operators \\
    -o jsonpath="{range .items[?(@.metadata.name==\\"$pkg\\")]}default={.status.defaultChannel} | {range .status.channels[*]}{.name}={.currentCSV} {end}{\\n}{end}"
done
echo "=== gpu-operator-certified (certified-operators) ==="
oc get packagemanifest -n openshift-marketplace -l catalog=certified-operators \\
  -o jsonpath='{range .items[?(@.metadata.name=="gpu-operator-certified")]}default={.status.defaultChannel} | {range .status.channels[*]}{.name}={.currentCSV} {end}{"\n"}{end}'"""

YAML_GATEWAYCLASS = """# Import directly via OpenShift Console (+ Import YAML) or: oc apply -f -
# IMPORTANT: Create BEFORE installing RHCL so OCP Ingress Operator deploys istiod + CRDs first.
apiVersion: gateway.networking.k8s.io/v1
kind: GatewayClass
metadata:
  name: openshift-default
spec:
  controllerName: openshift.io/gateway-controller/v1"""

CMD_CHECK_BEFORE_INSTALL = r"""# Check if an operator is already installed anywhere on the cluster; patch channel only if needed
check_or_patch_sub() {
  local PKG="$1" DESIRED_CH="$2" DESIRED_SRC="${3:-redhat-operators}"
  local FOUND
  FOUND=$(oc get subscription -A -o jsonpath="{range .items[?(@.spec.name==\"$PKG\")]}{.metadata.namespace}/{.metadata.name}:{.spec.channel}:{.spec.source}{'\n'}{end}" | head -n1)
  if [ -z "$FOUND" ]; then
    echo "[MISSING] $PKG — apply its Namespace + OperatorGroup + Subscription YAML below."
    return 1
  fi
  local NS="${FOUND%%/*}" REST="${FOUND#*/}"
  local NAME="${REST%%:*}"; REST="${REST#*:}"
  local CH="${REST%%:*}" SRC="${REST#*:}"
  if [ "$CH" = "$DESIRED_CH" ] && [ "$SRC" = "$DESIRED_SRC" ]; then
    echo "[SKIP] $NS/$NAME ($PKG) already present on channel=$CH source=$SRC"
  else
    echo "[PATCH] Updating $NS/$NAME ($PKG) from channel=$CH to channel=$DESIRED_CH"
    oc patch subscription "$NAME" -n "$NS" --type=merge -p "{\"spec\":{\"channel\":\"$DESIRED_CH\",\"source\":\"$DESIRED_SRC\"}}"
  fi
  return 0
}"""

YAML_CERT_MANAGER = """# Skip if `check_or_patch_sub openshift-cert-manager-operator stable-v1` reports [SKIP]
apiVersion: v1
kind: Namespace
metadata:
  name: cert-manager-operator
---
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: openshift-cert-manager-operator
  namespace: cert-manager-operator
spec: {}
---
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: openshift-cert-manager-operator
  namespace: cert-manager-operator
spec:
  channel: stable-v1
  installPlanApproval: Automatic
  name: openshift-cert-manager-operator
  source: redhat-operators
  sourceNamespace: openshift-marketplace"""

YAML_LWS = """# Leader Worker Set Operator (IMPORTANT: OwnNamespace ONLY — must set targetNamespaces!)
apiVersion: v1
kind: Namespace
metadata:
  name: openshift-lws-operator
  labels:
    openshift.io/cluster-monitoring: "true"
---
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: openshift-lws-operator
  namespace: openshift-lws-operator
spec:
  targetNamespaces:
    - openshift-lws-operator
---
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: leader-worker-set
  namespace: openshift-lws-operator
spec:
  channel: stable-v1.0
  installPlanApproval: Automatic
  name: leader-worker-set
  source: redhat-operators
  sourceNamespace: openshift-marketplace"""

YAML_LWS_CR = """# Apply AFTER leader-worker-set CSV reaches Succeeded:
apiVersion: operator.openshift.io/v1
kind: LeaderWorkerSetOperator
metadata:
  name: cluster
spec:
  logLevel: Normal
  managementState: Managed
  operatorLogLevel: Normal"""

YAML_COO_LOKI_OTEL = """# Cluster Observability Operator + Loki Operator (redhat-operators!) + OpenTelemetry Operator
apiVersion: v1
kind: Namespace
metadata:
  name: openshift-cluster-observability-operator
  labels:
    openshift.io/cluster-monitoring: "true"
---
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: openshift-cluster-observability-operator
  namespace: openshift-cluster-observability-operator
spec: {}
---
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: cluster-observability-operator
  namespace: openshift-cluster-observability-operator
spec:
  channel: stable
  installPlanApproval: Automatic
  name: cluster-observability-operator
  source: redhat-operators
  sourceNamespace: openshift-marketplace
---
apiVersion: v1
kind: Namespace
metadata:
  name: openshift-operators-redhat
  labels:
    openshift.io/cluster-monitoring: "true"
---
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: openshift-operators-redhat
  namespace: openshift-operators-redhat
spec: {}
---
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: loki-operator
  namespace: openshift-operators-redhat
spec:
  channel: stable-6.7
  installPlanApproval: Automatic
  name: loki-operator
  source: redhat-operators
  sourceNamespace: openshift-marketplace
---
apiVersion: v1
kind: Namespace
metadata:
  name: openshift-opentelemetry-operator
  labels:
    openshift.io/cluster-monitoring: "true"
---
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: openshift-opentelemetry-operator
  namespace: openshift-opentelemetry-operator
spec: {}
---
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: opentelemetry-product
  namespace: openshift-opentelemetry-operator
spec:
  channel: stable
  installPlanApproval: Automatic
  name: opentelemetry-product
  source: redhat-operators
  sourceNamespace: openshift-marketplace"""

CMD_WAIT_WAVE1 = """# Wait until all Wave 1 CSVs reach Succeeded (run before Wave 2)
for ns in cert-manager-operator openshift-lws-operator openshift-cluster-observability-operator openshift-operators-redhat openshift-opentelemetry-operator; do
  echo "=== $ns ==="
  oc get csv -n "$ns" -o custom-columns=CSV:.metadata.name,PHASE:.status.phase
done
# Verify GatewayClass/openshift-default is Accepted=True (istiod deployed)
oc get gatewayclass openshift-default -o jsonpath='Accepted={.status.conditions[?(@.type=="Accepted")].status} ({.status.conditions[?(@.type=="ControllerInstalled")].message})\n'"""

YAML_RHCL = """# Red Hat Connectivity Link 1.5 (includes 1 CPU / 1Gi RAM fix preventing liveness OOM restarts)
apiVersion: v1
kind: Namespace
metadata:
  name: kuadrant-system
---
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: kuadrant-operatorgroup
  namespace: kuadrant-system
spec: {}
---
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: rhcl-operator
  namespace: kuadrant-system
spec:
  channel: stable-1.5
  installPlanApproval: Automatic
  name: rhcl-operator
  source: redhat-operators
  sourceNamespace: openshift-marketplace
  config:
    resources:
      requests:
        cpu: 250m
        memory: 256Mi
      limits:
        cpu: "1"
        memory: 1Gi"""

YAML_KUADRANT_CR = """# Apply AFTER rhcl-operator CSV reaches Succeeded (observability.enable=true creates Limitador PodMonitor):
apiVersion: kuadrant.io/v1beta1
kind: Kuadrant
metadata:
  name: kuadrant
  namespace: kuadrant-system
spec:
  observability:
    enable: true"""

CMD_RHCL_VERIFY_PLUGIN = """# 1. If RHCL already existed, ensure its 1 CPU / 1Gi RAM limit patch is present:
oc patch subscription rhcl-operator -n kuadrant-system --type=merge -p '{
  "spec":{"config":{"resources":{"requests":{"cpu":"250m","memory":"256Mi"},"limits":{"cpu":"1","memory":"1Gi"}}}}
}'

# 2. If Kuadrant reports MissingDependency (started before GatewayClass created Istio CRDs), restart controller:
if [ "$(oc get kuadrant kuadrant -n kuadrant-system -o jsonpath='{.status.conditions[?(@.type=="Ready")].reason}')" = "MissingDependency" ]; then
  oc rollout restart deployment/kuadrant-operator-controller-manager -n kuadrant-system
fi
oc wait kuadrant/kuadrant -n kuadrant-system --for=condition=Ready=true --timeout=300s

# 3. Enable Authorino inbound/outbound TLS (required by MaaS 3.5+ before maas-api starts)
oc annotate service authorino-authorino-authorization -n kuadrant-system \
  service.beta.openshift.io/serving-cert-secret-name=authorino-server-cert --overwrite
oc patch authorino authorino -n kuadrant-system --type=merge -p '{
  "spec":{
    "listener":{"tls":{"enabled":true,"certSecretRef":{"name":"authorino-server-cert"}}},
    "volumes":{"items":[{"name":"openshift-service-ca","mountPath":"/etc/ssl/certs/openshift-service-ca","configMaps":["openshift-service-ca.crt"],"items":[{"key":"service-ca.crt","path":"service-ca-bundle.crt"}]}]}
  }
}'
oc -n kuadrant-system set env deployment/authorino SSL_CERT_DIR=/etc/pki/tls/certs:/etc/ssl/certs/openshift-service-ca

# 4. Enable the RHCL Console Plugin (idempotent check-then-append; never removes existing plugins)
oc get console.operator.openshift.io cluster -o jsonpath='{.spec.plugins[*]}' | grep -qw kuadrant-console-plugin || \\
  oc patch console.operator.openshift.io cluster --type=json -p '[{"op":"add","path":"/spec/plugins/-","value":"kuadrant-console-plugin"}]'"""

YAML_NFD = """# OPTIONAL: Node Feature Discovery (OwnNamespace! Required prerequisite before NVIDIA GPU Operator)
apiVersion: v1
kind: Namespace
metadata:
  name: openshift-nfd
  labels:
    openshift.io/cluster-monitoring: "true"
---
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: openshift-nfd
  namespace: openshift-nfd
spec:
  targetNamespaces:
    - openshift-nfd
---
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: nfd
  namespace: openshift-nfd
spec:
  channel: stable
  installPlanApproval: Automatic
  name: nfd
  source: redhat-operators
  sourceNamespace: openshift-marketplace"""

YAML_NFD_CR = """# Apply AFTER nfd CSV reaches Succeeded:
apiVersion: nfd.openshift.io/v1
kind: NodeFeatureDiscovery
metadata:
  name: nfd-instance
  namespace: openshift-nfd
spec:
  operand:
    servicePort: 12000
  workerConfig:
    configData: |
      sources:
        pci:
          deviceClassWhitelist:
            - "0200"
            - "03"
            - "12"
          deviceLabelFields:
            - vendor"""

YAML_NVIDIA_GPU = """# OPTIONAL: NVIDIA GPU Operator (certified-operators; OwnNamespace + privileged PSA; depends on NFD)
apiVersion: v1
kind: Namespace
metadata:
  name: nvidia-gpu-operator
  labels:
    openshift.io/cluster-monitoring: "true"
    pod-security.kubernetes.io/enforce: privileged
    pod-security.kubernetes.io/audit: privileged
    pod-security.kubernetes.io/warn: privileged
---
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: nvidia-gpu-operator-group
  namespace: nvidia-gpu-operator
spec:
  targetNamespaces:
    - nvidia-gpu-operator
---
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: gpu-operator-certified
  namespace: nvidia-gpu-operator
spec:
  channel: v26.7
  installPlanApproval: Automatic
  name: gpu-operator-certified
  source: certified-operators
  sourceNamespace: openshift-marketplace"""

YAML_CLUSTERPOLICY = """# Apply AFTER gpu-operator-certified CSV reaches Succeeded (v26.7.3 requires spec.daemonsets!)
apiVersion: nvidia.com/v1
kind: ClusterPolicy
metadata:
  name: gpu-cluster-policy
spec:
  operator:
    defaultRuntime: crio
    use_ocp_driver_toolkit: true
  cdi:
    enabled: true
    nriPluginEnabled: false
  daemonsets:
    updateStrategy: RollingUpdate
    rollingUpdate:
      maxUnavailable: "1"
  driver:
    enabled: true
    useNvidiaDriverCRD: false
    kernelModuleType: auto
    upgradePolicy:
      autoUpgrade: true
      maxParallelUpgrades: 1
      maxUnavailable: 25%
      drain:
        enable: false
        force: false
        deleteEmptyDir: false
        timeoutSeconds: 300
      podDeletion:
        force: false
        deleteEmptyDir: false
        timeoutSeconds: 300
      waitForCompletion:
        timeoutSeconds: 0
  toolkit:
    enabled: true
  devicePlugin:
    enabled: true
  dcgm:
    enabled: true
  dcgmExporter:
    enabled: true
    serviceMonitor:
      enabled: true
  gfd:
    enabled: true
  migManager:
    enabled: true
  mig:
    strategy: single
  nodeStatusExporter:
    enabled: true
  validator:
    plugin:
      env: []"""

YAML_JOBSET = """# OPTIONAL: JobSet Operator (OwnNamespace! Required only if enabling RHOAI Trainer v2)
apiVersion: v1
kind: Namespace
metadata:
  name: openshift-jobset-operator
  labels:
    openshift.io/cluster-monitoring: "true"
---
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: openshift-jobset-operator
  namespace: openshift-jobset-operator
spec:
  targetNamespaces:
    - openshift-jobset-operator
---
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: job-set
  namespace: openshift-jobset-operator
spec:
  channel: stable-v1.0
  installPlanApproval: Automatic
  name: job-set
  source: redhat-operators
  sourceNamespace: openshift-marketplace"""

YAML_JOBSET_CR = """# Apply AFTER job-set CSV reaches Succeeded:
apiVersion: operator.openshift.io/v1
kind: JobSetOperator
metadata:
  name: cluster
spec:
  logLevel: Normal
  managementState: Managed
  operatorLogLevel: Normal"""

YAML_KUEUE = """# OPTIONAL: Red Hat build of Kueue (GPU quotas & fair sharing; check RHOAIENG-87625 before Trainer v2)
apiVersion: v1
kind: Namespace
metadata:
  name: openshift-kueue-operator
  labels:
    openshift.io/cluster-monitoring: "true"
---
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: openshift-kueue-operator
  namespace: openshift-kueue-operator
spec: {}
---
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: kueue-operator
  namespace: openshift-kueue-operator
spec:
  channel: stable-v1.5
  installPlanApproval: Automatic
  name: kueue-operator
  source: redhat-operators
  sourceNamespace: openshift-marketplace"""

YAML_RHOAI_SUB = """# Red Hat OpenShift AI 3.6.0 GA (WARNING: 'stable' still tracks 2.25.x! Use stable-3.6 / stable-3.5 / stable-3.x / eus-3.5)
apiVersion: v1
kind: Namespace
metadata:
  name: redhat-ods-operator
---
apiVersion: operators.coreos.com/v1
kind: OperatorGroup
metadata:
  name: rhods-operator
  namespace: redhat-ods-operator
spec: {}
---
apiVersion: operators.coreos.com/v1alpha1
kind: Subscription
metadata:
  name: rhods-operator
  namespace: redhat-ods-operator
spec:
  channel: stable-3.6
  installPlanApproval: Automatic
  name: rhods-operator
  source: redhat-operators
  sourceNamespace: openshift-marketplace"""

YAML_DSCI_DSC = """# RHOAI 3.6+ DataScienceCluster v3 API (storage version; v2 deprecated, v1 retired!)
# Apply AFTER rhods-operator CSV reaches Succeeded (use oc apply --server-side --force-conflicts -f -)
# Breaking changes vs DSC v2 (RHOAI 3.5):
#   dashboard.managementState -> dashboard.standard.managementState (+ dashboard.maasPortal)
#   modelregistry             -> aiHub (instancesNamespace)
#   feastoperator             -> data.featureStore + data.dataRegistry
#   trainingoperator, llamastackoperator, kserve.wva -> REMOVED in v3
apiVersion: dscinitialization.opendatahub.io/v2
kind: DSCInitialization
metadata:
  name: default-dsci
spec:
  applicationsNamespace: redhat-ods-applications
  monitoring:
    managementState: Managed
    namespace: redhat-ods-monitoring
    metrics:
      replicas: 1
      storage:
        size: 10Gi
        retention: 30d
  trustedCABundle:
    managementState: Managed
---
apiVersion: datasciencecluster.opendatahub.io/v3
kind: DataScienceCluster
metadata:
  name: default-dsc
spec:
  components:
    aiHub:
      managementState: Managed
      instancesNamespace: rhoai-model-registries
    aigateway:
      managementState: Managed
      modelsAsAService:
        managementState: Managed
    aipipelines:
      managementState: Managed
    dashboard:
      standard:
        managementState: Managed
      maasPortal:
        managementState: Removed
    data:
      featureStore:
        managementState: Removed
      dataRegistry:
        managementState: Removed
    kserve:
      managementState: Managed
      nim:
        managementState: Managed
      rawDeploymentServiceConfig: Headless
    kueue:
      autoCreateQueues: false
      managementState: Removed
    mcplifecycleoperator:
      managementState: Managed
    mlflowoperator:
      managementState: Managed
    ogx:
      managementState: Managed
    ray:
      managementState: Managed
    sparkoperator:
      managementState: Removed
    trainer:
      managementState: Removed
    trustyai:
      managementState: Managed
      eval:
        lmeval:
          permitCodeExecution: deny
          permitOnline: deny
    workbenches:
      managementState: Managed
      workbenchNamespace: rhods-notebooks
      workbenchesV2:
        managementState: Removed"""

CMD_RHAI_CLI_UPGRADE = """# Mandatory pre-upgrade check BEFORE upgrading an existing RHOAI 3.5 cluster to 3.6:
# Detects v1 DSC storage versions, active trainingoperator, and removed kserve.wva!
podman run --rm -it --entrypoint /bin/bash registry.redhat.io/rhoai/rhai-cli-rhel9:v3.6

# Inside the rhai-cli container:
export KUBECONFIG=/tmp/.kubeconfig
oc login --token="<cluster-admin-token>" --server="<api-server-url>"
/opt/rhai-cli/bin/rhai-cli lint --target-version 3.6.0
# If platform.dsc.storage-version flags v1 in storedVersions, run:
# /opt/rhai-cli/bin/rhai-cli migrate run --migration dsc.storage-version.migrate --target-version 3.6.0"""

YAML_DASHBOARD_CONFIG = """# RHOAI 3.6 Dashboard UI Features (apply AFTER DataScienceCluster creates odh-dashboard-config)
# Note: Connection verification (formerly connectionTest) is now GA and always enabled in 3.6.
apiVersion: opendatahub.io/v1alpha
kind: OdhDashboardConfig
metadata:
  name: odh-dashboard-config
  namespace: redhat-ods-applications
spec:
  dashboardConfig:
    observabilityDashboard: true
    externalVectorStores: true
    vLLMDeploymentOnMaaS: true
    llmdTemplates: true
    llmGatewayField: true
    aiAssetCustomEndpoints: true
    disableLMEval: false
    promptManagement: true
    autorag: true
    deploymentWizardYAMLViewer: true
    genAiTracing: true
    agentConfigManagement: true
    genAiAgentDeployment: true
    projectRBAC: true
    agentsCatalog: true
    toolCalling: true
    agentOps: true
    genAiStudio: true
    automl: true
    trainingJobs: true
    externalModels: true
    gpuaas: true
    maasAuthPolicies: true
    mcpRegistry: true
    globalProjectPrompts: true
    roleManagement: true
    modelAsService: true
    guardrails: true
    mcpCatalog: true
    workbenchesV2: false
    featureStoreAdmin: false
    disableTracking: false
  genAiStudioConfig:
    aiAssetCustomEndpoints:
      clusterDomains: []
      externalProviders: true"""

YAML_MAAS_PREREQS = """# Apply for MaaS Governance UI: User Workload Monitoring + PoC PostgreSQL 16 + maas-db-config Secret
# For production, replace PostgreSQL with your external HA PostgreSQL 14+ instance (sslmode=verify-full).
apiVersion: v1
kind: ConfigMap
metadata:
  name: cluster-monitoring-config
  namespace: openshift-monitoring
data:
  config.yaml: |
    enableUserWorkload: true
---
apiVersion: v1
kind: Namespace
metadata:
  name: maas-postgres
  labels:
    app.kubernetes.io/part-of: models-as-a-service
---
apiVersion: v1
kind: Secret
metadata:
  name: maas-postgresql-credentials
  namespace: maas-postgres
type: Opaque
stringData:
  database-user: maas
  database-password: CHANGEME-maas-poc-password
  database-name: maasdb
  database-admin-password: CHANGEME-maas-admin-password
---
apiVersion: v1
kind: Secret
metadata:
  name: maas-db-config
  namespace: redhat-ai-gateway-infra
  labels:
    app.kubernetes.io/part-of: models-as-a-service
type: Opaque
stringData:
  DB_CONNECTION_URL: postgresql://maas:CHANGEME-maas-poc-password@maas-postgresql.maas-postgres.svc.cluster.local:5432/maasdb?sslmode=disable
---
apiVersion: v1
kind: Service
metadata:
  name: maas-postgresql
  namespace: maas-postgres
  labels:
    app.kubernetes.io/name: maas-postgresql
spec:
  clusterIP: None
  selector:
    app.kubernetes.io/name: maas-postgresql
  ports:
    - name: postgresql
      port: 5432
      targetPort: 5432
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: maas-postgresql
  namespace: maas-postgres
  labels:
    app.kubernetes.io/name: maas-postgresql
spec:
  serviceName: maas-postgresql
  replicas: 1
  selector:
    matchLabels:
      app.kubernetes.io/name: maas-postgresql
  template:
    metadata:
      labels:
        app.kubernetes.io/name: maas-postgresql
    spec:
      containers:
        - name: postgresql
          image: registry.redhat.io/rhel9/postgresql-16:latest
          imagePullPolicy: IfNotPresent
          ports:
            - name: postgresql
              containerPort: 5432
          env:
            - name: POSTGRESQL_USER
              valueFrom:
                secretKeyRef:
                  name: maas-postgresql-credentials
                  key: database-user
            - name: POSTGRESQL_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: maas-postgresql-credentials
                  key: database-password
            - name: POSTGRESQL_DATABASE
              valueFrom:
                secretKeyRef:
                  name: maas-postgresql-credentials
                  key: database-name
            - name: POSTGRESQL_ADMIN_PASSWORD
              valueFrom:
                secretKeyRef:
                  name: maas-postgresql-credentials
                  key: database-admin-password
            - name: POSTGRESQL_MAX_CONNECTIONS
              value: "200"
          readinessProbe:
            exec:
              command: ["/usr/libexec/check-container"]
            initialDelaySeconds: 10
            timeoutSeconds: 5
            periodSeconds: 10
          livenessProbe:
            exec:
              command: ["/usr/libexec/check-container", "--live"]
            initialDelaySeconds: 60
            timeoutSeconds: 10
            periodSeconds: 20
          resources:
            requests:
              cpu: 200m
              memory: 512Mi
            limits:
              cpu: "2"
              memory: 2Gi
          volumeMounts:
            - name: data
              mountPath: /var/lib/pgsql/data
  volumeClaimTemplates:
    - metadata:
        name: data
      spec:
        accessModes: ["ReadWriteOnce"]
        resources:
          requests:
            storage: 10Gi"""

CMD_VERIFY_DIRECT = """# 1. Verify all Operator CSVs are Succeeded
oc get csv -A -o custom-columns=NS:.metadata.namespace,CSV:.metadata.name,PHASE:.status.phase \\
  | grep -E '(cert-manager|leader-worker-set|cluster-observability|loki-operator|opentelemetry|rhcl-operator|rhods-operator|nfd|gpu-operator|jobset|kueue)'

# 2. Verify RHCL 1.5 bundled controllers, Kuadrant CR, GatewayClass & ConsolePlugin
oc get deploy -n kuadrant-system
oc get kuadrant kuadrant -n kuadrant-system -o jsonpath='Kuadrant Ready={.status.conditions[?(@.type=="Ready")].status}\\n'
oc get gatewayclass openshift-default -o jsonpath='GatewayClass Accepted={.status.conditions[?(@.type=="Accepted")].status}\\n'
oc get console.operator.openshift.io cluster -o jsonpath='Console plugins={.spec.plugins[*]}\\n'

# 3. Verify LWS, optional JobSet, NFD & NVIDIA GPU ClusterPolicy
oc get leaderworkersetoperator cluster -o jsonpath='LWS Available={.status.conditions[?(@.type=="Available")].status}\\n'
oc get jobsetoperator cluster -o jsonpath='JobSet Available={.status.conditions[?(@.type=="Available")].status}\\n' 2>/dev/null || true
oc get nodefeaturediscovery nfd-instance -n openshift-nfd -o jsonpath='NFD Available={.status.conditions[?(@.type=="Available")].status}\\n' 2>/dev/null || true
oc get clusterpolicy gpu-cluster-policy -o jsonpath='ClusterPolicy state={.status.state}\\n' 2>/dev/null || true

# 4. Verify RHOAI DSCI, DSC & OdhDashboardConfig UI features
oc get dscinitialization default-dsci -o jsonpath='DSCI phase={.status.phase}\\n'
oc get datasciencecluster default-dsc -o jsonpath='DSC phase={.status.phase}\\n'
oc get odhdashboardconfig odh-dashboard-config -n redhat-ods-applications \\
  -o jsonpath='UI genAiStudio={.spec.dashboardConfig.genAiStudio} MaaS={.spec.dashboardConfig.modelAsService} MCP={.spec.dashboardConfig.mcpCatalog} Guardrails={.spec.dashboardConfig.guardrails}\\n'

# 5. Verify CephFS RWX StorageClass & allocatable GPU nodes
oc get storageclass ocs-storagecluster-cephfs
oc get nodes -l nvidia.com/gpu.present=true -o custom-columns=NODE:.metadata.name,TYPE:.metadata.labels.node\\.kubernetes\\.io/instance-type,GPU:.status.allocatable.nvidia\\.com/gpu"""

# ---------------------------------------------------------------------------
# Interactive Channel Selector Widget (Generates Pure Direct oc Commands!)
# ---------------------------------------------------------------------------
WIDGET_HTML = """
<div style="background:var(--bg);border:1px solid var(--line);border-left:4px solid var(--red);border-radius:8px;padding:16px 18px;margin:12px 0 16px" id="opPicker">
  <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;margin-bottom:12px">
    <strong style="font:700 14px var(--font-display);color:var(--ink)">Interactive Operator Channel Selector (Direct oc Commands)</strong>
    <span class="chip d">OCP 4.22 Live Catalog Channels</span>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px;margin-bottom:12px">
    <label style="display:flex;flex-direction:column;gap:4px;font:600 12px var(--font-display);color:var(--muted)">
      RHOAI Channel (rhods-operator)
      <select id="selRhoai" style="padding:6px 8px;border:1px solid var(--line-strong);border-radius:5px;background:var(--surface);color:var(--ink);font:500 12.5px var(--font-mono)">
        <option value="stable-3.6" selected>stable-3.6 (3.6.0 GA · Recommended)</option>
        <option value="stable-3.x">stable-3.x (Rolling 3.x)</option>
        <option value="stable-3.5">stable-3.5 (3.5.6 · Previous)</option>
        <option value="eus-3.5">eus-3.5 (18-mo EUS)</option>
      </select>
    </label>
    <label style="display:flex;flex-direction:column;gap:4px;font:600 12px var(--font-display);color:var(--muted)">
      Connectivity Link (rhcl-operator)
      <select id="selRhcl" style="padding:6px 8px;border:1px solid var(--line-strong);border-radius:5px;background:var(--surface);color:var(--ink);font:500 12.5px var(--font-mono)">
        <option value="stable-1.5" selected>stable-1.5 (v1.5.1+ · Required for 3.6)</option>
        <option value="stable-1.4">stable-1.4 (v1.4.4)</option>
      </select>
    </label>
    <label style="display:flex;flex-direction:column;gap:4px;font:600 12px var(--font-display);color:var(--muted)">
      Loki Operator (redhat-operators)
      <select id="selLoki" style="padding:6px 8px;border:1px solid var(--line-strong);border-radius:5px;background:var(--surface);color:var(--ink);font:500 12.5px var(--font-mono)">
        <option value="stable-6.7" selected>stable-6.7 (v6.7.0)</option>
        <option value="stable-6.6">stable-6.6 (v6.6.2)</option>
        <option value="stable-6.5">stable-6.5 (v6.5.4)</option>
      </select>
    </label>
    <label style="display:flex;flex-direction:column;gap:4px;font:600 12px var(--font-display);color:var(--muted)">
      cert-manager Channel
      <select id="selCert" style="padding:6px 8px;border:1px solid var(--line-strong);border-radius:5px;background:var(--surface);color:var(--ink);font:500 12.5px var(--font-mono)">
        <option value="stable-v1" selected>stable-v1 (v1.21.0)</option>
        <option value="stable-v1.21">stable-v1.21 (v1.21.0)</option>
        <option value="stable-v1.20">stable-v1.20 (v1.20.1)</option>
        <option value="stable-v1.19">stable-v1.19 (v1.19.2)</option>
      </select>
    </label>
    <label style="display:flex;flex-direction:column;gap:4px;font:600 12px var(--font-display);color:var(--muted)">
      NVIDIA GPU Operator (if enabled)
      <select id="selGpu" style="padding:6px 8px;border:1px solid var(--line-strong);border-radius:5px;background:var(--surface);color:var(--ink);font:500 12.5px var(--font-mono)">
        <option value="v26.7" selected>v26.7 (v26.7.3 · Default)</option>
        <option value="v26.3">v26.3 (v26.3.3)</option>
        <option value="v25.10">v25.10 (v25.10.1)</option>
        <option value="v25.3">v25.3 (v25.3.4)</option>
        <option value="stable">stable (v26.7.3)</option>
      </select>
    </label>
    <label style="display:flex;flex-direction:column;gap:4px;font:600 12px var(--font-display);color:var(--muted)">
      InstallPlan Approval
      <select id="selAppr" style="padding:6px 8px;border:1px solid var(--line-strong);border-radius:5px;background:var(--surface);color:var(--ink);font:500 12.5px var(--font-mono)">
        <option value="Automatic" selected>Automatic (PoC default)</option>
        <option value="Manual">Manual (strict prod gate)</option>
      </select>
    </label>
  </div>
  <div style="display:flex;flex-wrap:wrap;gap:12px;align-items:center;padding:8px 0 12px;border-top:1px solid var(--line);font:600 12.5px var(--font-display)">
    <span style="color:var(--muted)">Optional Operators:</span>
    <label style="cursor:pointer"><input type="checkbox" id="optNfd" checked> NFD</label>
    <label style="cursor:pointer"><input type="checkbox" id="optGpu" checked> NVIDIA GPU (auto-enables NFD)</label>
    <label style="cursor:pointer"><input type="checkbox" id="optJobset" checked> JobSet</label>
    <label style="cursor:pointer"><input type="checkbox" id="optKueue"> Kueue (RHBoK)</label>
  </div>
  <div class="code lang-bash" style="margin:0">
    <div class="code-head">
      <span class="s-left"><span class="lang-badge bash">BASH / OC</span><span class="code-label">Direct shell exports for Steps 03–06 (paste into terminal)</span></span>
      <button type="button" class="copy-btn" id="copyPickerBtn">Copy</button>
    </div>
    <pre><code id="pickerOut" class="lang-bash"></code></pre>
  </div>
</div>
<script>
(function(){
  var ids=['selRhoai','selRhcl','selLoki','selCert','selGpu','selAppr','optNfd','optGpu','optJobset','optKueue'];
  var out=document.getElementById('pickerOut');
  if(!out) return;
  function render(){
    var gpu=document.getElementById('optGpu').checked;
    var nfdEl=document.getElementById('optNfd');
    if(gpu && !nfdEl.checked) nfdEl.checked=true;
    var lines=[
      '# Export your chosen channels & approval mode before running Steps 03–06:',
      'export RHOAI_CHANNEL="' + document.getElementById('selRhoai').value + '"',
      'export RHCL_CHANNEL="' + document.getElementById('selRhcl').value + '"',
      'export LOKI_CHANNEL="' + document.getElementById('selLoki').value + '"',
      'export CERT_MANAGER_CHANNEL="' + document.getElementById('selCert').value + '"',
      'export NVIDIA_GPU_CHANNEL="' + document.getElementById('selGpu').value + '"',
      'export INSTALL_PLAN_APPROVAL="' + document.getElementById('selAppr').value + '"',
      '# Selected optional steps: ' + [
        nfdEl.checked ? 'NFD' : null,
        gpu ? 'NVIDIA-GPU' : null,
        document.getElementById('optJobset').checked ? 'JobSet' : null,
        document.getElementById('optKueue').checked ? 'Kueue' : null
      ].filter(Boolean).join(', ')
    ];
    var raw=lines.join('\\n');
    if(window.rhHighlightBash){ out.innerHTML=window.rhHighlightBash(raw); } else { out.textContent=raw; }
  }
  ids.forEach(function(id){
    var el=document.getElementById(id);
    if(el) el.addEventListener('change', render);
  });
  var btn=document.getElementById('copyPickerBtn');
  if(btn) btn.addEventListener('click', function(){
    navigator.clipboard.writeText(out.textContent).then(function(){
      btn.textContent='Copied'; setTimeout(function(){ btn.textContent='Copy'; }, 1400);
    });
  });
  render();
  window.addEventListener('DOMContentLoaded', render);
})();
</script>
"""

LIVE_LOG_HTML = """<p><strong>Executed live on fresh OpenShift <code>4.22.22</code> (2026-12-07):</strong></p>
<pre><code>OCP 4.22.22 | RWO=gp3-csi | RWX=ocs-storagecluster-cephfs
[SKIP] cert-manager-operator.v1.21.0 (pre-installed — untouched)
[PASS] leader-worker-set.v1.0.1 · cluster-observability-operator.v1.5.5 · loki-operator.v6.7.0
[PASS] opentelemetry-operator.v0.158.0 · rhcl-operator.v1.5.0 · rhods-operator.3.5.4
[PASS] nfd.4.22.0 · gpu-operator-certified.v26.7.3 · jobset-operator.v1.0.1
[PASS] RHCL 5 controllers ready · Kuadrant Ready=True · kuadrant-console-plugin enabled
[PASS] GatewayClass/openshift-default Accepted=True · LWS Available=True · JobSet Available=True
[PASS] DSCI Ready · DSC Ready · OdhDashboardConfig (28 UI flags + externalProviders=true) applied
[PASS] ClusterPolicy state=ready on GPU node ip-10-0-14-48 (g6e.2xlarge L40S 48GB)</code></pre>
<p><strong>Real-world catches verified &amp; baked into every YAML above:</strong> (1) Create <code>GatewayClass/openshift-default</code> BEFORE RHCL to prevent <code>Kuadrant</code> <code>MissingDependency</code>; (2) <code>leader-worker-set</code>, <code>job-set</code>, <code>nfd</code>, and <code>gpu-operator-certified</code> require <code>OwnNamespace</code> OperatorGroups; (3) <code>loki-operator</code> must pin <code>source: redhat-operators</code>; (4) <code>rhods-operator</code> channel <code>stable</code> is still 2.25.x — use <code>stable-3.5</code>; (5) NVIDIA GPU Operator <code>v26.7.3</code> requires <code>ClusterPolicy.spec.daemonsets</code>.</p>"""


def build_sections() -> str:
    parts: list[str] = []

    parts.append(
        '<section id="arch">'
        + sec_head("__ICO_STD_ARCHITECT__", "Architecture &amp; Dependencies", "Operator Waves &amp; Idempotent CLI / YAML Flow")
        + '<p class="lede">Direct <code>oc</code> commands and Console-importable YAML. Prefer GitOps? Use <a href="gitops-kustomize-runbook.html"><strong>Guide G0 (GitOps)</strong></a>.</p>'
        + pt.arch_diagram(
            "Diagram 01 · 4-Wave Operator Dependency Graph (OCP 4.22 / RHOAI 3.5.4)",
            SVG_DEP_DAG,
            "4-Wave Operator Dependency Graph",
            "Required + Optional Operators",
            "Hover or click any wave box to see exact channels, InstallModes, and hard dependencies.",
        )
        + pt.arch_diagram(
            "Diagram 02 · Idempotent Check-or-Patch Flow (Direct oc or Console + Import YAML)",
            SVG_IDEMPOTENT,
            "Idempotent Check-or-Patch Flow",
            "Zero Wrapper Scripts",
            "Always check existing Subscriptions and OperatorGroups first — skip compliant installs or merge-patch only diffs.",
        )
        + '</section>'
    )

    parts.append(phase_band("Phase 1 · Discovery &amp; Channel Selection", "Pre-Flight Checks &amp; Operator Version Selection", "~5 min"))

    parts.append(
        '<section id="step1" data-step="s1">'
        + sec_head("__ICO_STD_CHECKLIST__", "Step 01 · Pre-Flight", "Verify Cluster Floor, Existing Subscriptions &amp; Live OLM Channels", "s1")
        + '<p class="lede">Check cluster version, existing subscriptions, RWX storage, and OLM channels.</p>'
        + pt.fold_code("Direct oc pre-flight &amp; live OLM PackageManifest channel discovery", CMD_PREFLIGHT, "Bash / oc")
        + pt.fold_note(
            "OCP 4.21–4.22 OLMv1 Console Redirect Advisory",
            "<p>On OpenShift 4.21+, OperatorHub may redirect NFD and NVIDIA GPU Operator installs to a <code>ClusterExtensions</code> page. Importing the OLMv0 YAML manifests below (via <code>oc apply -f -</code> or Console <strong>+ Import YAML</strong>) bypasses this redirect cleanly.</p>",
            kind="warn",
            hint="KB / RHOAI 3.5 note",
        )
        + '</section>'
    )

    parts.append(
        '<section id="step2" data-step="s2">'
        + sec_head("__ICO_STD_CONTROL_PANEL__", "Step 02 · Version Selection", "Select Operator Channels &amp; Check Existing Installs", "s2")
        + '<p class="lede">Pick channels and copy the check-or-patch helper to avoid duplicate installs.</p>'
        + WIDGET_HTML
        + pt.fold_code("Inline oc check-before-install / patch-channel helper (copy to shell)", CMD_CHECK_BEFORE_INSTALL, "Bash / oc")
        + pt.fold_note(
            "OCP 4.22 Verified Channel &amp; InstallMode Reference Matrix",
            """<table class="tbl">
              <thead><tr><th>Package</th><th>Catalog</th><th>InstallMode</th><th>Recommended</th><th>Other Channels</th><th>Scope</th></tr></thead>
              <tbody>
                <tr><td><code>openshift-cert-manager-operator</code></td><td><code>redhat-operators</code></td><td>AllNamespaces</td><td><code>stable-v1</code> (v1.21.0)</td><td><code>stable-v1.21/1.20/1.19</code></td><td><span class="chip v">Required</span></td></tr>
                <tr><td><code>leader-worker-set</code></td><td><code>redhat-operators</code></td><td><strong>OwnNamespace</strong></td><td><code>stable-v1.0</code> (v1.0.1)</td><td>—</td><td><span class="chip v">Required</span></td></tr>
                <tr><td><code>cluster-observability-operator</code></td><td><code>redhat-operators</code></td><td>AllNamespaces</td><td><code>stable</code> (v1.5.5)</td><td><code>fast</code></td><td><span class="chip v">Required</span></td></tr>
                <tr><td><code>loki-operator</code></td><td><strong><code>redhat-operators</code></strong></td><td>AllNamespaces</td><td><code>stable-6.7</code> (v6.7.0)</td><td><code>stable-6.6</code>, <code>stable-6.5</code></td><td><span class="chip v">Required</span></td></tr>
                <tr><td><code>opentelemetry-product</code></td><td><code>redhat-operators</code></td><td>AllNamespaces</td><td><code>stable</code> (v0.158.0)</td><td>—</td><td><span class="chip v">Required</span></td></tr>
                <tr><td><code>rhcl-operator</code></td><td><code>redhat-operators</code></td><td>AllNamespaces</td><td><code>stable-1.5</code> (<strong>v1.5.1+</strong>)</td><td><code>stable-1.4</code> (v1.4.4)</td><td><span class="chip v">Required</span></td></tr>
                <tr><td><code>rhods-operator</code></td><td><code>redhat-operators</code></td><td>AllNamespaces</td><td><code>stable-3.6</code> (<strong>3.6.0 GA</strong>)</td><td><code>stable-3.x</code>, <code>stable-3.5</code>, <code>eus-3.5</code></td><td><span class="chip v">Required</span></td></tr>
                <tr><td><code>nfd</code></td><td><code>redhat-operators</code></td><td><strong>OwnNamespace</strong></td><td><code>stable</code> (4.22.0)</td><td>—</td><td><span class="chip d">Optional (GPU)</span></td></tr>
                <tr><td><code>gpu-operator-certified</code></td><td><code>certified-operators</code></td><td><strong>OwnNamespace</strong></td><td><code>v26.7</code> (v26.7.3)</td><td><code>v26.3</code>, <code>v25.10</code>, <code>v25.3</code></td><td><span class="chip d">Optional (GPU)</span></td></tr>
                <tr><td><code>job-set</code></td><td><code>redhat-operators</code></td><td><strong>OwnNamespace</strong></td><td><code>stable-v1.0</code> (v1.0.1)</td><td>—</td><td><span class="chip d">Optional (Trainer)</span></td></tr>
                <tr><td><code>kueue-operator</code></td><td><code>redhat-operators</code></td><td>AllNamespaces</td><td><code>stable-v1.5</code> (v1.5.1)</td><td><code>stable-v1.4</code>, <code>stable-v1.3</code></td><td><span class="chip d">Optional (Quotas)</span></td></tr>
              </tbody>
            </table>""",
            kind="info",
            hint="11 operators cataloged",
        )
        + '</section>'
    )

    parts.append(phase_band("Phase 2 · Direct CLI &amp; Console YAML Install", "Wave-Ordered Standalone YAML Manifests &amp; oc Commands", "~15 min"))

    parts.append(
        '<section id="step3" data-step="s3">'
        + sec_head("__ICO_COMP_OPERATOR__", "Step 03 · Wave 1", "Foundation Operators &amp; Built-in GatewayClass", "s3")
        + '<p class="lede">Create <code>GatewayClass/openshift-default</code> first, then apply missing Wave 1 operators.</p>'
        + pt.fold_code("YAML 1A: GatewayClass/openshift-default (Import YAML or oc apply -f -)", YAML_GATEWAYCLASS, "YAML · Importable")
        + pt.fold_code("YAML 1B: cert-manager Operator (skip if already installed)", YAML_CERT_MANAGER, "YAML · Importable")
        + pt.fold_code("YAML 1C: Leader Worker Set Operator (OwnNamespace OperatorGroup)", YAML_LWS, "YAML · Importable")
        + pt.fold_code("YAML 1D: COO + Loki (redhat-operators) + OpenTelemetry Operators", YAML_COO_LOKI_OTEL, "YAML · Importable")
        + pt.fold_code("Wait for Wave 1 CSVs Succeeded &amp; GatewayClass Accepted", CMD_WAIT_WAVE1, "Bash / oc")
        + pt.fold_code("YAML 1E: LeaderWorkerSetOperator/cluster Operand CR (after LWS CSV Succeeded)", YAML_LWS_CR, "YAML · Importable")
        + '</section>'
    )

    parts.append(
        '<section id="step4" data-step="s4">'
        + sec_head("__ICO_RH_CONNECTIVITY_LINK__", "Step 04 · Wave 2", "Red Hat Connectivity Link (RHCL 1.5), Kuadrant CR &amp; Console Plugin", "s4")
        + '<p class="lede">Install RHCL 1.5 (1 CPU / 1Gi patch), Kuadrant CR, and Console Plugin.</p>'
        + pt.fold_code("YAML 2A: RHCL 1.5 Namespace, OperatorGroup &amp; Subscription (1 CPU / 1Gi RAM)", YAML_RHCL, "YAML · Importable")
        + pt.fold_code("YAML 2B: Kuadrant/kuadrant Operand CR (apply after rhcl-operator CSV Succeeded)", YAML_KUADRANT_CR, "YAML · Importable")
        + pt.fold_code("Patch existing RHCL limits, wait for Kuadrant Ready &amp; enable Console Plugin", CMD_RHCL_VERIFY_PLUGIN, "Bash / oc")
        + '</section>'
    )

    parts.append(
        '<section id="step5" data-step="s5">'
        + sec_head("__ICO_STD_GPU__", "Step 05 · Optional Operators", "Optional NFD, NVIDIA GPU Operator, JobSet &amp; Kueue", "s5")
        + '<p class="lede">Apply only needed optional operators (NFD before NVIDIA GPU).</p>'
        + pt.fold_code("OPTIONAL YAML 3A-1: Node Feature Discovery Operator (OwnNamespace)", YAML_NFD, "YAML · Importable")
        + pt.fold_code("OPTIONAL YAML 3A-2: NodeFeatureDiscovery CR (apply after nfd CSV Succeeded)", YAML_NFD_CR, "YAML · Importable")
        + pt.fold_code("OPTIONAL YAML 3B: NVIDIA GPU Operator (certified-operators, privileged PSA, OwnNamespace)", YAML_NVIDIA_GPU, "YAML · Importable")
        + pt.fold_code("OPTIONAL YAML 3C: NVIDIA ClusterPolicy/gpu-cluster-policy (v26.7.3 with spec.daemonsets)", YAML_CLUSTERPOLICY, "YAML · Importable")
        + pt.fold_code("OPTIONAL YAML 3D-1: JobSet Operator (OwnNamespace)", YAML_JOBSET, "YAML · Importable")
        + pt.fold_code("OPTIONAL YAML 3D-2: JobSetOperator/cluster CR (apply after job-set CSV Succeeded)", YAML_JOBSET_CR, "YAML · Importable")
        + pt.fold_code("OPTIONAL YAML 3E: Red Hat build of Kueue Operator (optional GPU quotas)", YAML_KUEUE, "YAML · Importable")
        + '</section>'
    )

    parts.append(
        '<section id="step6" data-step="s6">'
        + sec_head("__ICO_RH_AI__", "Step 06 · Wave 3 &amp; 4", "Red Hat OpenShift AI 3.6.0 GA, DataScienceCluster v3 &amp; Dashboard UI", "s6")
        + '<p class="lede">Install RHOAI 3.6.0 (<code>stable-3.6</code>), DSCI/DSC v3, and Dashboard UI flags (or run <code>rhai-cli</code> before upgrading 3.5 → 3.6).</p>'
        + pt.fold_code("Pre-Upgrade Check (3.5 → 3.6 only): rhai-cli lint &amp; DSC storage-version migration", CMD_RHAI_CLI_UPGRADE, "Bash / podman")
        + pt.fold_code("YAML 4A: RHOAI 3.6.0 GA Operator Subscription (channel: stable-3.6)", YAML_RHOAI_SUB, "YAML · Importable")
        + pt.fold_code("YAML 4B: DSCInitialization + DataScienceCluster v3 (apply after rhods-operator CSV Succeeded)", YAML_DSCI_DSC, "YAML · Importable")
        + pt.fold_code("YAML 4C: OdhDashboardConfig UI Features (RHOAI 3.6 defaults — edit booleans to override)", YAML_DASHBOARD_CONFIG, "YAML · Importable")
        + pt.fold_code("YAML 4D: User Workload Monitoring &amp; MaaS PostgreSQL + maas-db-config (for MaaS UI)", YAML_MAAS_PREREQS, "YAML · Importable")
        + pt.fold_note(
            "RHOAI 3.6 Platform Architecture Changes (DSC v3, NetworkPolicies, TLS &amp; Python Index)",
            (
                "<ul>"
                "<li><strong>DSC v3 (<code>datasciencecluster.opendatahub.io/v3</code>):</strong> Recommended storage version in 3.6 (v2 deprecated via conversion webhook; v1 retired). Renamed paths: <code>dashboard.standard</code> / <code>dashboard.maasPortal</code>, <code>aiHub</code> (<code>instancesNamespace</code>), <code>data.featureStore</code> / <code>data.dataRegistry</code>. Removed: <code>trainingoperator</code>, <code>llamastackoperator</code>, <code>kserve.wva</code>.</li>"
                "<li><strong>Operator-Managed NetworkPolicies (GA):</strong> All RHOAI 3.6 operands automatically reconcile least-privilege NetworkPolicies (CIS 5.3.2 / OCP 5.0 compliance) with zero manual setup.</li>"
                "<li><strong>Central TLS Profile Consistency (GA):</strong> Supported RHOAI 3.6 components inherit the cluster TLS security profile (including post-quantum ML-KEM where supported) and restart if the profile cannot be read.</li>"
                "<li><strong>Red Hat AI Monitoring Stack (GA):</strong> Prometheus + Tempo + Alertmanager + DSCI external export now GA; Loki-based MaaS showback replaces Prometheus metrics dashboard.</li>"
                "<li><strong>Red Hat AI Python Index (3.6 path):</strong> Update custom pip/mirror URLs to <code>https://packages.redhat.com/api/pypi/public-rhai/rhoai/3.6/&lt;variant&gt;/simple/</code> (e.g. <code>cuda12.9-ubi9</code>).</li>"
                "<li><strong>Server-Side Apply:</strong> Apply YAML 4C with <code>oc apply --server-side --force-conflicts -f -</code> so existing <code>notebookController</code> and <code>hardwareProfileOrder</code> settings stay intact.</li>"
                "</ul>"
            ),
            kind="info",
            hint="RHOAI 3.6 platform notes",
        )
        + '</section>'
    )

    parts.append(phase_band("Phase 3 · Dependency Verification Gate", "Direct oc Verification Commands &amp; Live Evidence", "~3 min"))

    parts.append(
        '<section id="step7" data-step="s7">'
        + sec_head("__ICO_COMP_OBSERVABILITY__", "Step 07 · Verify All Dependencies", "Confirm CSVs, CRDs, RHCL, DSC, Dashboard Flags, CephFS &amp; GPU", "s7")
        + '<p class="lede">Verify all CSVs, CRDs, RHCL, DSC, CephFS RWX, and GPU nodes.</p>'
        + pt.fold_code("Direct oc dependency verification commands (copy &amp; run)", CMD_VERIFY_DIRECT, "Bash / oc")
        + pt.fold_note(
            "Live Execution Evidence (Fresh OpenShift 4.22.22 Cluster)",
            LIVE_LOG_HTML,
            kind="ok",
            hint="Expand live results",
        )
        + '</section>'
    )

    parts.append(
        '<section id="troubleshooting">'
        + sec_head("__ICO_STD_ALERT__", "Troubleshooting &amp; KB", "Operator Installation &amp; Dependency Troubleshooting")
        + '<p class="lede">Filter common OCP 4.22, RHOAI 3.5, RHCL, and GPU installation errors.</p>'
        + '<div class="fbar">'
        + '<input id="tSearch" type="search" placeholder="Filter errors (e.g. OwnNamespace, 2.25, Loki, OOM, daemonsets)...">'
        + '<button class="fpill active" data-cat="all" type="button">All</button>'
        + '<button class="fpill" data-cat="olm" type="button">OLM / Channels</button>'
        + '<button class="fpill" data-cat="rhcl" type="button">RHCL / Gateway</button>'
        + '<button class="fpill" data-cat="gpu" type="button">NFD / GPU</button>'
        + '<button class="fpill" data-cat="rhoai" type="button">RHOAI / DSC</button>'
        + '</div>'
        + '<table class="tbl" id="tTable"><thead><tr><th>Symptom / Error</th><th>Cause</th><th>Fix</th></tr></thead><tbody>'
        + '<tr data-cat="olm"><td><code>rhods-operator</code> installs 2.25.x instead of 3.5.4</td><td>Used channel <code>stable</code> (still tracks 2.25)</td><td>Patch channel to <code>stable-3.5</code>, <code>stable-3.x</code>, or <code>eus-3.5</code>.</td></tr>'
        + '<tr data-cat="olm"><td><code>loki-operator</code> installs v0.12.0 alpha</td><td>Resolved from <code>community-operators</code></td><td>Pin <code>source: redhat-operators</code> and <code>channel: stable-6.7</code>.</td></tr>'
        + '<tr data-cat="olm"><td>CSV stuck <code>UnsupportedOperatorGroup</code></td><td>AllNamespaces OperatorGroup on OwnNamespace-only operator (LWS/JobSet/NFD/GPU)</td><td>Recreate OperatorGroup with <code>spec.targetNamespaces: [&lt;ns&gt;]</code>.</td></tr>'
        + '<tr data-cat="olm"><td>Console redirects NFD/GPU to <code>ClusterExtensions</code></td><td>OCP 4.21–4.22 OLMv1 catalog Technology Preview</td><td>Apply the OLMv0 YAML manifests via <code>oc apply -f -</code> or Console <strong>+ Import YAML</strong>.</td></tr>'
        + '<tr data-cat="rhcl"><td><code>Kuadrant</code> stuck <code>MissingDependency</code> (policies fail open!)</td><td>RHCL started before Istio/GatewayClass CRDs existed — operator caches missing deps at startup and never retries</td><td>Ensure <code>GatewayClass/openshift-default</code> is Accepted, then <code>oc delete pod -n kuadrant-system -l app=kuadrant,control-plane=controller-manager</code> (include <code>app=kuadrant</code> so Limitador is not restarted).</td></tr>'
        + '<tr data-cat="rhcl"><td>Long-running MaaS streams cut off after 45–50s on RHOAI 3.6</td><td>RHOAI 3.6 enables <code>maas-telemetry</code> by default; RHCL <code>1.5.0</code> rewrites wasm EnvoyFilter repeatedly, draining Envoy listeners</td><td>Upgrade Red Hat Connectivity Link to <strong><code>1.5.1</code> or later</strong> on channel <code>stable-1.5</code>.</td></tr>'
        + '<tr data-cat="rhcl"><td><code>kuadrant-operator-controller-manager</code> crash-loops (exit 137)</td><td>Default 200m CPU limit starves liveness probe</td><td>Patch <code>Subscription/rhcl-operator</code> limits to <code>1</code> CPU / <code>1Gi</code> RAM.</td></tr>'
        + '<tr data-cat="rhoai"><td><code>aiHub</code> resets to <code>Removed</code> after 3.5 → 3.6 upgrade</td><td>OLM briefly serves DSC v3 with conversion=None while 3.5 operator writes v2</td><td>Run <code>rhai-cli lint --target-version 3.6.0</code> pre-upgrade and restore <code>spec.components.aiHub.managementState: Managed</code> in DSC v3 if reset.</td></tr>'
        + '<tr data-cat="gpu"><td><code>ClusterPolicy</code> invalid: <code>spec.daemonsets: Required value</code></td><td>NVIDIA GPU Operator <code>v26.7.3</code> requires <code>spec.daemonsets</code></td><td>Include <code>daemonsets.updateStrategy: RollingUpdate</code> (see YAML 3C above).</td></tr>'
        + '<tr data-cat="gpu"><td>GPU Operator pods blocked by PodSecurity Admission</td><td>Namespace lacks <code>privileged</code> PSA labels</td><td>Label <code>nvidia-gpu-operator</code> with enforce/audit/warn=<code>privileged</code>.</td></tr>'
        + '<tr data-cat="rhoai"><td>EvalHub fails with <code>mlflow_required_for_experiment</code></td><td>RHOAIENG-67534: EvalHub created before MLflow CR</td><td>Create <code>MLflow/mlflow</code> before <code>EvalHub/evalhub</code> and set <code>MLFLOW_TRACKING_URI</code>.</td></tr>'
        + '<tr data-cat="rhoai"><td>Perses dashboard returns HTML instead of JSON</td><td>RHOAIENG-80354 (resolved in RHOAI 3.5 GA / 3.5.4)</td><td>Confirm RHOAI 3.5.4 + COO 1.5.5 + DSCI monitoring Managed.</td></tr>'
        + '</tbody></table>'
        + '</section>'
    )

    return "\n".join(parts)


def main() -> None:
    rail_items = [
        ("arch", "AR", "Dependency Graph"),
        ("step1", "01", "Pre-Flight & Catalog"),
        ("step2", "02", "Version Selector"),
        ("step3", "03", "Wave 1 Foundation"),
        ("step4", "04", "Wave 2 RHCL 1.5"),
        ("step5", "05", "Optional Operators"),
        ("step6", "06", "RHOAI 3.6 & DSC v3"),
        ("step7", "07", "Verify Dependencies"),
        ("troubleshooting", "TS", "Troubleshooting"),
    ]

    badges_html = (
        '<span class="chip v">Live-Tested (RHOAI 3.6.0 · OCP 4.22)</span>'
        '<span class="chip d">DSC v3 · RHCL 1.5.1+</span>'
        '<span class="chip d">Zero Wrapper Scripts</span>'
        '<span class="chip dark">Module 00 · Foundation</span>'
    )

    verified_html = pt.fold_note(
        "Execution Style: Direct oc CLI &amp; OpenShift Console (+ Import YAML)",
        (
            "<ul>"
            "<li><strong>No hidden scripts:</strong> Every command is direct <code>oc</code> and every YAML block is complete &amp; standalone for Console <strong>+ Import YAML</strong> or <code>oc apply -f -</code>.</li>"
            "<li><strong>RHOAI 3.6.0 GA Ready:</strong> Updated for <code>DataScienceCluster</code> v3 (<code>datasciencecluster.opendatahub.io/v3</code>), <code>rhai-cli</code> pre-upgrade lint, RHCL <code>1.5.1+</code>, Operator-managed NetworkPolicies, and 3.6 Dashboard UI flags.</li>"
            "<li><strong>Prefer declarative GitOps / Kustomize?</strong> Open the dedicated <a href=\"gitops-kustomize-runbook.html\"><strong>G0 · GitOps &amp; Kustomize Automation Guide</strong></a> covering <code>gitops/</code> and all 8 submodule packages.</li>"
            "</ul>"
        ),
        kind="ok",
        hint="Direct CLI / YAML vs GitOps",
    )

    pt.render_subguide(
        module_id="operators",
        page_title="Platform Foundation & Operator Installation (Direct oc CLI & YAML)",
        eyebrow="Red Hat OpenShift AI 3.6 · Module 00 Direct CLI & Console YAML Runbook",
        h1="Platform Foundation & Operator Installation (CLI & YAML)",
        subtitle="Direct oc commands and Console-importable YAML for RHOAI 3.6 (DSC v3), RHCL 1.5.1+, optional GPU, and Dashboard UI.",
        badges_html=badges_html,
        skus=[
            ("ICO_RH_OPENSHIFT", "OpenShift 4.22"),
            ("ICO_RH_AI", "OpenShift AI 3.6.0"),
            ("ICO_RH_CONNECTIVITY_LINK", "Connectivity Link 1.5.1"),
        ],
        comps=[
            ("ICO_COMP_OPERATOR", "LWS · Loki · OTel"),
            ("ICO_COMP_OBSERVABILITY", "COO 1.5.5"),
            ("ICO_STD_GPU", "Optional NFD &amp; GPU"),
            ("ICO_STD_CLI", "Direct oc &amp; YAML"),
        ],
        verified_html=verified_html,
        sections_html=build_sections(),
        rail_items=rail_items,
        out_path=OUT_PATH,
    )

    res = pt.verify_html(OUT_PATH)
    print("VERIFY RESULT:", res)
    if res.get("status") != "PASS":
        sys.exit(1)


if __name__ == "__main__":
    main()
