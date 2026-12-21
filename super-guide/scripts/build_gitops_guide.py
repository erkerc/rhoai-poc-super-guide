#!/usr/bin/env python3
"""Build G0: GitOps & Kustomize Automation Guide (Platform Operators + All 8 PoC Submodules).

Generates:
  1. deliverables/rhoai-poc-super-guide/guides/gitops-kustomize-runbook.html
  2. gitops/gitops-guide.html (standalone copy inside the GitOps folder)
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

SUPER_DIR = Path(__file__).resolve().parents[1]
GITOPS_DIR = SUPER_DIR.parent / "gitops"
sys.path.insert(0, str(SUPER_DIR / "shared"))

import poc_theme as pt  # noqa: E402

OUT_PATH = SUPER_DIR / "guides/gitops-kustomize-runbook.html"
GITOPS_COPY = GITOPS_DIR / "gitops-guide.html"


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
# SVG Diagram 1: Kustomize Repository & Modular Submodule Topology
# ---------------------------------------------------------------------------
SVG_GITOPS_TOPO = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 340" role="img" aria-label="rhoai-poc-super-guide Kustomize Repository and Submodule Topology">
  <defs>
    <marker id="arr-g1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1 L9 5 L0 9 z" fill="#4d4d4f"/>
    </marker>
    <marker id="arr-g2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1 L9 5 L0 9 z" fill="#ee0000"/>
    </marker>
  </defs>

  <text x="115" y="16" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#666666">1 · PARAMETERS</text>
  <text x="345" y="16" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#a60000">2 · OPERATOR OVERLAYS</text>
  <text x="575" y="16" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#151515">3 · PLATFORM ENGINE</text>
  <text x="805" y="16" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#2e6b24">4 · SUBMODULES (01..08)</text>

  <line x1="214" y1="88" x2="246" y2="88" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-g2)"/>
  <line x1="214" y1="196" x2="246" y2="196" stroke="#4d4d4f" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#arr-g1)"/>
  <line x1="444" y1="120" x2="476" y2="120" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-g2)"/>
  <line x1="674" y1="120" x2="706" y2="70" stroke="#3e8635" stroke-width="1.6" marker-end="url(#arr-g1)"/>
  <line x1="674" y1="120" x2="706" y2="152" stroke="#3e8635" stroke-width="1.6" marker-end="url(#arr-g1)"/>
  <line x1="674" y1="120" x2="706" y2="234" stroke="#3e8635" stroke-width="1.6" marker-end="url(#arr-g1)"/>

  <g class="arch-node" data-title="versions.env + configure.sh" data-sub="Channel &amp; Toggle Customization" data-tip="Single file controlling all operator channels (RHOAI, RHCL, Loki, cert-manager, NVIDIA GPU, Kueue), optional toggles, and DASHBOARD_CONFIG_OVERRIDE. Run ./scripts/configure.sh [--interactive] to regenerate overlays/custom.">
    <rect x="16" y="34" width="198" height="104" rx="6" fill="#ffffff" stroke="#151515" stroke-width="1.6"/>
    <rect x="16" y="34" width="198" height="22" rx="6" fill="#151515"/>
    <text x="115" y="49" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">versions.env</text>
    <text x="115" y="76" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Channels &amp; Toggles</text>
    <text x="115" y="96" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">configure.sh [--interactive]</text>
    <text x="115" y="114" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#666666">DASHBOARD_CONFIG_OVERRIDE</text>
  </g>

  <g class="arch-node" data-title="Optional Kustomize Components" data-sub="operators/optional/*" data-tip="Five modular Kustomize Components (kind: Component): nfd, nvidia-gpu (auto-enables nfd), jobset, kueue, and servicemesh3.">
    <rect x="16" y="156" width="198" height="84" rx="6" fill="#ffffff" stroke="#0066cc" stroke-width="1.5" stroke-dasharray="5 3"/>
    <rect x="16" y="156" width="198" height="20" rx="6" fill="#0066cc"/>
    <text x="115" y="170" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#ffffff">operators/optional/*</text>
    <text x="115" y="196" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">5 Kustomize Components</text>
    <text x="115" y="216" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">nfd · gpu · jobset · kueue · sm3</text>
  </g>

  <g class="arch-node" data-title="3 Ready-to-Use Overlays" data-sub="overlays/poc-minimal | poc-gpu-full | custom" data-tip="Every overlay composes operators/required + chosen optional components + channel/approval patches. Validated with kustomize build.">
    <rect x="248" y="34" width="196" height="206" rx="6" fill="#ffffff" stroke="#ee0000" stroke-width="1.6"/>
    <rect x="248" y="34" width="196" height="22" rx="6" fill="#ee0000"/>
    <text x="346" y="49" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">Kustomize Overlays</text>
    <rect x="262" y="68" width="168" height="44" rx="5" fill="#f7f7f7" stroke="#d5d5d5"/>
    <text x="346" y="87" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">overlays/poc-minimal</text>
    <text x="346" y="103" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">Core 7 operators only</text>
    <rect x="262" y="122" width="168" height="44" rx="5" fill="#f7f7f7" stroke="#d5d5d5"/>
    <text x="346" y="141" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">overlays/poc-gpu-full</text>
    <text x="346" y="157" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">Core + NFD + GPU + JobSet</text>
    <rect x="262" y="176" width="168" height="48" rx="5" fill="#fcebeb" stroke="#ee0000"/>
    <text x="346" y="196" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#a60000">overlays/custom</text>
    <text x="346" y="213" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#a60000">Generated from versions.env</text>
  </g>

  <g class="arch-node" data-title="Idempotent Apply &amp; Dependency Gate" data-sub="apply-idempotent.sh + verify-deps.sh" data-tip="Wave-ordered idempotent apply checks existing Subscriptions/OperatorGroups/CRs (skip or merge-patch only), applies OdhDashboardConfig + kuadrant-console-plugin, then verify-deps.sh gates all 27 checks.">
    <rect x="478" y="48" width="196" height="178" rx="6" fill="#151515" stroke="#ee0000" stroke-width="1.8"/>
    <text x="576" y="76" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#f56e6e">WAVE ENGINE + GITOPS</text>
    <text x="576" y="102" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="#ffffff">apply-idempotent.sh</text>
    <text x="576" y="124" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#c7c7c7">Wave 1..4 · Skip / Patch</text>
    <text x="576" y="144" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#c7c7c7">RHCL Plugin · UI Flags</text>
    <line x1="498" y1="162" x2="654" y2="162" stroke="#3a3a3a"/>
    <text x="576" y="184" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#8bc163">verify-deps.sh Gate</text>
    <text x="576" y="203" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#c7c7c7">or Argo CD Sync Waves</text>
  </g>

  <g class="arch-node" data-title="Serving &amp; External LLM Submodules (01, 02 &amp; 08)" data-sub="oc apply -k submodules/01-maas, 02-gpu &amp; 08-external-models" data-tip="01-maas deploys GatewayClass, maas-default-gateway, OPT-125M simulator &amp; governance. 02-gpu deploys L40S 48GB HardwareProfile, CephFS RWX PVC &amp; Qwen3.8. 08-external-models exposes OpenAI &amp; Anthropic Claude via native ExternalProvider/ExternalModel + API passthrough.">
    <rect x="708" y="34" width="196" height="66" rx="6" fill="#ffffff" stroke="#3e8635" stroke-width="1.5"/>
    <text x="806" y="56" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">01-maas · 02-gpu · 08-ext</text>
    <text x="806" y="74" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#2e6b24">MaaS · Qwen · OpenAI/Claude</text>
    <text x="806" y="90" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">Steps 05, 06 &amp; 12</text>
  </g>

  <g class="arch-node" data-title="Agentic &amp; MCP Submodules (03 &amp; 04)" data-sub="oc apply -k submodules/03-mcp &amp; 04-agents" data-tip="03-mcp deploys signed Red Hat openshift-mcp-server-rhel9 MCPServer CR. 04-agents deploys NemoGuardrails CR with config.yaml + Colang input rails.">
    <rect x="708" y="116" width="196" height="66" rx="6" fill="#ffffff" stroke="#3e8635" stroke-width="1.5"/>
    <text x="806" y="138" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">03-mcp · 04-agents</text>
    <text x="806" y="156" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#2e6b24">MCPServer · NeMo Rails</text>
    <text x="806" y="172" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">Steps 07 &amp; 08</text>
  </g>

  <g class="arch-node" data-title="MLOps &amp; IDE Submodules (05, 06 &amp; 07)" data-sub="oc apply -k submodules/05..07" data-tip="05-mlflow deploys managed MLflow 3.14 (before 06-evalhub per RHOAIENG-67534). 06-evalhub deploys EvalHub (sqlite + MLFLOW_TRACKING_URI). 07-workbenches deploys code-server-notebook:3.5 + CephFS RWX.">
    <rect x="708" y="198" width="196" height="66" rx="6" fill="#ffffff" stroke="#3e8635" stroke-width="1.5"/>
    <text x="806" y="220" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">05-mlflow · 06-eval · 07-wb</text>
    <text x="806" y="238" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#2e6b24">MLflow · EvalHub · IDE</text>
    <text x="806" y="254" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">Steps 09, 10 &amp; 11</text>
  </g>

  <g class="arch-node" data-title="Standalone GitOps Folder (gitops/)" data-sub="Ready for GitHub / GitLab / Gitea &amp; Argo CD" data-tip="All 11 Kustomize directories (3 overlays + 8 submodules) are validated with kustomize build inside this unified repository.">
    <rect x="16" y="282" width="888" height="44" rx="6" fill="#f2f2f2" stroke="#151515" stroke-width="1.4"/>
    <text x="460" y="302" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">gitops/ — Push rhoai-poc-super-guide to GitHub (erkerc) for OpenShift GitOps</text>
    <text x="460" y="318" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">3 Overlays + 8 Submodules + Idempotent Scripts + Parameterized versions.env + Live-Verified on OCP 4.22.22</text>
  </g>
</svg>"""

# ---------------------------------------------------------------------------
# SVG Diagram 2: Argo CD / OpenShift GitOps Sync Wave Architecture
# ---------------------------------------------------------------------------
SVG_ARGOCD = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 220" role="img" aria-label="OpenShift GitOps Argo CD Sync Wave Execution">
  <defs>
    <marker id="arr-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 1 L9 5 L0 9 z" fill="#ee0000"/>
    </marker>
  </defs>
  <line x1="214" y1="108" x2="246" y2="108" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-a)"/>
  <line x1="444" y1="108" x2="476" y2="108" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-a)"/>
  <line x1="674" y1="108" x2="706" y2="108" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-a)"/>

  <g class="arch-node" data-title="Sync Wave 0: Operator Subscriptions" data-sub="overlays/custom" data-tip="Installs GatewayClass/openshift-default, required operators, and selected optional Kustomize components. Argo CD waits for CSVs &amp; CRDs.">
    <rect x="16" y="48" width="198" height="120" rx="6" fill="#ffffff" stroke="#151515" stroke-width="1.6"/>
    <rect x="16" y="48" width="198" height="24" rx="6" fill="#151515"/>
    <text x="115" y="64" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">Sync Wave 0 · Operators</text>
    <text x="115" y="96" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">overlays/custom</text>
    <text x="115" y="116" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">Subscriptions + OGs</text>
    <text x="115" y="136" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#666666">CSVs -&gt; Succeeded</text>
  </g>

  <g class="arch-node" data-title="Sync Wave 1: Platform Operands &amp; UI" data-sub="Kuadrant · LWS · ClusterPolicy · DSC · UI" data-tip="Creates Kuadrant, LWS, JobSet, NFD, ClusterPolicy, DSCI, DataScienceCluster, and OdhDashboardConfig (28 UI flags) + kuadrant-console-plugin.">
    <rect x="248" y="48" width="196" height="120" rx="6" fill="#ffffff" stroke="#ee0000" stroke-width="1.6"/>
    <rect x="248" y="48" width="196" height="24" rx="6" fill="#ee0000"/>
    <text x="346" y="64" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">Sync Wave 1 · Operands</text>
    <text x="346" y="96" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">DSC + Kuadrant + UI</text>
    <text x="346" y="116" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">SkipDryRunOnMissing</text>
    <text x="346" y="136" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#666666">ServerSideApply=true</text>
  </g>

  <g class="arch-node" data-title="Sync Wave 2: Core AI Submodules" data-sub="01-maas · 02-gpu · 05-mlflow" data-tip="Deploys MaaS Gateway + simulator, GPU HardwareProfile + RWX PVC + Qwen3.8, and MLflow BEFORE EvalHub (RHOAIENG-67534).">
    <rect x="478" y="48" width="196" height="120" rx="6" fill="#ffffff" stroke="#3e8635" stroke-width="1.6"/>
    <rect x="478" y="48" width="196" height="24" rx="6" fill="#3e8635"/>
    <text x="576" y="64" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">Sync Wave 2 · Core PoC</text>
    <text x="576" y="96" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">01 · 02 · 05</text>
    <text x="576" y="116" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#2e6b24">MaaS · GPU · MLflow</text>
    <text x="576" y="136" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">MLflow before EvalHub</text>
  </g>

  <g class="arch-node" data-title="Sync Wave 3: Agentic, Eval, IDE &amp; External LLMs" data-sub="03-mcp · 04-agents · 06-evalhub · 07-workbenches · 08-external-models" data-tip="Deploys MCPServer, NeMo Guardrails, EvalHub (pointing at MLflow), Workbenches, and External Models (OpenAI &amp; Claude via MaaS).">
    <rect x="708" y="48" width="196" height="120" rx="6" fill="#151515" stroke="#ee0000" stroke-width="1.6"/>
    <rect x="708" y="48" width="196" height="24" rx="6" fill="#4d4d4f"/>
    <text x="806" y="64" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#ffffff">Sync Wave 3 · Apps</text>
    <text x="806" y="96" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#ffffff">03 · 04 · 06 · 07 · 08</text>
    <text x="806" y="116" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#f56e6e">MCP · Agents · Eval · Ext</text>
    <text x="806" y="136" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#c7c7c7">Fully Declarative</text>
  </g>
</svg>"""

# ---------------------------------------------------------------------------
# Code Snippets
# ---------------------------------------------------------------------------
CMD_REPO_INSPECT = """cd gitops
git log --oneline -n 8

# Validate every Kustomize overlay & submodule locally before touching a cluster
for d in overlays/poc-minimal overlays/poc-gpu-full overlays/custom \\
         submodules/01-maas submodules/02-gpu submodules/03-mcp \\
         submodules/04-agents submodules/05-mlflow submodules/06-evalhub \\
         submodules/07-workbenches submodules/08-external-models; do
  kustomize build "$d" >/dev/null && echo "KUSTOMIZE PASS: $d"
done"""

CMD_CONFIGURE = """cd gitops

# Option A: Interactive channel & optional operator selector
./scripts/configure.sh --interactive

# Option B: Edit versions.env (channels, optional operators, DASHBOARD_CONFIG_OVERRIDE) and regenerate
./scripts/configure.sh

# Inspect rendered Kustomize output
kustomize build overlays/custom | head -n 50"""

YAML_DASHBOARD_OVERRIDE_EX = """# Example: overlays/custom/patches/odh-dashboard-config.yaml
# Set DASHBOARD_CONFIG_OVERRIDE="overlays/custom/patches/odh-dashboard-config.yaml" in versions.env
apiVersion: opendatahub.io/v1alpha
kind: OdhDashboardConfig
metadata:
  name: odh-dashboard-config
  namespace: redhat-ods-applications
spec:
  dashboardConfig:
    automl: false
    trainingJobs: false
  genAiStudioConfig:
    aiAssetCustomEndpoints:
      clusterDomains:
        - apps.my-cluster.example.com
      externalProviders: true"""

CMD_APPLY_OPS = """cd gitops

# 1. Preview what will be skipped, patched, or created (zero cluster mutations)
./scripts/apply-idempotent.sh --dry-run

# 2. Execute wave-ordered idempotent install (operators -> operands -> RHCL plugin -> Dashboard UI)
./scripts/apply-idempotent.sh

# Pure Kustomize alternative (if applying operator subscriptions directly without scripts):
# oc apply -k overlays/poc-minimal   # Core 7 operators only
# oc apply -k overlays/poc-gpu-full  # Core + NFD + NVIDIA GPU + JobSet
# oc apply -k overlays/custom        # Generated from versions.env"""

CMD_VERIFY_GATE = """cd gitops
./scripts/verify-deps.sh
# Expected: Summary: 0 FAIL(s), 0 WARN(s)"""

CMD_SUB_01_MAAS = """cd gitops
CLUSTER_DOMAIN=$(oc get ingresses.config/cluster -o jsonpath='{.spec.domain}')

# 1. Create TLS certificate for maas.<CLUSTER_DOMAIN> via cert-manager
cat <<EOF | oc apply -f -
apiVersion: cert-manager.io/v1
kind: Issuer
metadata:
  name: maas-selfsigned-issuer
  namespace: openshift-ingress
spec:
  selfSigned: {}
---
apiVersion: cert-manager.io/v1
kind: Certificate
metadata:
  name: maas-gateway-tls
  namespace: openshift-ingress
spec:
  secretName: maas-gateway-tls
  dnsNames: ["maas.${CLUSTER_DOMAIN}"]
  issuerRef: {name: maas-selfsigned-issuer, kind: Issuer}
EOF

# 2. Render & apply Submodule 01 (PostgreSQL + maas-db-config + Gateway + UWM + OPT-125M)
kustomize build submodules/01-maas | sed "s/REPLACE_CLUSTER_DOMAIN/${CLUSTER_DOMAIN}/g" | oc apply -f -

# 3. Trust OpenShift Service CA in Authorino (keep listener.tls.enabled=false to match Kuadrant plaintext gRPC!) & enable MaaS telemetry
oc patch authorino authorino -n kuadrant-system --type=merge -p '{"spec":{"listener":{"tls":{"enabled":false}},"volumes":{"items":[{"name":"openshift-service-ca","mountPath":"/etc/ssl/certs/openshift-service-ca","configMaps":["openshift-service-ca.crt"],"items":[{"key":"service-ca.crt","path":"service-ca-bundle.crt"}]}]}}}'
oc -n kuadrant-system set env deployment/authorino SSL_CERT_DIR=/etc/pki/tls/certs:/etc/ssl/certs/openshift-service-ca
oc patch maastenantconfig default-tenant -n models-as-a-service --type=merge -p '{"spec":{"telemetry":{"enabled":true,"metrics":{"captureUser":true}}}}'

# 4. Verify MaaS API, Tenant & OPT-125M Simulator Ready
oc get maastenantconfig default-tenant -n models-as-a-service -o jsonpath='phase={.status.phase} ready={.status.conditions[?(@.type=="Ready")].status}\\n'
oc get maasmodelref facebook-opt-125m-simulated -n llm -o jsonpath='phase={.status.phase} alias={.status.resolvedModelAlias}\\n'"""

CMD_SUB_02_GPU = """cd gitops

# Review customizable parameters first: submodules/02-gpu/README.md
# (L40S 48GB HardwareProfile, ocs-storagecluster-cephfs 50Gi RWX PVC, Qwen3.8-27B-NVFP4
#  with --enable-prefix-caching --enable-auto-tool-choice --tool-call-parser=hermes --reasoning-parser=qwen3)
oc apply -k submodules/02-gpu

# Wait for HF model download Job to complete on CephFS RWX PVC (~3 min)
oc wait --for=condition=Complete job/download-qwen3-8-27b-nvfp4 -n llm --timeout=600s

# Verify LLMInferenceService & MaaSModelRef Ready
oc get pods -n llm
oc get maasmodelref qwen3-8-27b-nvfp4 -n llm -o jsonpath='phase={.status.phase} alias={.status.resolvedModelAlias}\\n'"""

CMD_SUB_03_MCP = """cd gitops
CLUSTER_DOMAIN=$(oc get ingresses.config/cluster -o jsonpath='{.spec.domain}')

# Deploys RHCL 1.5 MCP Gateway, OpenShift MCP (ocp_*), OpenShift AI MCP (rhoai_*),
# and Zero-Token Gen AI Playground ConfigMap (gen-ai-aa-mcp-servers)
kustomize build submodules/03-mcp | sed "s/REPLACE_CLUSTER_DOMAIN/${CLUSTER_DOMAIN}/g" | oc apply -f -

# Verify both MCPServers (v1beta1) Accepted, Available, Verified & GatewayRegistered
oc get mcpserver -n mcp-poc
oc get configmap gen-ai-aa-mcp-servers -n redhat-ods-applications"""

CMD_SUB_04_AGENTS = """cd gitops

# 1. Deploys NemoGuardrails with Microsoft Presidio (custom API_KEY/JWT/EMPLOYEE_ID + PII),
#    Wolf Defender Prompt Injection, Granite Guardian HAP, SQLi/XSS, and Destructive-Ops/Compliance policies
oc apply -k submodules/04-agents

# Verify NeMo Guardrails Ready & platform default guardrail catalog entry
oc wait --for=jsonpath='{.status.phase}'=Ready nemoguardrails/nemo-poc-guardrails -n agents-poc --timeout=180s
oc get configmap -l nemo-guardrails-config=true -n redhat-ods-applications

# 2. Optional (RHOAI 3.6 GA): Deploy MaaS Gateway Guardrails (AIGuardrail + aiGatewayMode: true)
#    (Skip on tenants that also serve ExternalModel CRs in 3.6.0)
oc apply -f submodules/04-agents/maas-gateway-guardrails.yaml
oc get aiguardrail maas-poc-guardrail -n models-as-a-service
oc get deploy -n redhat-ai-gateway-infra | grep nemo-maas-guardrails"""

CMD_SUB_05_MLFLOW = """cd gitops

# IMPORTANT (RHOAIENG-67534): Deploy 05-mlflow BEFORE 06-evalhub!
oc apply -k submodules/05-mlflow

# Verify MLflow 3.14 Available & URL
oc get mlflow mlflow -o jsonpath='Available={.status.conditions[?(@.type=="Available")].status} url={.status.url}\\n'"""

CMD_SUB_06_EVALHUB = """cd gitops

# Deploys eval-poc tenant namespace + EvalHub CR (spec.database.type=sqlite + MLFLOW_TRACKING_URI)
oc apply -k submodules/06-evalhub

# Verify EvalHub Ready & active providers
oc get evalhub evalhub -n redhat-ods-applications -o jsonpath='phase={.status.phase} ready={.status.ready} providers={.status.activeProviders}\\n'"""

CMD_SUB_07_WORKBENCHES = """cd gitops

# Deploys poc-workbench namespace, ocs-storagecluster-cephfs 10Gi RWX PVC, and code-server-notebook:3.5
oc apply -k submodules/07-workbenches

# Verify Workbench pod (2/2: workbench + auto-injected kube-rbac-proxy + CA bundle)
oc get pods -n poc-workbench"""

CMD_SUB_08_EXTERNAL_MODELS = """cd gitops

# 1. Apply OpenAI, Anthropic Claude & Google Gemini ExternalProvider, ExternalModel, MaaSModelRef & Governance
oc apply -k submodules/08-external-models

# 2. Inject real provider API keys out-of-band (keep real keys out of Git!)
#    CRITICAL: Secrets MUST keep label inference.llm-d.ai/ipp-managed=true
oc create secret generic openai-api-key \\
  --from-literal=api-key="${OPENAI_UPSTREAM_KEY}" \\
  -n llm --dry-run=client -o yaml | oc apply -f -
oc label secret openai-api-key inference.llm-d.ai/ipp-managed=true -n llm --overwrite

oc create secret generic anthropic-api-key \\
  --from-literal=api-key="${ANTHROPIC_UPSTREAM_KEY}" \\
  -n llm --dry-run=client -o yaml | oc apply -f -
oc label secret anthropic-api-key inference.llm-d.ai/ipp-managed=true -n llm --overwrite

oc create secret generic gemini-api-key \\
  --from-literal=api-key="${GEMINI_UPSTREAM_KEY}" \\
  -n llm --dry-run=client -o yaml | oc apply -f -
oc label secret gemini-api-key inference.llm-d.ai/ipp-managed=true -n llm --overwrite

# 3. Verify ExternalProvider, ExternalModel, MaaSModelRef & auto-created Istio egress
oc get externalprovider,externalmodel,maasmodelref -n llm
oc get service,httproute,serviceentry,destinationrule -n llm"""

YAML_ARGOCD_APP = """# Example OpenShift GitOps (Argo CD) Application pointing at erkerc/rhoai-poc-super-guide
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: rhoai-poc-operators
  namespace: openshift-gitops
spec:
  project: default
  source:
    repoURL: https://github.com/erkerc/rhoai-poc-super-guide.git
    targetRevision: main
    path: gitops/overlays/custom
  destination:
    server: https://kubernetes.default.svc
  syncPolicy:
    automated:
      prune: false
      selfHeal: true
    syncOptions:
      - ServerSideApply=true
      - SkipDryRunOnMissingResource=true
---
# Add one Application per chosen submodule (example: 05-mlflow)
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: rhoai-poc-sub-05-mlflow
  namespace: openshift-gitops
spec:
  project: default
  source:
    repoURL: https://github.com/erkerc/rhoai-poc-super-guide.git
    targetRevision: main
    path: gitops/submodules/05-mlflow
  destination:
    server: https://kubernetes.default.svc
  syncPolicy:
    automated:
      prune: false
      selfHeal: true
    syncOptions:
      - ServerSideApply=true"""


def build_sections() -> str:
    parts: list[str] = []

    parts.append(
        '<section id="arch">'
        + sec_head("__ICO_STD_ARCHITECT__", "GitOps Architecture", "Kustomize Repository, Overlays &amp; Modular Submodules")
        + '<p class="lede">Kustomize overlays &amp; 8 modular PoC packages in <code>gitops/</code>. Need manual CLI? See <a href="platform-operators-runbook.html"><strong>Module 00</strong></a>.</p>'
        + pt.arch_diagram(
            "Diagram 01 · gitops/ Kustomize Overlay &amp; Submodule Topology",
            SVG_GITOPS_TOPO,
            "Kustomize GitOps Repository",
            "3 Overlays + 8 Submodules",
            "Hover any block to inspect how versions.env, optional components, and submodules fit together.",
        )
        + pt.arch_diagram(
            "Diagram 02 · Wave-Ordered GitOps &amp; Argo CD Sync-Wave Progression",
            SVG_ARGOCD,
            "4-Wave Declarative Sync",
            "Operators -> Operands -> Core -> Apps",
            "Operators and CRDs settle in Wave 0 before operands (Wave 1), MaaS/GPU/MLflow (Wave 2), and MCP/Agents/Eval/Workbenches (Wave 3).",
        )
        + '</section>'
    )

    parts.append(phase_band("Phase 1 · GitOps Platform Operators &amp; Operands", "Configure versions.env, Deploy Operators &amp; Verify Gate", "~15 min"))

    parts.append(
        '<section id="step1" data-step="s1">'
        + sec_head("__ICO_COMP_PLUGIN__", "Step 01 · Repo &amp; Local Build", "Inspect gitops/ &amp; Validate All 11 Kustomize Packages", "s1")
        + '<p class="lede">Verify all 3 overlays and 8 submodules render with <code>kustomize build</code>.</p>'
        + pt.fold_code("Inspect git history &amp; validate all 3 overlays + 8 submodules locally", CMD_REPO_INSPECT, "Bash / Kustomize")
        + pt.fold_note(
            "Complete Directory Map of gitops/",
            """<table class="tbl">
              <thead><tr><th>Path</th><th>Role</th><th>Customization</th></tr></thead>
              <tbody>
                <tr><td><code>versions.env</code></td><td>Channels, CSV pins, approval mode, optional toggles, UI override path</td><td>Edit directly or via <code>configure.sh --interactive</code></td></tr>
                <tr><td><code>operators/required/*</code></td><td>Core 7 operators + operands + <code>odh-dashboard-config.yaml</code></td><td>Patched by <code>overlays/custom/patches/*</code></td></tr>
                <tr><td><code>operators/optional/*</code></td><td>5 Kustomize Components (<code>nfd</code>, <code>nvidia-gpu</code>, <code>jobset</code>, <code>kueue</code>, <code>servicemesh3</code>)</td><td>Toggled in <code>versions.env</code></td></tr>
                <tr><td><code>overlays/{poc-minimal,poc-gpu-full,custom}</code></td><td>Preset and generated operator installation overlays</td><td><code>oc apply -k overlays/&lt;name&gt;</code></td></tr>
                <tr><td><code>submodules/01-maas..08-external-models</code></td><td>8 modular PoC capability Kustomize packages with per-module <code>README.md</code></td><td>Applied independently in Steps 05–12</td></tr>
              </tbody>
            </table>""",
            kind="info",
            hint="Repo layout",
        )
        + '</section>'
    )

    parts.append(
        '<section id="step2" data-step="s2">'
        + sec_head("__ICO_STD_CONTROL_PANEL__", "Step 02 · Parameterize", "Select Operator Channels, Optional Modules &amp; Dashboard UI Overrides", "s2")
        + '<p class="lede">Set channels, optional operators, and optional UI overrides in <code>versions.env</code>.</p>'
        + pt.fold_code("Configure overlays/custom from versions.env", CMD_CONFIGURE, "Bash")
        + pt.fold_code("Optional: Override specific OdhDashboardConfig defaults (DASHBOARD_CONFIG_OVERRIDE)", YAML_DASHBOARD_OVERRIDE_EX, "YAML")
        + '</section>'
    )

    parts.append(
        '<section id="step3" data-step="s3">'
        + sec_head("__ICO_COMP_OPERATOR__", "Step 03 · Platform Apply", "Run Idempotent Wave Apply (Operators, Operands, RHCL Plugin &amp; UI)", "s3")
        + '<p class="lede">Dry-run, then apply operators and operands idempotently by wave.</p>'
        + pt.fold_code("Dry-run and apply platform foundation via GitOps repo", CMD_APPLY_OPS, "Bash / Kustomize")
        + '</section>'
    )

    parts.append(
        '<section id="step4" data-step="s4">'
        + sec_head("__ICO_COMP_OBSERVABILITY__", "Step 04 · Dependency Gate", "Verify All Operator, Storage, RHCL Plugin &amp; UI Dependencies", "s4")
        + '<p class="lede">Confirm <code>0 FAIL(s), 0 WARN(s)</code> before deploying PoC submodules.</p>'
        + pt.fold_code("Execute automated dependency gate", CMD_VERIFY_GATE, "Bash")
        + '</section>'
    )

    parts.append(phase_band("Phase 2 · Modular Submodule Installations (Kustomize)", "Apply Only the PoC Capabilities You Need — Each Module Is Independent", "~2–5 min / module"))

    parts.append(
        '<section id="step5" data-step="s5">'
        + sec_head("__ICO_RH_AI__", "Step 05 · Submodule 01", "Install Models-as-a-Service (submodules/01-maas)", "s5")
        + '<p class="lede">Deploy MaaS gateway, TLS cert, OPT-125M simulator, and subscription policies.</p>'
        + pt.fold_code("Deploy &amp; verify submodules/01-maas", CMD_SUB_01_MAAS, "Bash / Kustomize")
        + '</section>'
    )

    parts.append(
        '<section id="step6" data-step="s6">'
        + sec_head("__ICO_STD_GPU__", "Step 06 · Submodule 02", "Install GPU Profile, CephFS RWX Cache &amp; Qwen3.8 NVFP4 (submodules/02-gpu)", "s6")
        + '<p class="lede">Deploy L40S HardwareProfile, CephFS RWX PVC, HF download Job, and Qwen3.8.</p>'
        + pt.fold_code("Deploy &amp; verify submodules/02-gpu", CMD_SUB_02_GPU, "Bash / Kustomize")
        + '</section>'
    )

    parts.append(
        '<section id="step7" data-step="s7">'
        + sec_head("__ICO_RH_CONNECTIVITY_LINK__", "Step 07 · Submodule 03", "Install MCP Server via Lifecycle Operator (submodules/03-mcp)", "s7")
        + '<p class="lede">Deploy the signed Red Hat <code>MCPServer</code> and verify protocol handshake.</p>'
        + pt.fold_code("Deploy &amp; verify submodules/03-mcp", CMD_SUB_03_MCP, "Bash / Kustomize")
        + '</section>'
    )

    parts.append(
        '<section id="step8" data-step="s8">'
        + sec_head("__ICO_COMP_ORCHESTRATOR__", "Step 08 · Submodule 04", "Install NeMo Guardrails &amp; Safety Rails (submodules/04-agents)", "s8")
        + '<p class="lede">Deploy <code>NemoGuardrails</code> with <code>config.yaml</code> and Colang input rails.</p>'
        + pt.fold_code("Deploy &amp; verify submodules/04-agents", CMD_SUB_04_AGENTS, "Bash / Kustomize")
        + '</section>'
    )

    parts.append(
        '<section id="step9" data-step="s9">'
        + sec_head("__ICO_STD_AI_EXP__", "Step 09 · Submodule 05", "Install Managed MLflow 3.14 (submodules/05-mlflow)", "s9")
        + '<p class="lede">Deploy managed MLflow 3.14 (always before <code>06-evalhub</code>).</p>'
        + pt.fold_code("Deploy &amp; verify submodules/05-mlflow", CMD_SUB_05_MLFLOW, "Bash / Kustomize")
        + '</section>'
    )

    parts.append(
        '<section id="step10" data-step="s10">'
        + sec_head("__ICO_STD_SCALES__", "Step 10 · Submodule 06", "Install TrustyAI EvalHub (submodules/06-evalhub)", "s10")
        + '<p class="lede">Deploy <code>EvalHub</code> (SQLite + MLflow URI) and tenant namespace <code>eval-poc</code>.</p>'
        + pt.fold_code("Deploy &amp; verify submodules/06-evalhub", CMD_SUB_06_EVALHUB, "Bash / Kustomize")
        + '</section>'
    )

    parts.append(
        '<section id="step11" data-step="s11">'
        + sec_head("__ICO_STD_DEVELOPER__", "Step 11 · Submodule 07", "Install Workbenches with CephFS RWX (submodules/07-workbenches)", "s11")
        + '<p class="lede">Deploy <code>code-server-notebook:3.5</code> with CephFS RWX storage.</p>'
        + pt.fold_code("Deploy &amp; verify submodules/07-workbenches", CMD_SUB_07_WORKBENCHES, "Bash / Kustomize")
        + '</section>'
    )

    parts.append(
        '<section id="step12" data-step="s12">'
        + sec_head("__ICO_STD_ORCHESTRATION__", "Step 12 · Submodule 08", "Expose External Models: OpenAI &amp; Claude (submodules/08-external-models)", "s12")
        + '<p class="lede">Deploy native <code>ExternalProvider</code> + <code>ExternalModel</code> CRs for OpenAI &amp; Claude with API passthrough and inject provider keys out-of-band.</p>'
        + pt.fold_code("Deploy &amp; verify submodules/08-external-models", CMD_SUB_08_EXTERNAL_MODELS, "Bash / Kustomize")
        + '</section>'
    )

    parts.append(phase_band("Phase 3 · OpenShift GitOps (Argo CD)", "Continuous Reconciliation with Sync Waves", "~5 min"))

    parts.append(
        '<section id="step13" data-step="s13">'
        + sec_head("__ICO_STD_AUTOMATION__", "Step 13 · Argo CD", "Reconcile Platform &amp; Submodules via OpenShift GitOps", "s13")
        + '<p class="lede">Attach Argo CD Applications to <code>erkerc/rhoai-poc-super-guide</code>.</p>'
        + pt.fold_code("Argo CD Application manifests (Operators + Submodules)", YAML_ARGOCD_APP, "YAML")
        + '</section>'
    )

    return "\n".join(parts)


def main() -> None:
    rail_items = [
        ("arch", "AR", "GitOps Topology"),
        ("step1", "01", "Validate Kustomize"),
        ("step2", "02", "Configure versions"),
        ("step3", "03", "Apply Operators"),
        ("step4", "04", "Dependency Gate"),
        ("step5", "05", "Sub 01 · MaaS"),
        ("step6", "06", "Sub 02 · GPU/Qwen"),
        ("step7", "07", "Sub 03 · MCP"),
        ("step8", "08", "Sub 04 · Agents"),
        ("step9", "09", "Sub 05 · MLflow"),
        ("step10", "10", "Sub 06 · EvalHub"),
        ("step11", "11", "Sub 07 · Workbench"),
        ("step12", "12", "Sub 08 · Ext LLMs"),
        ("step13", "13", "Argo CD Sync"),
    ]

    badges_html = (
        '<span class="chip v">RHOAI 3.6.0 · DSC v3 · RHCL 1.5.1</span>'
        '<span class="chip d">Kustomize + GitOps</span>'
        '<span class="chip d">3 Overlays · 8 Submodules</span>'
        '<span class="chip dark">Guide G0 · Automation</span>'
    )

    verified_html = pt.fold_note(
        "Repository Scope: gitops/",
        (
            "<ul>"
            "<li><strong>Platform Overlays:</strong> <code>gitops/overlays/poc-minimal</code>, <code>gitops/overlays/poc-gpu-full</code>, and parameterized <code>gitops/overlays/custom</code> (generated from <code>versions.env</code>).</li>"
            "<li><strong>All 8 Submodule Packages:</strong> <code>gitops/submodules/01-maas</code> through <code>gitops/submodules/08-external-models</code> — each independently applicable via <code>oc apply -k</code> or Argo CD.</li>"
            "<li><strong>Standalone Copy:</strong> Also saved directly at <code>gitops/gitops-guide.html</code>.</li>"
            "</ul>"
        ),
        kind="ok",
        hint="Expand GitOps scope",
    )

    pt.render_subguide(
        module_id="gitops",
        page_title="GitOps & Kustomize Automation Guide (Platform + 8 PoC Submodules)",
        eyebrow="Red Hat OpenShift AI 3.6 · Dedicated GitOps & Kustomize Guide (G0)",
        h1="GitOps & Kustomize Automation Guide",
        subtitle="RHOAI 3.6 (DSC v3) Kustomize overlays, versions.env channel selection, and 8 modular PoC submodules in gitops/.",
        badges_html=badges_html,
        skus=[
            ("ICO_RH_OPENSHIFT", "OpenShift 4.22"),
            ("ICO_RH_AI", "OpenShift AI 3.6.0"),
            ("ICO_RH_CONNECTIVITY_LINK", "Connectivity Link 1.5.1"),
        ],
        comps=[
            ("ICO_COMP_PLUGIN", "Kustomize v5"),
            ("ICO_STD_AUTOMATION", "Argo CD / GitOps"),
            ("ICO_COMP_OPERATOR", "3 Operator Overlays"),
            ("ICO_STD_CLUSTER", "8 Submodules"),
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

    # Also copy standalone HTML directly into gitops/gitops-guide.html
    if GITOPS_DIR.exists():
        shutil.copy2(OUT_PATH, GITOPS_COPY)
        print("COPIED STANDALONE:", GITOPS_COPY)


if __name__ == "__main__":
    main()
