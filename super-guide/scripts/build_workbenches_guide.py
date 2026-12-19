#!/usr/bin/env python3
"""Build the Red Hat AI PoC Super Guide — Module 07: Workbenches & Data Science IDEs.

Generates deliverables/rhoai-poc-super-guide/guides/workbenches-runbook.html using
shared/poc_theme.py and verifies all Red Hat brand, SVG XML, collapsed-drawer,
offline, and JS syntax checks before exiting.
"""
from __future__ import annotations

import sys
from pathlib import Path

SUPER_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SUPER_DIR / "shared"))

import poc_theme as pt  # noqa: E402

OUT_PATH = SUPER_DIR / "guides" / "workbenches-runbook.html"


def step_header(
    sec_id: str,
    step_num: str,
    kicker: str,
    title: str,
    icon_placeholder: str,
    lede: str,
    body_html: str,
) -> str:
    return f"""
<section id="{sec_id}" data-step="{step_num}">
  <div class="sec-head">
    <div class="sec-title-box">
      <div class="sec-ico"><img class="rh-ico s24" src="{icon_placeholder}" alt=""></div>
      <div>
        <div class="sec-kicker">{kicker}</div>
        <h2>{title}</h2>
      </div>
    </div>
    <label class="check-pill"><input type="checkbox"><span>Done</span></label>
  </div>
  <p class="lede">{lede}</p>
  {body_html}
</section>
"""


def phase_band(phase_kicker: str, title: str, duration: str) -> str:
    return (
        f'<div class="phase-band">'
        f'<div><div class="pk">{phase_kicker}</div><div class="pt">{title}</div></div>'
        f'<span class="pd">{duration}</span>'
        f'</div>'
    )


SVG_ARCH_WORKBENCH = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 340" role="img" aria-label="Workbench Architecture on Red Hat OpenShift AI 3.5">
  <defs>
    <marker id="wb-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#4d4d4f"/>
    </marker>
    <marker id="wb-arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#ee0000"/>
    </marker>
  </defs>

  <rect x="4" y="4" width="912" height="332" rx="8" fill="#f8f8f8" stroke="#d5d5d5" stroke-width="1"/>

  <!-- Zone Frames -->
  <rect x="204" y="20" width="194" height="300" rx="8" fill="#ffffff" stroke="#d5d5d5" stroke-dasharray="4 3"/>
  <text x="301" y="40" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#4d4d4f">INGRESS &amp; AUTHZ (3.X)</text>

  <rect x="422" y="20" width="218" height="300" rx="8" fill="#ffffff" stroke="#d5d5d5" stroke-dasharray="4 3"/>
  <text x="531" y="40" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#4d4d4f">PROJECT WORKBENCH POD</text>

  <rect x="664" y="20" width="238" height="300" rx="8" fill="#ffffff" stroke="#d5d5d5" stroke-dasharray="4 3"/>
  <text x="783" y="40" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#4d4d4f">ATTACHED RESOURCES</text>

  <!-- Connectors -->
  <line x1="170" y1="138" x2="215" y2="112" stroke="#ee0000" stroke-width="2" marker-end="url(#wb-arr-red)"/>
  <line x1="301" y1="150" x2="301" y2="187" stroke="#ee0000" stroke-width="2" marker-end="url(#wb-arr-red)"/>
  <line x1="384" y1="236" x2="433" y2="236" stroke="#ee0000" stroke-width="2" marker-end="url(#wb-arr-red)"/>
  <text x="409" y="228" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#a60000">:8888</text>

  <line x1="531" y1="150" x2="531" y2="187" stroke="#4d4d4f" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#wb-arr)"/>
  <text x="540" y="173" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">reconciles</text>

  <!-- Right-side resource bus into Workbench Pod -->
  <path d="M 678 83 L 652 83 L 652 275 L 678 275" fill="none" stroke="#4d4d4f" stroke-width="1.5"/>
  <line x1="652" y1="147" x2="678" y2="147" stroke="#4d4d4f" stroke-width="1.5"/>
  <line x1="652" y1="211" x2="678" y2="211" stroke="#4d4d4f" stroke-width="1.5"/>
  <line x1="652" y1="236" x2="629" y2="236" stroke="#4d4d4f" stroke-width="1.8" marker-end="url(#wb-arr)"/>

  <!-- Node 1: Browser Client -->
  <g class="arch-node" data-title="Browser IDE Client" data-sub="https://rh-ai.apps.&lt;domain&gt;/notebook/&lt;ns&gt;/&lt;wb&gt;" data-tip="Renders JupyterLab or code-server locally while all code execution, GPU compute, and data access stay inside the OpenShift cluster.">
    <rect x="20" y="96" width="150" height="84" rx="7" fill="#151515" stroke="#151515" stroke-width="1.5"/>
    <text x="95" y="124" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12.5" font-weight="700" fill="#ffffff">Browser IDE Client</text>
    <text x="95" y="143" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="10.5" fill="#d5d5d5">JupyterLab / code-server</text>
    <text x="95" y="162" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#f56e6e">HTTPS + WebSocket</text>
  </g>

  <!-- Node 2: OpenShift Gateway API -->
  <g class="arch-node" data-title="OpenShift Gateway API (data-science-gateway)" data-sub="openshift-ingress / HTTPRoute" data-tip="RHOAI 3.x replaces per-workbench OpenShift Routes with centralized path-based routing. The Gateway preserves the full NB_PREFIX path (/notebook/&lt;ns&gt;/&lt;wb&gt;) when forwarding requests.">
    <rect x="218" y="62" width="166" height="88" rx="7" fill="#fcebeb" stroke="#ee0000" stroke-width="1.6"/>
    <text x="301" y="90" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">data-science-gateway</text>
    <text x="301" y="109" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="10.5" fill="#4d4d4f">Gateway API / HTTPRoute</text>
    <text x="301" y="128" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#a60000">Preserves NB_PREFIX</text>
  </g>

  <!-- Node 3: kube-rbac-proxy -->
  <g class="arch-node" data-title="kube-rbac-proxy Sidecar" data-sub="3.x Pod AuthZ Sidecar" data-tip="Authenticates and authorizes incoming workbench sessions against Kubernetes RBAC. Replaces legacy 2.x oauth-proxy sidecars (migrated via rhai-cli on 2.25 -> 3.5 upgrades).">
    <rect x="218" y="190" width="166" height="92" rx="7" fill="#e8f2fc" stroke="#0066cc" stroke-width="1.5"/>
    <text x="301" y="218" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">kube-rbac-proxy</text>
    <text x="301" y="237" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="10.5" fill="#4d4d4f">Sidecar AuthZ &amp; TLS</text>
    <text x="301" y="257" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#0066cc">Replaces oauth-proxy</text>
  </g>

  <!-- Node 4: Notebook Controller -->
  <g class="arch-node" data-title="ODH Notebook Controller &amp; Webhooks" data-sub="redhat-ods-applications" data-tip="Watches kubeflow.org/v1 Notebook CRs, reconciles StatefulSet/HTTPRoute/auth sidecars, runs idle culler checks against /api/kernels, and injects MLFLOW_TRACKING_URI + MLFLOW_TRACKING_AUTH.">
    <rect x="436" y="62" width="190" height="88" rx="7" fill="#f2f2f2" stroke="#4d4d4f" stroke-width="1.5"/>
    <text x="531" y="90" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Notebook Controller</text>
    <text x="531" y="109" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="10.5" fill="#4d4d4f">kubeflow.org/v1 Notebook</text>
    <text x="531" y="128" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">Culler + MLflow Webhook</text>
  </g>

  <!-- Node 5: Workbench Container -->
  <g class="arch-node" data-title="Workbench IDE Container" data-sub="Port 8888 · USER 1001 · /opt/app-root/src" data-tip="Runs JupyterLab (PyTorch, CUDA, ROCm, TrustyAI, Standard, Minimal) or code-server. Exposes GET ${NB_PREFIX}/api for readiness/liveness probes and mounts /dev/shm for PyTorch DataLoaders.">
    <rect x="436" y="190" width="190" height="92" rx="7" fill="#edf7e9" stroke="#3e8635" stroke-width="1.8"/>
    <text x="531" y="218" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Workbench Container</text>
    <text x="531" y="237" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="10.5" fill="#2e6b24">JupyterLab / code-server</text>
    <text x="531" y="257" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#2e6b24">USER 1001 · /opt/app-root/src</text>
  </g>

  <!-- Node 6: HardwareProfile -->
  <g class="arch-node" data-title="HardwareProfile (GA in 3.5)" data-sub="infrastructure.opendatahub.io/v1" data-tip="Defines CPU, memory, and accelerator bounds (e.g. NVidia GPU L40s 48GB via nvidia.com/gpu), nodeSelectors, per-profile tolerations, or Kueue LocalQueue routing.">
    <rect x="678" y="56" width="210" height="54" rx="6" fill="#fef0eb" stroke="#f0561d" stroke-width="1.5"/>
    <text x="783" y="77" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">HardwareProfile</text>
    <text x="783" y="95" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#b83d10">L40s 48GB · Tolerations · Kueue</text>
  </g>

  <!-- Node 7: Cluster Storage PVC -->
  <g class="arch-node" data-title="Persistent Cluster Storage (PVC)" data-sub="Mounted at /opt/app-root/src ($HOME)" data-tip="Persists notebooks, Git repos, and local packages across restarts. Use RWO for private workbenches (default) or RWX only when multiple workbenches must share datasets.">
    <rect x="678" y="120" width="210" height="54" rx="6" fill="#f2f2f2" stroke="#4d4d4f" stroke-width="1.4"/>
    <text x="783" y="141" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">Cluster Storage PVC</text>
    <text x="783" y="159" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">RWO Private / RWX Shared</text>
  </g>

  <!-- Node 8: Trusted CA Bundle -->
  <g class="arch-node" data-title="Enterprise CA Trust (odh-trusted-ca-bundle)" data-sub="/etc/pki/tls/custom-certs/ca-bundle.crt" data-tip="Maintained by the RHOAI Operator across non-reserved namespaces. Auto-wires SSL_CERT_FILE, REQUESTS_CA_BUNDLE, PIP_CERT, GIT_SSL_CAINFO, and KF_PIPELINES_SSL_SA_CERTS.">
    <rect x="678" y="184" width="210" height="54" rx="6" fill="#e6f6f8" stroke="#0097a7" stroke-width="1.5"/>
    <text x="783" y="205" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">odh-trusted-ca-bundle</text>
    <text x="783" y="223" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#006064">SSL_CERT_FILE + PIP_CERT</text>
  </g>

  <!-- Node 9: Connections & Secrets -->
  <g class="arch-node" data-title="Connections &amp; Existing Secrets" data-sub="envFrom (Connections) + secretKeyRef (Existing)" data-tip="Reusable S3/OCI/URI connections attach via opendatahub.io/connections (envFrom). Platform-managed Opaque Secrets attach selectively via Existing secret (secretKeyRef) without exposing values in the UI.">
    <rect x="678" y="248" width="210" height="54" rx="6" fill="#e8f2fc" stroke="#0066cc" stroke-width="1.4"/>
    <text x="783" y="269" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">Connections &amp; Secrets</text>
    <text x="783" y="287" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#0066cc">S3 / OCI / URI + Opaque Keys</text>
  </g>
</svg>
"""


SVG_ARCH_POC_FLOW = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 350" role="img" aria-label="Custom Workbench Image Pipeline and End-to-End Developer PoC Workflow">
  <defs>
    <marker id="pf-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#4d4d4f"/>
    </marker>
    <marker id="pf-arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#ee0000"/>
    </marker>
  </defs>

  <rect x="4" y="4" width="912" height="342" rx="8" fill="#f8f8f8" stroke="#d5d5d5" stroke-width="1"/>

  <!-- Swimlane Header 1 -->
  <rect x="16" y="16" width="888" height="114" rx="7" fill="#ffffff" stroke="#d5d5d5" stroke-dasharray="4 3"/>
  <text x="28" y="34" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#a60000">1. CUSTOM WORKBENCH IMAGE PIPELINE (UBI9 -&gt; IMAGESTREAM)</text>

  <!-- Top Row Arrows -->
  <line x1="224" y1="82" x2="245" y2="82" stroke="#4d4d4f" stroke-width="1.8" marker-end="url(#pf-arr)"/>
  <line x1="448" y1="82" x2="469" y2="82" stroke="#4d4d4f" stroke-width="1.8" marker-end="url(#pf-arr)"/>
  <line x1="672" y1="82" x2="693" y2="82" stroke="#4d4d4f" stroke-width="1.8" marker-end="url(#pf-arr)"/>

  <!-- Top Row Nodes -->
  <g class="arch-node" data-title="UBI9 / RHOAI Base Containerfile" data-sub="USER 1001 · NB_PREFIX · /api" data-tip="Start FROM a default RHOAI ImageStream digest (recommended) or UBI9 Python base. Keep ownership 1001:0, never bake artifacts into /opt/app-root/src, and expose ${NB_PREFIX}/api + /api/kernels.">
    <rect x="24" y="46" width="200" height="72" rx="6" fill="#f2f2f2" stroke="#4d4d4f" stroke-width="1.5"/>
    <text x="124" y="72" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">UBI9 Containerfile</text>
    <text x="124" y="90" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="10.5" fill="#4d4d4f">RHOAI Base or UBI9 Python</text>
    <text x="124" y="106" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">USER 1001 · NB_PREFIX</text>
  </g>

  <g class="arch-node" data-title="Podman or OpenShift BuildConfig" data-sub="Multi-stage · Chained RUN" data-tip="Build locally with podman build or in-cluster via OpenShift BuildConfig. Chain RUN layers and use multi-stage builds to keep image pulls fast on GPU worker nodes.">
    <rect x="248" y="46" width="200" height="72" rx="6" fill="#f2f2f2" stroke="#4d4d4f" stroke-width="1.5"/>
    <text x="348" y="72" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Podman / BuildConfig</text>
    <text x="348" y="90" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="10.5" fill="#4d4d4f">Multi-stage Image Build</text>
    <text x="348" y="106" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">fix-permissions /opt/app-root</text>
  </g>

  <g class="arch-node" data-title="Quay.io or Internal Registry" data-sub="Pinned @sha256 or Version Tag" data-tip="Push built images to Quay.io, an enterprise registry, or OpenShift Internal Registry. Configure pull secrets or OCI connections for private repositories.">
    <rect x="472" y="46" width="200" height="72" rx="6" fill="#e8f2fc" stroke="#0066cc" stroke-width="1.5"/>
    <text x="572" y="72" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Container Registry</text>
    <text x="572" y="90" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="10.5" fill="#4d4d4f">Quay.io / Internal Registry</text>
    <text x="572" y="106" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#0066cc">Pinned Tag / Digest</text>
  </g>

  <g class="arch-node" data-title="OpenShift ImageStream CR" data-sub="redhat-ods-applications or Project-Scoped" data-tip="Requires label opendatahub.io/notebook-image: 'true' plus display-name/software/package annotations. Run oc import-image --confirm to populate status.tags for the dashboard.">
    <rect x="696" y="46" width="200" height="72" rx="6" fill="#fcebeb" stroke="#ee0000" stroke-width="1.6"/>
    <text x="796" y="72" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">ImageStream CR</text>
    <text x="796" y="90" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="10.5" fill="#4d4d4f">Global or Project-Scoped</text>
    <text x="796" y="106" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#a60000">notebook-image: "true"</text>
  </g>

  <!-- Connector: ImageStream -> Project Workbench -->
  <path d="M 796 118 L 796 146 L 460 146 L 460 165" fill="none" stroke="#ee0000" stroke-width="2" marker-end="url(#pf-arr-red)"/>
  <text x="628" y="141" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#a60000">oc import-image -&gt; selectable in Create Workbench</text>

  <!-- Middle Hub: Project Workbench -->
  <g class="arch-node" data-title="Project Workbench Pod (Developer Cockpit)" data-sub="Auto-injected CA Bundle + MLflow Webhook Env" data-tip="Launches with the custom or default image, trusted enterprise CAs mounted at /etc/pki/tls/custom-certs/ca-bundle.crt, and MLFLOW_TRACKING_URI + MLFLOW_TRACKING_AUTH=kubernetes-namespaced auto-injected.">
    <rect x="210" y="168" width="500" height="62" rx="7" fill="#151515" stroke="#ee0000" stroke-width="1.8"/>
    <text x="460" y="193" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="#ffffff">Project Workbench Pod (JupyterLab / code-server)</text>
    <text x="460" y="214" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="#f56e6e">odh-trusted-ca-bundle  ·  MLFLOW_TRACKING_URI (auto)  ·  S3 / OCI Connections</text>
  </g>

  <!-- Fan-out Bus to PoC Stack -->
  <line x1="460" y1="230" x2="460" y2="250" stroke="#4d4d4f" stroke-width="1.8"/>
  <line x1="124" y1="250" x2="796" y2="250" stroke="#4d4d4f" stroke-width="1.8"/>
  <line x1="124" y1="250" x2="124" y2="269" stroke="#4d4d4f" stroke-width="1.8" marker-end="url(#pf-arr)"/>
  <line x1="348" y1="250" x2="348" y2="269" stroke="#4d4d4f" stroke-width="1.8" marker-end="url(#pf-arr)"/>
  <line x1="572" y1="250" x2="572" y2="269" stroke="#4d4d4f" stroke-width="1.8" marker-end="url(#pf-arr)"/>
  <line x1="796" y1="250" x2="796" y2="269" stroke="#4d4d4f" stroke-width="1.8" marker-end="url(#pf-arr)"/>

  <!-- Bottom Row: 4 PoC Stack Integrations -->
  <g class="arch-node" data-title="MaaS AI Gateway (Models-as-a-Service)" data-sub="POST /v1/chat/completions" data-tip="Governed OpenAI-compatible inference endpoint authenticated with a MaaS API key (Bearer token) and rate-limited via Authorino + Limitador.">
    <rect x="24" y="272" width="200" height="62" rx="6" fill="#fcebeb" stroke="#ee0000" stroke-width="1.5"/>
    <text x="124" y="294" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">MaaS AI Gateway</text>
    <text x="124" y="311" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#a60000">/v1/chat/completions</text>
    <text x="124" y="325" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#4d4d4f">Bearer API Key + TLS Trust</text>
  </g>

  <g class="arch-node" data-title="MLflow Tracking &amp; Model Registry" data-sub="1:1 Project Workspace Isolation" data-tip="Zero-config SDK tracking from workbenches via kubernetes-namespaced auth plugin using the pod ServiceAccount token. Logs metrics, parameters, prompts, and LLM traces.">
    <rect x="248" y="272" width="200" height="62" rx="6" fill="#edf7e9" stroke="#3e8635" stroke-width="1.5"/>
    <text x="348" y="294" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">MLflow Tracking</text>
    <text x="348" y="311" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#2e6b24">kubernetes-namespaced</text>
    <text x="348" y="325" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#4d4d4f">Traces, Runs &amp; Prompts</text>
  </g>

  <g class="arch-node" data-title="EvalHub LLM Evaluation Service" data-sub="POST /api/v1/evaluations/jobs" data-tip="Submit lm_evaluation_harness, garak, or guidellm benchmark jobs directly from Python via eval-hub-sdk (SyncEvalHubClient) with X-Tenant namespace isolation and MLflow result logging.">
    <rect x="472" y="272" width="200" height="62" rx="6" fill="#fef0eb" stroke="#f0561d" stroke-width="1.5"/>
    <text x="572" y="294" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">EvalHub Service</text>
    <text x="572" y="311" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#b83d10">SyncEvalHubClient</text>
    <text x="572" y="325" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#4d4d4f">X-Tenant + Benchmarks</text>
  </g>

  <g class="arch-node" data-title="MCP Servers, OGX &amp; S3 Object Storage" data-sub="Agent Tools · RAG · Datasets" data-tip="Consume S3 buckets via injected AWS_* connection vars, query internal OGX/RAG endpoints, and test MCP tool servers from notebooks before promoting to production agents.">
    <rect x="696" y="272" width="200" height="62" rx="6" fill="#e6f6f8" stroke="#0097a7" stroke-width="1.5"/>
    <text x="796" y="294" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">MCP, OGX &amp; S3</text>
    <text x="796" y="311" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#006064">Tools · RAG · Buckets</text>
    <text x="796" y="325" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#4d4d4f">End-to-End PoC Ecosystem</text>
  </g>
</svg>
"""


# ---- Code & Manifest Snippets ----

CODE_PROJECT_SETUP_INLINE = """oc new-project ai-poc-dev
oc label namespace ai-poc-dev opendatahub.io/dashboard=true
# Optional: enable Red Hat build of Kueue scheduling for this project
oc label namespace ai-poc-dev kueue.openshift.io/managed=true"""

CODE_PROJECT_RBAC = """# 1. Create a Data Science Project visible in the OpenShift AI dashboard
oc new-project ai-poc-dev \\
  --display-name="AI PoC Workbench Dev" \\
  --description="RHOAI 3.5 workbench & end-to-end PoC project"
oc label namespace ai-poc-dev opendatahub.io/dashboard=true

# 2. Optional: opt the namespace into Kueue queue-based scheduling and EvalHub tenancy
oc label namespace ai-poc-dev kueue.openshift.io/managed=true
oc label namespace ai-poc-dev evalhub.trustyai.opendatahub.io/tenant=""

# 3. Grant project contributor access (includes secrets list for Existing secret dropdown
#    and aggregates pending-workloads-lq-viewer-role for Kueue queue position display)
oc policy add-role-to-user edit <username> -n ai-poc-dev

# 4. Verify namespace labels and OpenShift AI user group membership
oc get namespace ai-poc-dev --show-labels
oc get group rhods-users -o yaml"""

CODE_CONNECTIONS_YAML = """# --- S3-compatible object storage connection (Connections API v3.5) ---
apiVersion: v1
kind: Secret
metadata:
  name: poc-s3-datasets
  namespace: ai-poc-dev
  annotations:
    opendatahub.io/connection-type-protocol: "s3"
    openshift.io/display-name: "PoC S3 Datasets & Artifacts"
type: Opaque
stringData:
  AWS_S3_ENDPOINT: "https://minio-api.apps.<cluster-domain>"
  AWS_S3_BUCKET: "ai-poc-artifacts"
  AWS_DEFAULT_REGION: "us-east-1"
  AWS_ACCESS_KEY_ID: "<project-scoped-access-key>"
  AWS_SECRET_ACCESS_KEY: "<project-scoped-secret-key>"
---
# --- OCI-compliant registry connection (push/pull custom artifacts or models) ---
apiVersion: v1
kind: Secret
metadata:
  name: poc-oci-registry
  namespace: ai-poc-dev
  annotations:
    opendatahub.io/connection-type-protocol: "oci"
    openshift.io/display-name: "PoC Quay OCI Registry"
type: kubernetes.io/dockerconfigjson
data:
  # echo -n '{"auths":{"quay.io":{"auth":"<base64(user:pass)>"}}}' | base64 -w0
  .dockerconfigjson: "<base64-dockerconfigjson>"
  # echo -n 'https://quay.io/my-org' | base64 -w0
  OCI_HOST: "<base64-registry-url>"
---
# --- External Opaque Secret eligible for the 'Existing secret' workbench dropdown ---
# Eligibility rules: type=Opaque, NO connection-type annotations, NO opendatahub.io/dashboard=true label
apiVersion: v1
kind: Secret
metadata:
  name: poc-maas-credentials
  namespace: ai-poc-dev
type: Opaque
stringData:
  MAAS_BASE_URL: "https://maas.apps.<cluster-domain>/v1"
  MAAS_API_KEY: "<maas-api-key>"
  MAAS_MODEL_ID: "RedHatAI/Qwen3-8B-FP8-dynamic"
  EVALHUB_URL: "https://evalhub-evalhub.apps.<cluster-domain>"
---
# Verify eligible Existing secrets in the project namespace:
# oc get secrets -n ai-poc-dev --field-selector type=Opaque"""

CODE_HARDWARE_PROFILE = """# HardwareProfile (GA in RHOAI 3.5 — API: infrastructure.opendatahub.io/v1)
# Apply to redhat-ods-applications for global use, or to ai-poc-dev for project-scoped use.
apiVersion: infrastructure.opendatahub.io/v1
kind: HardwareProfile
metadata:
  name: nvidia-gpu-l40s-48gb
  namespace: redhat-ods-applications
  annotations:
    opendatahub.io/display-name: "NVidia GPU L40s 48GB"
    opendatahub.io/description: "Single or multi-L40s GPU profile for LLM workbenches and serving"
    opendatahub.io/disabled: "false"
spec:
  identifiers:
    - displayName: CPU
      identifier: cpu
      resourceType: CPU
      minCount: "2"
      defaultCount: "4"
      maxCount: "16"
    - displayName: Memory
      identifier: memory
      resourceType: Memory
      minCount: "8Gi"
      defaultCount: "24Gi"
      maxCount: "128Gi"
    - displayName: NVIDIA L40s GPU
      identifier: nvidia.com/gpu
      resourceType: Accelerator
      minCount: 1
      defaultCount: 1
      maxCount: 4
  scheduling:
    type: Node   # Change to "Queue" + localQueueName for Kueue-managed projects
    node:
      nodeSelector:
        nvidia.com/gpu.product: "NVIDIA-L40S"
      tolerations:
        - key: nvidia.com/gpu
          operator: Exists
          effect: NoSchedule"""

CODE_PROJECT_SCOPED = """# 1. Confirm project-scoped resources are enabled in OdhDashboardConfig
oc get odhdashboardconfig odh-dashboard-config -n redhat-ods-applications \\
  -o jsonpath='{.spec.dashboardConfig.disableProjectScoped}{"\\n"}'
# Expected: false (or empty)

# 2. Export a global HardwareProfile or ImageStream from redhat-ods-applications
#    and re-scope it to a single Data Science Project (ai-poc-dev)
oc get hardwareprofile nvidia-gpu-l40s-48gb -n redhat-ods-applications -o yaml \\
  | sed 's/namespace: redhat-ods-applications/namespace: ai-poc-dev/' \\
  | sed 's/name: nvidia-gpu-l40s-48gb/name: poc-l40s-48gb/' \\
  | yq 'del(.metadata.uid, .metadata.resourceVersion, .metadata.creationTimestamp, .status)' \\
  | oc apply -f -

# 3. Verify project-scoped visibility (appears under 'Project-scoped' subheading in UI)
oc get hardwareprofiles,imagestreams -n ai-poc-dev"""

CODE_NOTEBOOK_CR = """# Declarative kubeflow.org/v1 Notebook CR (RHOAI 3.5)
# Note: Prefer creating via the RHOAI 3.5 dashboard first to inspect exact cluster-injected
# annotations, then export clean GitOps YAML. In 3.5, kube-rbac-proxy + Gateway API
# replace 2.x oauth-proxy + OpenShift Routes.
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: poc-workbench-pvc
  namespace: ai-poc-dev
spec:
  accessModes:
    - ReadWriteOnce   # Use ReadWriteMany only when multiple workbenches share one volume
  resources:
    requests:
      storage: 20Gi
---
apiVersion: kubeflow.org/v1
kind: Notebook
metadata:
  name: poc-workbench
  namespace: ai-poc-dev
  annotations:
    openshift.io/display-name: "PoC Workbench (PyTorch + L40s)"
    openshift.io/description: "End-to-end MaaS, MLflow, and EvalHub dev environment"
    opendatahub.io/image-display-name: "PyTorch"
    notebooks.opendatahub.io/last-image-selection: "pytorch:2025.2"
    opendatahub.io/connections: "ai-poc-dev/poc-s3-datasets"
    # RHOAI 3.x auth model uses kube-rbac-proxy + data-science-gateway HTTPRoute.
    # (Legacy 2.x used notebooks.opendatahub.io/inject-oauth; verify with `oc get notebook -o yaml`
    # on your cluster if migrating 2.x manifests.)
    notebooks.opendatahub.io/inject-auth: "true"
  labels:
    # Required only when namespace has kueue.openshift.io/managed=true:
    # kueue.x-k8s.io/queue-name: "default-local-queue"
    app: poc-workbench
spec:
  template:
    spec:
      enableServiceLinks: false
      containers:
        - name: poc-workbench
          image: image-registry.openshift-image-registry.svc:5000/redhat-ods-applications/pytorch:2025.2
          imagePullPolicy: Always
          workingDir: /opt/app-root/src
          ports:
            - containerPort: 8888
              name: notebook-port
              protocol: TCP
          resources:
            requests:
              cpu: "4"
              memory: 24Gi
              nvidia.com/gpu: "1"
            limits:
              cpu: "8"
              memory: 32Gi
              nvidia.com/gpu: "1"
          env:
            - name: NOTEBOOK_ARGS
              value: >-
                --ServerApp.port=8888
                --ServerApp.token=''
                --ServerApp.password=''
                --ServerApp.base_url=/notebook/ai-poc-dev/poc-workbench
                --ServerApp.quit_button=False
            - name: SSL_CERT_FILE
              value: /etc/pki/tls/custom-certs/ca-bundle.crt
            - name: REQUESTS_CA_BUNDLE
              value: /etc/pki/tls/custom-certs/ca-bundle.crt
            - name: PIP_CERT
              value: /etc/pki/tls/custom-certs/ca-bundle.crt
            - name: GIT_SSL_CAINFO
              value: /etc/pki/tls/custom-certs/ca-bundle.crt
            - name: KF_PIPELINES_SSL_SA_CERTS
              value: /etc/pki/tls/custom-certs/ca-bundle.crt
            - name: MAAS_BASE_URL
              valueFrom:
                secretKeyRef:
                  name: poc-maas-credentials
                  key: MAAS_BASE_URL
            - name: MAAS_API_KEY
              valueFrom:
                secretKeyRef:
                  name: poc-maas-credentials
                  key: MAAS_API_KEY
          envFrom:
            - secretRef:
                name: poc-s3-datasets
          livenessProbe:
            httpGet:
              path: /notebook/ai-poc-dev/poc-workbench/api
              port: notebook-port
              scheme: HTTP
            initialDelaySeconds: 10
            periodSeconds: 5
            timeoutSeconds: 1
            failureThreshold: 3
          readinessProbe:
            httpGet:
              path: /notebook/ai-poc-dev/poc-workbench/api
              port: notebook-port
              scheme: HTTP
            initialDelaySeconds: 10
            periodSeconds: 5
            timeoutSeconds: 1
            failureThreshold: 3
          volumeMounts:
            - name: poc-workbench-pvc
              mountPath: /opt/app-root/src
            - name: shm
              mountPath: /dev/shm
            - name: trusted-ca
              mountPath: /etc/pki/tls/custom-certs/ca-bundle.crt
              subPath: ca-bundle.crt
              readOnly: true
      volumes:
        - name: poc-workbench-pvc
          persistentVolumeClaim:
            claimName: poc-workbench-pvc
        - name: shm
          emptyDir:
            medium: Memory
        - name: trusted-ca
          configMap:
            name: workbench-trusted-ca-bundle
            optional: true
            items:
              - key: ca-bundle.crt
                path: ca-bundle.crt

# --- CLI lifecycle operations ---
# Verify Notebook & Gateway HTTPRoute:
#   oc describe notebook poc-workbench -n ai-poc-dev
#   oc get httproute -n ai-poc-dev
# Stop workbench via CLI (scales pod to 0, preserves PVC):
#   oc annotate notebook poc-workbench -n ai-poc-dev \\
#     "kubeflow-resource-stopped=$(date -u +%Y-%m-%dT%H:%M:%SZ)" --overwrite
# Start workbench again via CLI:
#   oc annotate notebook poc-workbench -n ai-poc-dev kubeflow-resource-stopped-"""

CODE_IDLE_CULLING = """# Verify idle workbench culling configuration (configured in Dashboard:
# Settings -> Cluster settings -> Idle workbench timeout)
oc get configmap notebook-controller-culler-config -n redhat-ods-applications -o yaml

# Example ConfigMap data (stops idle workbenches after 120 min, checked every 5 min):
# apiVersion: v1
# kind: ConfigMap
# metadata:
#   name: notebook-controller-culler-config
#   namespace: redhat-ods-applications
# data:
#   ENABLE_CULLING: "true"
#   IDLENESS_CHECK_PERIOD: "5"
#   CULL_IDLE_TIME: "120"

# Verify custom or default image responds to culler endpoints inside the pod:
oc exec -n ai-poc-dev poc-workbench-0 -c poc-workbench -- \\
  sh -c 'curl -s "http://localhost:8888${NB_PREFIX}/api/kernels" && echo "" && curl -s "http://localhost:8888${NB_PREFIX}/api/terminals"'"""

CODE_CUSTOM_CONTAINERFILE = """# ==============================================================================
# Option A (Recommended): Extend a default RHOAI 3.5 workbench image by digest
# Discover digest: oc get is pytorch -n redhat-ods-applications -o yaml
# ==============================================================================
FROM quay.io/modh/odh-pytorch-notebook@sha256:<pinned-digest-from-imagestream>

# Optional OS packages (requires active RHEL subscription on build host)
USER 0
RUN dnf install -y --setopt=tsflags=nodocs jq graphviz && \\
    dnf -y clean all --enablerepo=*

# Switch back to non-root USER 1001 (OpenShift runs arbitrary UID with GID 0)
USER 1001
WORKDIR /opt/app-root/src

# Never bake files into /opt/app-root/src ($HOME) — the PVC mounts over it at runtime.
# Bake dependencies into system Python site-packages instead:
COPY --chown=1001:0 requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt && \\
    rm -f /tmp/requirements.txt && \\
    chmod -R g+w /opt/app-root/lib/python3.*/site-packages && \\
    fix-permissions /opt/app-root -P

# ==============================================================================
# Build & Push (Podman)
# ==============================================================================
# podman build -t quay.io/<org>/poc-ai-workbench:3.5.0 -f Containerfile .
# podman push quay.io/<org>/poc-ai-workbench:3.5.0

# ==============================================================================
# Option B (Own UBI9 Base): Required NGINX reverse-proxy snippet for Gateway API
# Only needed if your custom IDE cannot natively serve from ${NB_PREFIX}.
# ==============================================================================
# location ${NB_PREFIX} {
#     return 302 $custom_scheme://$http_host${NB_PREFIX}/myapp/;
# }
# location = ${NB_PREFIX}/api {
#     return 302 ${NB_PREFIX}/myapp/healthz/;
#     access_log off;
# }
# location ${NB_PREFIX}/myapp/ {
#     rewrite ^${NB_PREFIX}/myapp/(.*)$ /$1 break;
#     proxy_pass http://localhost:8080/;
#     proxy_http_version 1.1;
#     proxy_set_header Upgrade $http_upgrade;
#     proxy_set_header Connection $connection_upgrade;
#     proxy_read_timeout 20d;
# }"""

CODE_IMAGESTREAM_CR = """# Register custom workbench image in redhat-ods-applications (global)
# or in a single project namespace (project-scoped)
apiVersion: image.openshift.io/v1
kind: ImageStream
metadata:
  name: poc-ai-workbench
  namespace: redhat-ods-applications
  labels:
    app.kubernetes.io/created-by: byon
    opendatahub.io/dashboard: "true"
    opendatahub.io/notebook-image: "true"   # REQUIRED: makes image selectable in dashboard
  annotations:
    opendatahub.io/notebook-image-name: "PoC AI Stack Workbench (MaaS + MLflow + EvalHub)"
    opendatahub.io/notebook-image-desc: "UBI9 PyTorch workbench with openai, mlflow, and eval-hub-sdk"
    opendatahub.io/recommended-accelerators: '["nvidia.com/gpu"]'
spec:
  lookupPolicy:
    local: true
  tags:
    - name: "3.5.0"
      annotations:
        opendatahub.io/notebook-software: '[{"name":"Python","version":"v3.11"},{"name":"PyTorch","version":"2.5"}]'
        opendatahub.io/notebook-python-dependencies: '[{"name":"openai","version":"1.x"},{"name":"mlflow","version":"3.x"},{"name":"eval-hub-sdk","version":"0.4"}]'
        opendatahub.io/workbench-image-recommended: "true"
      from:
        kind: DockerImage
        name: "quay.io/<org>/poc-ai-workbench:3.5.0"
      importPolicy:
        importMode: Legacy
      referencePolicy:
        type: Source

# Apply AND import so status.tags is populated (required by the RHOAI dashboard):
#   oc apply -f notebook-image-stream.yaml
#   oc import-image poc-ai-workbench:3.5.0 -n redhat-ods-applications --confirm
#   oc describe imagestream poc-ai-workbench -n redhat-ods-applications"""

CODE_CA_VERIFY_INLINE = """oc exec -n ai-poc-dev poc-workbench-0 -c poc-workbench -- \\
  sh -c 'env | grep -E "SSL_CERT_FILE|REQUESTS_CA_BUNDLE|PIP_CERT|GIT_SSL_CAINFO|KF_PIPELINES_SSL_SA_CERTS" \\
  && head -n 2 /etc/pki/tls/custom-certs/ca-bundle.crt'"""

CODE_CA_CONFIG = """# 1. Confirm DSCI trustedCABundle managementState is Managed (default on fresh 3.5 installs)
oc get dscinitialization default-dsci -o jsonpath='{.spec.trustedCABundle}{"\\n"}'

# 2. Option A: Add enterprise root CA to cluster-wide OpenShift Proxy CA bundle (trusted everywhere)
oc create configmap user-ca-bundle -n openshift-config \\
  --from-file=ca-bundle.crt=./enterprise-root-ca.pem --dry-run=client -o yaml | oc apply -f -
oc patch proxy/cluster --type=merge -p '{"spec":{"trustedCA":{"name":"user-ca-bundle"}}}'

# 2. Option B: Scope custom CA to RHOAI only via DSCI customCABundle
#    (populates odh-ca-bundle.crt inside odh-trusted-ca-bundle in every non-reserved namespace)
oc patch dscinitialization default-dsci --type=merge -p "{
  \\"spec\\": {
    \\"trustedCABundle\\": {
      \\"managementState\\": \\"Managed\\",
      \\"customCABundle\\": \\"$(awk '{printf "%s\\\\n", $0}' enterprise-root-ca.pem)\\"
    }
  }
}"

# 3. Verify propagation into the Data Science Project namespace
oc get configmap odh-trusted-ca-bundle -n ai-poc-dev -o jsonpath='{.metadata.labels}{"\\n"}'
oc get configmap odh-trusted-ca-bundle -n ai-poc-dev -o jsonpath='{.data}' | grep -oE 'ca-bundle\\.crt|odh-ca-bundle\\.crt'

# 4. IMPORTANT: Workbenches created BEFORE CA configuration must be restarted to mount updated certs
oc annotate notebook poc-workbench -n ai-poc-dev \\
  "kubeflow-resource-stopped=$(date -u +%Y-%m-%dT%H:%M:%SZ)" --overwrite
oc annotate notebook poc-workbench -n ai-poc-dev kubeflow-resource-stopped-"""

CODE_MLFLOW_ENV_INLINE = """oc exec -n ai-poc-dev poc-workbench-0 -c poc-workbench -- env | grep MLFLOW
# Expected:
#   MLFLOW_TRACKING_URI=https://rh-ai.apps.<cluster-domain>/mlflow
#   MLFLOW_K8S_INTEGRATION=true
#   MLFLOW_TRACKING_AUTH=kubernetes-namespaced"""

CODE_POC_NOTEBOOK = """# ==============================================================================
# Run inside a JupyterLab or code-server notebook on RHOAI 3.5
# Pre-req packages: pip install openai mlflow "eval-hub-sdk[client]" boto3
# TLS trust: REQUESTS_CA_BUNDLE & SSL_CERT_FILE are pre-wired to enterprise CAs
# ==============================================================================
import os
import time
import mlflow
from openai import OpenAI
from evalhub.client import SyncEvalHubClient
from evalhub.models import JobSubmissionRequest, ModelConfig, BenchmarkConfig

NAMESPACE = open("/var/run/secrets/kubernetes.io/serviceaccount/namespace").read().strip()
SA_TOKEN = open("/var/run/secrets/kubernetes.io/serviceaccount/token").read().strip()

MAAS_BASE_URL = os.environ["MAAS_BASE_URL"]      # e.g. https://maas.apps.<domain>/v1
MAAS_API_KEY = os.environ["MAAS_API_KEY"]        # Issued via MaaS API Keys / subscription
MAAS_MODEL_ID = os.environ["MAAS_MODEL_ID"]      # e.g. RedHatAI/Qwen3-8B-FP8-dynamic
EVALHUB_URL = os.environ["EVALHUB_URL"]          # e.g. https://evalhub-evalhub.apps.<domain>

# --- 1. Verify zero-config MLflow webhook injection (1:1 project -> workspace) ---
assert os.environ.get("MLFLOW_TRACKING_URI"), "MLFLOW_TRACKING_URI missing — restart workbench after Gateway is Ready"
assert os.environ.get("MLFLOW_TRACKING_AUTH") == "kubernetes-namespaced"
mlflow.set_experiment("poc-workbench-e2e")
mlflow.openai.autolog()  # Captures chat completion traces automatically into this project's MLflow workspace

# --- 2. Call MaaS governed inference endpoint & log metrics + trace to MLflow ---
client = OpenAI(base_url=MAAS_BASE_URL, api_key=MAAS_API_KEY)
prompt = "Summarize in two bullets how OpenShift AI workbenches integrate with MaaS and MLflow."

with mlflow.start_run(run_name="maas-smoke-check") as run:
    t0 = time.perf_counter()
    resp = client.chat.completions.create(
        model=MAAS_MODEL_ID,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=160,
        temperature=0.2,
    )
    latency_ms = (time.perf_counter() - t0) * 1000.0
    answer = resp.choices[0].message.content
    mlflow.log_params({"model": MAAS_MODEL_ID, "namespace": NAMESPACE})
    mlflow.log_metrics({
        "latency_ms": round(latency_ms, 1),
        "completion_tokens": resp.usage.completion_tokens,
    })
    print(f"[MaaS OK] {latency_ms:.0f} ms | MLflow Run: {run.info.run_id}\\n{answer}")

# --- 3. Trigger an EvalHub benchmark job from the same workbench ---
eval_client = SyncEvalHubClient(
    base_url=EVALHUB_URL,
    tenant=NAMESPACE,
    token=SA_TOKEN,
)
eval_job = eval_client.jobs.create(
    JobSubmissionRequest(
        name="poc-workbench-eval",
        model=ModelConfig(url=MAAS_BASE_URL, name=MAAS_MODEL_ID),
        benchmarks=[
            BenchmarkConfig(provider_id="lm_evaluation_harness", benchmark_id="mmlu"),
        ],
    )
)
print(f"[EvalHub OK] Submitted job {eval_job.resource.id} (state={eval_job.status.state})")"""

CODE_POC_VERIFY_CLI = """# 1. Verify MLflow RoleBinding & tracking connectivity for the project
oc get rolebindings -n ai-poc-dev | grep mlflow

# 2. Verify EvalHub job status via REST API (using project ServiceAccount token)
TOKEN=$(oc create token default -n ai-poc-dev)
EVALHUB_URL="https://$(oc get route evalhub -n evalhub -o jsonpath='{.spec.host}')"
curl -s -H "Authorization: Bearer $TOKEN" -H "X-Tenant: ai-poc-dev" \\
  "$EVALHUB_URL/api/v1/evaluations/jobs" | jq '.items[] | {id: .resource.id, name: .name, state: .status.state}'

# 3. Verify S3 connection credentials inside the workbench pod
oc exec -n ai-poc-dev poc-workbench-0 -c poc-workbench -- \\
  python3 -c 'import os, boto3; s3=boto3.client("s3", endpoint_url=os.environ["AWS_S3_ENDPOINT"]); print([b["Name"] for b in s3.list_buckets()["Buckets"]])'"""

CODE_TRIAGE_SNAPSHOT = """# === RHOAI 3.5 Workbench & Dashboard Rapid Triage Snapshot ===
PROJECT="ai-poc-dev"
WORKBENCH="poc-workbench"

# 1. Dashboard config & DSC v2 reality check (never trust DSC v1 view!)
oc get odhdashboardconfig odh-dashboard-config -n redhat-ods-applications \\
  -o jsonpath='{.spec.dashboardConfig}' | jq
oc get datasciencecluster.v2.datasciencecluster.opendatahub.io default-dsc \\
  -o jsonpath='{.status.conditions}' | jq '.[] | select(.status!="True")'

# 2. Gateway API & Workbench HTTPRoute health
oc get gateway data-science-gateway -n openshift-ingress
oc get httproute -n "$PROJECT" -o wide

# 3. Notebook CR, Pod containers (workbench + kube-rbac-proxy), and recent Events
oc get notebook "$WORKBENCH" -n "$PROJECT" -o wide
oc get pods -n "$PROJECT" -l "notebook-name=$WORKBENCH" -o wide
oc get events -n "$PROJECT" --sort-by='.lastTimestamp' | tail -n 25

# 4. Probe health endpoint inside container + inspect PVC usage & Trash folder
POD=$(oc get pods -n "$PROJECT" -l "notebook-name=$WORKBENCH" -o jsonpath='{.items[0].metadata.name}')
oc exec -n "$PROJECT" "$POD" -c "$WORKBENCH" -- sh -c '
  curl -sI "http://localhost:8888${NB_PREFIX}/api" | head -n 5
  df -h /opt/app-root/src
  du -sh /opt/app-root/src/.local/share/Trash/files 2>/dev/null || true
'

# 5. Sidecar auth logs + Trusted CA bundle + Idle culler config
oc logs -n "$PROJECT" "$POD" -c kube-rbac-proxy --tail=40 2>/dev/null || true
oc get configmap odh-trusted-ca-bundle -n "$PROJECT" -o jsonpath='{.metadata.name}: {.metadata.labels}{"\\n"}'
oc get configmap notebook-controller-culler-config -n redhat-ods-applications -o yaml"""


def build_sections() -> str:
    parts: list[str] = []

    # ---- Architecture & Quick Map ----
    quick_map = """
<div class="map-grid">
  <a class="map-tile" href="#project"><span class="mn">01</span><span>Project, RBAC &amp; Connections</span></a>
  <a class="map-tile" href="#profiles"><span class="mn">02</span><span>HardwareProfiles &amp; Scoping</span></a>
  <a class="map-tile" href="#launch"><span class="mn">03</span><span>Launch IDEs &amp; Idle Culling</span></a>
  <a class="map-tile" href="#custom-img"><span class="mn">04</span><span>Custom UBI9 Images &amp; ImageStream</span></a>
  <a class="map-tile" href="#certs"><span class="mn">05</span><span>Enterprise CA Bundle Trust</span></a>
  <a class="map-tile" href="#poc-workflow"><span class="mn">06</span><span>MaaS + MLflow + EvalHub PoC</span></a>
  <a class="map-tile" href="#troubleshoot"><span class="mn">07</span><span>Troubleshooting &amp; Audit</span></a>
</div>
"""
    parts.append(f"""
<section id="arch">
  <div class="sec-head">
    <div class="sec-title-box">
      <div class="sec-ico"><img class="rh-ico s24" src="__ICO_STD_ARCHITECT__" alt=""></div>
      <div>
        <div class="sec-kicker">Architecture &amp; Runbook Map</div>
        <h2>Workbench Topology on RHOAI 3.5</h2>
      </div>
    </div>
  </div>
  <p class="lede">Follow a browser request to the workbench and its project storage.</p>
  {quick_map}
  {pt.arch_diagram(
      "Diagram 1 — Workbench Architecture on RHOAI 3.5",
      SVG_ARCH_WORKBENCH,
      "Workbench Pod & Gateway API Topology",
      "RHOAI 3.5 · Path-based routing + kube-rbac-proxy",
      "Hover or click any node to inspect Gateway API prefix preservation, HardwareProfile scheduling, CA bundle injection, and connection mounting."
  )}
</section>
""")

    # ---- Phase 1 ----
    parts.append(phase_band("Phase 1 · Foundation", "Project Setup, Storage, Connections & HardwareProfiles", "~15 min"))

    # Step 01
    storage_and_secrets_note = """
<div class="tw">
  <table>
    <thead><tr><th>Access Mode</th><th>Best For</th><th>RHOAI 3.5 Operational Guidance</th></tr></thead>
    <tbody>
      <tr><td><code>ReadWriteOnce (RWO)</code></td><td>Individual workbench home volumes (default)</td><td>Always enabled and cannot be disabled. Prevents concurrent write corruption; mount at <code>/opt/app-root/src</code>.</td></tr>
      <tr><td><code>ReadWriteMany (RWX)</code></td><td>Shared team datasets across workbenches</td><td>Enable per-StorageClass in admin settings. Guard against simultaneous file writes and limit to trusted project members.</td></tr>
      <tr><td><code>ReadOnlyMany (ROX)</code></td><td>Shared reference datasets / corpora</td><td>Safe read-only fan-out to many workbenches without write contention.</td></tr>
    </tbody>
  </table>
</div>
<div class="mini-note warn">
  <h5>Connections vs. Existing Secrets — and the Dashboard <code>envFrom[]</code> Rebuild Rule</h5>
  <p>Use <strong>Connections</strong> (<code>opendatahub.io/connection-type-protocol: s3|oci|uri</code>) for reusable project data sources; they inject via <code>envFrom[]</code> and are editable in the UI. Use <strong>Existing secret</strong> for platform/Vault/ESO-managed <code>Opaque</code> secrets (without connection annotations or <code>opendatahub.io/dashboard=true</code>); they inject per-key via <code>secretKeyRef</code> and never expose values in the dashboard. Saving edits in the dashboard rebuilds <code>envFrom[]</code> with dashboard-managed references only, while preserving manually added <code>env[]</code> entries.</p>
</div>
"""
    step01_body = "\n".join([
        pt.inline_code("Create & label Data Science Project", CODE_PROJECT_SETUP_INLINE),
        pt.fold_code("Project labels, RBAC & group verification", CODE_PROJECT_RBAC, "CLI"),
        pt.fold_code("S3, OCI & Existing Secret manifests (Connections API 3.5)", CODE_CONNECTIONS_YAML, "YAML"),
        pt.fold_note("Storage access modes (RWO vs RWX) & Secrets vs Connections rules", storage_and_secrets_note, kind="info", hint="Decision matrix"),
    ])
    parts.append(step_header(
        "project", "01", "Step 01 · Project & Data Access",
        "Configure Data Science Project, RBAC, Storage & Connections",
        "__ICO_STD_HIERARCHY__",
        "Create the project, grant contributor access, and add storage connections.",
        step01_body,
    ))

    # Step 02
    hp_note = """
<ul>
  <li><strong>GA in RHOAI 3.x:</strong> Hardware profiles replace legacy accelerator profiles and cluster-wide workbench tolerations; <code>spec.dashboardConfig.disableHardwareProfiles</code> is deprecated and ignored.</li>
  <li><strong>Two allocation modes:</strong> <code>scheduling.type: Node</code> applies explicit <code>nodeSelector</code> + <code>tolerations</code> directly; <code>scheduling.type: Queue</code> routes workloads to a Kueue <code>LocalQueue</code>.</li>
  <li><strong>Project-scoped isolation:</strong> Create a <code>HardwareProfile</code>, <code>ImageStream</code>, or <code>ServingRuntime</code> inside a project namespace (with <code>disableProjectScoped: false</code>) so only that team sees it under the <em>Project-scoped</em> dropdown subheading.</li>
  <li><strong>GPU visibility tip:</strong> If a newly installed NVIDIA GPU Operator does not populate GPU profiles, delete the <code>migration-gpu-status</code> ConfigMap and roll out <code>rhods-dashboard</code> in <code>redhat-ods-applications</code>.</li>
</ul>
"""
    step02_body = "\n".join([
        pt.fold_code("HardwareProfile CR — NVidia GPU L40s 48GB (infrastructure.opendatahub.io/v1)", CODE_HARDWARE_PROFILE, "YAML"),
        pt.fold_code("Create project-scoped HardwareProfiles & ImageStreams", CODE_PROJECT_SCOPED, "CLI"),
        pt.fold_note("HardwareProfile scheduling, Kueue queuing & GPU discovery notes", hp_note, kind="info", hint="RHOAI 3.5 details"),
    ])
    parts.append(step_header(
        "profiles", "02", "Step 02 · Compute Profiles",
        "Attach HardwareProfiles & Project-Scoped Resources",
        "__ICO_STD_GPU__",
        "Choose a hardware profile and set its node placement or Kueue queue.",
        step02_body,
    ))

    # ---- Phase 2 ----
    parts.append(phase_band("Phase 2 · Workbench Runtime", "Launch Data Science IDEs, Gateway Routing & Idle Culling", "~15 min"))

    # Step 03
    ide_table = """
<div class="tw">
  <table>
    <thead><tr><th>IDE / Workbench Family</th><th>RHOAI 3.5 Status</th><th>Key Capabilities &amp; Caveats</th></tr></thead>
    <tbody>
      <tr><td><strong>JupyterLab</strong> (Minimal, Standard, PyTorch, TensorFlow, CUDA, ROCm, TrustyAI)</td><td><span class="chip v">Supported</span></td><td>Interactive notebooks, Git extension, LLM Compressor pre-installed, Elyra visual AI pipelines supported.</td></tr>
      <tr><td><strong>code-server</strong> (VS Code in browser)</td><td><span class="chip v">Supported</span></td><td>Full IDE experience, Open VSX extensions, multi-language debugging. <em>Elyra pipelines unavailable.</em></td></tr>
      <tr><td><strong>RStudio Server / CUDA-RStudio</strong></td><td><span class="chip tp">Removed in 3.5</span></td><td>ImageStreams &amp; BuildConfigs removed for licensing compliance. Use <code>code-server</code> + <code>vscode-R</code>, JupyterLab + <code>IRkernel</code>, or unsupported self-build.</td></tr>
    </tbody>
  </table>
</div>
"""
    breaking_35_note = """
<div class="mini-note warn">
  <h5>RStudio Server Removal in RHOAI 3.5</h5>
  <p>Upgrading to 3.5 reconciles away <code>rstudio-rhel9</code>, <code>cuda-rstudio-rhel9</code>, and their BuildConfigs from <code>redhat-ods-applications</code>. Already-running pods stay up (pinned by SHA), but stopped RStudio workbenches cannot restart from the dashboard. Migrate R workflows to <strong>code-server</strong> (<code>vscode-R</code> + <code>radian</code>) or <strong>JupyterLab</strong> (<code>IRkernel</code>) on a custom image with R pre-installed, or self-build unsupported RStudio images from <code>red-hat-data-services/notebooks</code> branch <code>rhoai-2.25</code> (<code>rstudio/rhel9-python-3.11/</code>).</p>
</div>
<div class="mini-note">
  <h5>Gateway API + <code>kube-rbac-proxy</code> Auth Shift (and Documentation Note)</h5>
  <p>RHOAI 3.x serves all workbenches behind <code>data-science-gateway</code> (URL <code>https://rh-ai.apps.&lt;domain&gt;/notebook/&lt;ns&gt;/&lt;wb&gt;</code>) with path-based routing and <code>kube-rbac-proxy</code> sidecars instead of 2.x OpenShift Routes and <code>oauth-proxy</code>. Note that the RHOAI 3.5 CLI guide (<code>creating-a-workbench.md</code> Ch. 3) still prints the older <code>notebooks.opendatahub.io/inject-oauth</code> example while <code>rhai-cli migrate</code> patches 2.x Notebooks to <code>kube-rbac-proxy</code>; inspect a dashboard-created <code>Notebook</code> CR on your cluster before templating GitOps manifests.</p>
</div>
"""
    kueue_states_note = """
<div class="tw">
  <table>
    <thead><tr><th>Dashboard Status</th><th>Meaning</th><th>Action</th></tr></thead>
    <tbody>
      <tr><td><code>Queued</code> (<code>1st in &lt;queue&gt;</code>)</td><td>Waiting for ClusterQueue quota (position shown if user has Visibility API RBAC)</td><td>Wait for quota or adjust ClusterQueue nominal/borrowing limits.</td></tr>
      <tr><td><code>Starting</code> -&gt; <code>Ready</code></td><td>Admitted by Kueue and pod containers starting</td><td>Open startup progress modal for per-container &amp; auth-proxy steps.</td></tr>
      <tr><td><code>Preempted</code> / <code>Requeued</code></td><td>Displaced by higher-priority workload or pod readiness timeout</td><td>Auto-requeued; check pod events if repeatedly evicted for readiness.</td></tr>
      <tr><td><code>Inadmissible</code> / <code>Failed</code></td><td>Referenced <code>LocalQueue</code> missing or request exceeds quota</td><td>Create the <code>LocalQueue</code> in the project or pick a smaller profile.</td></tr>
      <tr><td><strong>Anomaly warning icon</strong></td><td>Namespace has <code>kueue.openshift.io/managed=true</code> but Notebook lacks <code>kueue.x-k8s.io/queue-name</code></td><td>Add the queue label or recreate via dashboard with a Kueue hardware profile.</td></tr>
    </tbody>
  </table>
</div>
"""
    step03_body = "\n".join([
        ide_table,
        pt.fold_note("RHOAI 3.5 architectural changes: RStudio removal, Gateway API & kube-rbac-proxy", breaking_35_note, kind="warn", hint="Important 3.5 changes"),
        pt.fold_code("Declarative kubeflow.org/v1 Notebook CR + CLI stop/start commands", CODE_NOTEBOOK_CR, "YAML / CLI"),
        pt.fold_code("Configure & verify Idle Workbench Culling (notebook-controller-culler-config)", CODE_IDLE_CULLING, "YAML / CLI"),
        pt.fold_note("Kueue workbench scheduling states & anomaly warning reference", kueue_states_note, kind="info", hint="Scheduling states"),
    ])
    parts.append(step_header(
        "launch", "03", "Step 03 · Launch & Lifecycle",
        "Launch Workbenches, Gateway Routing & Idle Culling",
        "__ICO_STD_DEVELOPER__",
        "Launch a JupyterLab or code-server workbench and configure idle shutdown.",
        step03_body,
    ))

    # ---- Phase 3 ----
    parts.append(phase_band("Phase 3 · Customization & Security", "Custom UBI9 Workbench Images & Enterprise CA Trust", "~20 min"))

    # Step 04
    custom_img_note = """
<ul>
  <li><strong>Support boundary:</strong> Red Hat supports importing and selecting custom images in the dashboard, but does <strong>not</strong> support custom image contents or runtime breakage inside user-built layers.</li>
  <li><strong>Gateway API path contract:</strong> Every URL, asset, and redirect must stay within <code>${NB_PREFIX}</code> (<code>/notebook/&lt;ns&gt;/&lt;wb&gt;</code>). Hardcoded root paths like <code>/static/app.js</code> hit Gateway <code>No route matched</code> 404s.</li>
  <li><strong>Health &amp; culler endpoints:</strong> Pods are killed if <code>GET ${NB_PREFIX}/api</code> does not return HTTP 200. Idle culling queries <code>GET ${NB_PREFIX}/api/kernels</code> and <code>GET ${NB_PREFIX}/api/terminals</code>.</li>
  <li><strong>Admin visibility controls:</strong> Pre-installed images can be hidden via the dashboard toggle (persisted as <code>opendatahub.io/notebook-image-hidden</code> across upgrades). If the <strong>Workbench images</strong> menu is missing, check <code>rhods-admins</code> membership and <code>disableBYONImageStream: false</code> in <code>OdhDashboardConfig</code>.</li>
</ul>
"""
    step04_body = "\n".join([
        pt.arch_diagram(
            "Diagram 2 — Custom Image Build Pipeline & End-to-End Developer PoC Workflow",
            SVG_ARCH_POC_FLOW,
            "Build-to-PoC Developer Loop",
            "UBI9 ImageStream -> Project Workbench -> MaaS, MLflow, EvalHub, MCP",
            "Hover or click any stage to trace how a custom workbench image is built, registered as an ImageStream, and used to call the full RHOAI 3.5 AI stack."
        ),
        pt.fold_code("UBI9 / RHOAI custom workbench Containerfile & Gateway NGINX snippet", CODE_CUSTOM_CONTAINERFILE, "Containerfile"),
        pt.fold_code("Register & import ImageStream CR (opendatahub.io/notebook-image: 'true')", CODE_IMAGESTREAM_CR, "YAML / CLI"),
        pt.fold_note("Custom image support boundaries, NB_PREFIX rules & admin visibility controls", custom_img_note, kind="info", hint="Contract & governance"),
    ])
    parts.append(step_header(
        "custom-img", "04", "Step 04 · Custom Images",
        "Build UBI9 Custom Images & Import via ImageStream",
        "__ICO_COMP_PLUGIN__",
        "Build a non-root UBI9 image and register it as an ImageStream.",
        step04_body,
    ))

    # Step 05
    ca_note = """
<div class="tw">
  <table>
    <thead><tr><th>Preset Env Variable</th><th>Consumed By</th><th>Mounted Path</th></tr></thead>
    <tbody>
      <tr><td><code>SSL_CERT_FILE</code></td><td>OpenSSL, <code>httpx</code> / OpenAI SDK, MLflow client</td><td><code>/etc/pki/tls/custom-certs/ca-bundle.crt</code></td></tr>
      <tr><td><code>REQUESTS_CA_BUNDLE</code></td><td>Python <code>requests</code>, <code>boto3</code>, <code>eval-hub-sdk</code></td><td><code>/etc/pki/tls/custom-certs/ca-bundle.crt</code></td></tr>
      <tr><td><code>PIP_CERT</code></td><td><code>pip install</code> against internal PyPI mirrors</td><td><code>/etc/pki/tls/custom-certs/ca-bundle.crt</code></td></tr>
      <tr><td><code>GIT_SSL_CAINFO</code></td><td><code>git clone</code> / push over internal HTTPS Git</td><td><code>/etc/pki/tls/custom-certs/ca-bundle.crt</code></td></tr>
      <tr><td><code>KF_PIPELINES_SSL_SA_CERTS</code></td><td>Elyra visual pipeline submissions to Kubeflow Pipelines</td><td><code>/etc/pki/tls/custom-certs/ca-bundle.crt</code></td></tr>
    </tbody>
  </table>
</div>
<div class="mini-note warn">
  <h5>DSCI <code>trustedCABundle.managementState</code> &amp; Direct <code>kfp</code> Clients</h5>
  <p><code>Managed</code> (default) auto-propagates <code>odh-trusted-ca-bundle</code> to every non-reserved namespace (CNO injects <code>ca-bundle.crt</code>; DSCI adds <code>odh-ca-bundle.crt</code>). Upgrades from RHOAI &le;2.7 default to <code>Removed</code>. Direct Python <code>kfp.client.Client(...)</code> calls outside Elyra must pass <code>ssl_ca_cert='/etc/pki/tls/custom-certs/ca-bundle.crt'</code> explicitly.</p>
</div>
"""
    step05_body = "\n".join([
        pt.inline_code("Verify CA bundle & preset env vars inside workbench", CODE_CA_VERIFY_INLINE),
        pt.fold_note("Auto-mounted CA environment variables & DSCI managementState rules", ca_note, kind="info", hint="CA bundle reference"),
        pt.fold_code("Configure cluster-wide or DSCI custom CA bundle & restart workbenches", CODE_CA_CONFIG, "CLI"),
    ])
    parts.append(step_header(
        "certs", "05", "Step 05 · Enterprise TLS",
        "Inject Enterprise CA Trust (odh-trusted-ca-bundle)",
        "__ICO_COMP_OPERATOR__",
        "Add your enterprise CA so notebooks can verify internal service certificates.",
        step05_body,
    ))

    # ---- Phase 4 ----
    parts.append(phase_band("Phase 4 · Stack Integration", "Verify End-to-End Developer PoC Workflow from a Workbench", "~15 min"))

    # Step 06
    poc_caveats_note = """
<ul>
  <li><strong>Auto-injected MLflow webhook race:</strong> RHOAI 3.5 injects <code>MLFLOW_TRACKING_URI</code>, <code>MLFLOW_K8S_INTEGRATION=true</code>, and <code>MLFLOW_TRACKING_AUTH=kubernetes-namespaced</code> at workbench admission. If the Gateway API hostname was not ready yet, the webhook omits <code>MLFLOW_TRACKING_URI</code> while keeping <code>MLFLOW_TRACKING_AUTH</code>, causing <code>ConnectionError</code>. Restart the workbench once <code>data-science-gateway</code> is <code>Programmed: True</code>.</li>
  <li><strong>1:1 Project-to-Workspace mapping:</strong> The <code>kubernetes-namespaced</code> plugin uses the workbench pod's mounted ServiceAccount token and automatically scopes MLflow experiments, runs, traces, and prompts to the current OpenShift project namespace.</li>
  <li><strong>EvalHub tenancy &amp; MLflow prerequisite:</strong> Ensure the project namespace carries <code>evalhub.trustyai.opendatahub.io/tenant=""</code> and that the EvalHub CR defines <code>MLFLOW_TRACKING_URI</code> (otherwise experiment-linked jobs fail with <code>mlflow_required_for_experiment</code>).</li>
</ul>
"""
    step06_body = "\n".join([
        pt.inline_code("Confirm auto-injected MLflow webhook environment variables", CODE_MLFLOW_ENV_INLINE),
        pt.fold_code("End-to-End PoC Notebook: MaaS Inference + MLflow Trace + EvalHub Job", CODE_POC_NOTEBOOK, "Python"),
        pt.fold_code("Verify MLflow RBAC, EvalHub jobs & S3 connection from CLI", CODE_POC_VERIFY_CLI, "CLI"),
        pt.fold_note("Zero-config MLflow webhook behavior & EvalHub tenancy prerequisites", poc_caveats_note, kind="ok", hint="Integration notes"),
    ])
    parts.append(step_header(
        "poc-workflow", "06", "Step 06 · PoC Verification",
        "Connect Workbench to MaaS, MLflow & EvalHub",
        "__ICO_STD_AI_EXP__",
        "Call the model from a notebook, log the run in MLflow and submit an evaluation.",
        step06_body,
    ))

    # ---- Phase 5 ----
    parts.append(phase_band("Phase 5 · Operations & Audit", "Troubleshooting and references", "Reference"))

    # Step 07
    triage_rows = [
        ("auth", "404 Page Not Found on workbench login or redirect loop",
         "User not in <code>rhods-users</code> group, or custom IDE redirected outside <code>${NB_PREFIX}</code>.",
         "Check <code>oc get group rhods-users</code>; inspect Gateway logs for <code>No route matched</code> and preserve <code>NB_PREFIX</code>."),
        ("sched", "Workbench stays Pending — Insufficient GPU or taint not tolerated",
         "No allocatable <code>nvidia.com/gpu</code> or <code>HardwareProfile</code> missing node toleration.",
         "Run <code>oc describe node</code> for GPU capacity; align <code>HardwareProfile</code> tolerations or pick a smaller profile."),
        ("sched", "Anomaly warning triangle on workbench row in Kueue project",
         "Namespace has <code>kueue.openshift.io/managed=true</code> but <code>Notebook</code> CR lacks <code>kueue.x-k8s.io/queue-name</code>.",
         "Add the <code>kueue.x-k8s.io/queue-name</code> label to the Notebook CR or recreate via dashboard with a Queue profile."),
        ("sched", "Kueue shows <code>Queue &lt;name&gt; does not exist</code> or no queue position",
         "Missing <code>LocalQueue</code> in project, or user lacks <code>pending-workloads-lq-viewer-role</code> Visibility API RBAC.",
         "Create the referenced <code>LocalQueue</code>; grant standard <code>edit</code>/<code>view</code> role (aggregates Visibility API role)."),
        ("storage", "<code>CreateContainerConfigError</code> after Secret deletion",
         "Workbench still holds a <code>secretKeyRef</code> to a Kubernetes Secret deleted externally.",
         "Open <strong>Edit workbench</strong> -> Environment variables -> click <strong>Remove this reference</strong> -> Update workbench."),
        ("storage", "Secret missing from <strong>Existing secret</strong> dropdown",
         "Secret is not type <code>Opaque</code>, has connection annotations, has <code>opendatahub.io/dashboard=true</code>, or user lacks <code>secrets list</code> RBAC.",
         "Inspect with <code>oc get secret &lt;name&gt; -o jsonpath='{.type} {.metadata.annotations} {.metadata.labels}'</code>."),
        ("storage", "<code>database or disk is full</code> / <code>No space left on device</code>",
         "PVC at <code>/opt/app-root/src</code> is full; JupyterLab deletes move files into hidden Trash instead of freeing space.",
         "Purge <code>/opt/app-root/src/.local/share/Trash/files</code> or expand the PVC via StorageClass volume expansion."),
        ("gateway", "Custom image pod CrashLoop / deleted by kubelet or files missing",
         "Missing <code>GET ${NB_PREFIX}/api</code> HTTP 200 probe, or image files placed in <code>/opt/app-root/src</code> were shadowed by the PVC mount.",
         "Verify <code>curl -I http://localhost:8888${NB_PREFIX}/api</code>; install packages outside <code>$HOME</code> as <code>USER 1001</code>."),
        ("gateway", "<code>SSL: CERTIFICATE_VERIFY_FAILED</code> to S3, MaaS, or MLflow",
         "Workbench started before CA bundle was configured, or DSCI <code>trustedCABundle.managementState</code> is <code>Removed</code>.",
         "Verify <code>odh-trusted-ca-bundle</code> in project namespace and stop/start the workbench to remount updated certs."),
        ("stack", "MLflow <code>ConnectionError</code> inside workbench notebook",
         "Webhook skipped <code>MLFLOW_TRACKING_URI</code> because Gateway hostname was unavailable when the pod was admitted.",
         "Confirm <code>data-science-gateway</code> is <code>Programmed: True</code>, then restart the workbench and check <code>env | grep MLFLOW</code>."),
        ("stack", "RStudio workbench fails to restart after upgrading to RHOAI 3.5",
         "Operator reconciliation removed <code>rstudio-rhel9</code> and <code>cuda-rstudio-rhel9</code> ImageStreams in 3.5.",
         "Migrate R workflows to <code>code-server</code> + <code>vscode-R</code> or JupyterLab + <code>IRkernel</code>, or import a self-built custom ImageStream."),
        ("dashboard", "Dashboard area missing or flag change had no effect (from triage audit)",
         "30s dashboard poll + browser cache, or DSC v2 component is still <code>Removed</code> (DSC v1 view lies on 3.5).",
         "Hard-refresh (<code>Cmd/Ctrl+Shift+R</code>), wait 60s, and verify <code>datasciencecluster.v2</code> + <code>OdhDashboardConfig</code>."),
        ("dashboard", "MaaS API Keys page shows <em>Error loading components</em> (from triage audit)",
         "<code>maas-default-gateway</code> lacks <code>spec.listeners[].hostname</code>, or <code>redhat-ods-applications</code> lacks <code>maas-gateway-access=true</code>.",
         "Check <code>oc get httproute -n redhat-ods-applications</code> and <code>maas-api</code> logs to tell Cause A vs Cause B apart."),
        ("dashboard", "Dashboard says <em>Evaluations not enabled</em> or global prompts missing (from triage audit)",
         "MLflow multi-tenant CR deployed outside <code>redhat-ods-applications</code>, created after EvalHub CR, or <code>mlflow-view</code> RoleBinding missing.",
         "Deploy shared MLflow CR in <code>redhat-ods-applications</code> before EvalHub; check <code>oc get rolebindings | grep mlflow-view</code>."),
    ]
    rows_html = "\n".join(
        f'<tr data-cat="{cat}"><td><strong>{sym}</strong></td><td>{cause}</td><td>{fix}</td></tr>'
        for cat, sym, cause, fix in triage_rows
    )

    triage_table_html = f"""
<div class="filter-bar">
  <input id="tSearch" class="filter-input" type="search" placeholder="Filter symptoms, errors, annotations, or fixes...">
  <button type="button" class="fpill active" data-cat="all">All ({len(triage_rows)})</button>
  <button type="button" class="fpill" data-cat="auth">Access &amp; Auth</button>
  <button type="button" class="fpill" data-cat="sched">Scheduling &amp; GPU</button>
  <button type="button" class="fpill" data-cat="storage">Storage &amp; Secrets</button>
  <button type="button" class="fpill" data-cat="gateway">Gateway &amp; TLS</button>
  <button type="button" class="fpill" data-cat="stack">PoC Stack</button>
  <button type="button" class="fpill" data-cat="dashboard">Dashboard Triage</button>
</div>
<div class="tw">
  <table id="tTable">
    <thead><tr><th>Symptom / Error</th><th>Likely Cause</th><th>Verification &amp; Fix</th></tr></thead>
    <tbody>
      {rows_html}
    </tbody>
  </table>
</div>
"""

    audit_html = """
<div class="tw">
  <table>
    <thead><tr><th>Legacy Deliverable Reviewed</th><th>Findings from Audit</th><th>Enhancements Incorporated Here</th></tr></thead>
    <tbody>
      <tr>
        <td><code>deliverables/dashboard-troubleshooting.html</code></td>
        <td>Strong RHOAI 3.5 dashboard triage (DSC v2 vs v1 trap, 30s poll / 60s hard-refresh habit, MaaS <code>Error loading components</code> Cause A vs B, MLflow BFF namespace ordering, <code>mlflow-view</code> RoleBinding). Gaps: used external Google Fonts CDN (breaks offline), non-Red Hat teal/IBM Plex styling, and had zero coverage of Workbenches, <code>Notebook</code> CRs, Kueue workbench states, or CA bundle mounts.</td>
        <td>Carried forward all battle-tested dashboard/MaaS/MLflow/EvalHub triage checks into the filterable matrix &amp; snapshot script, migrated to 100% offline Red Hat Display/Text/Mono + official <code>#EE0000</code>/<code>#151515</code> branding, and added full RHOAI 3.5 Workbench troubleshooting.</td>
      </tr>
      <tr>
        <td><code>deliverables/workshop-user-portal/</code> (<code>README.md</code>, <code>app.py</code>, <code>manifests.yaml</code>)</td>
        <td>Lightweight self-service workshop user assignment app running stdlib Python on <code>registry.access.redhat.com/ubi9/python-311</code> with a ConfigMap code mount, 1Gi RWO PVC (<code>replicas: 1</code>, <code>Recreate</code>), strict non-root <code>securityContext</code> (<code>drop: [ALL]</code>, <code>RuntimeDefault</code>), and OpenShift Edge Route.</td>
        <td>Validated as a complementary multi-attendee PoC/workshop onboarding pattern: pairs cleanly with per-user Data Science Projects and RWO workbench PVCs when running hands-on Red Hat AI workshops for 10–25+ attendees without building custom portal images.</td>
      </tr>
    </tbody>
  </table>
</div>
"""

    sources_html = """
<ul>
  <li><code>raw/rhoai/3.5/creating-a-workbench.md</code> — <code>ImageStream</code> CRD &amp; <code>Notebook</code> CRD procedures, <code>oc import-image --confirm</code>, Kueue queue label, CA bundle mounts.</li>
  <li><code>raw/rhoai/3.5/working-in-your-data-science-ide.md</code> — JupyterLab, code-server (Open VSX, no Elyra), RStudio removal in 3.5, post-upgrade reconciliation, R alternatives &amp; self-build archive (<code>rhoai-2.25</code>).</li>
  <li><code>raw/rhoai/3.5/working-on-projects.md</code> — Project setup, Connections API (<code>opendatahub.io/connection-type-protocol</code> for <code>s3</code>/<code>oci</code>/<code>uri</code>), Existing secret eligibility &amp; <code>envFrom[]</code> rebuild behavior, Kueue workbench scheduling states &amp; CLI stop annotation.</li>
  <li><code>raw/rhoai/3.5/managing-resources.md</code> — Gateway API path-based routing (<code>NB_PREFIX</code>), NGINX proxy migration, RWX vs RWO storage classes, idle workbench culling (<code>notebook-controller-culler-config</code>), and admin workbench troubleshooting (Trash folder, 404 group checks).</li>
  <li><code>raw/rhoai/3.5/working-with-accelerators.md</code> &amp; <code>deliverables/gpu-node-isolation/03-hardwareprofile-gpu.yaml</code> — <code>HardwareProfile</code> (<code>infrastructure.opendatahub.io/v1</code>) scheduling, tolerations, and GPU operator verification.</li>
  <li><code>raw/rhoai/3.5/working-with-mlflow.md</code> &amp; <code>raw/rhoai/3.5/evaluating-ai-systems.md</code> — Auto-injected MLflow workbench webhook (<code>MLFLOW_TRACKING_URI</code>, <code>MLFLOW_TRACKING_AUTH=kubernetes-namespaced</code>) and EvalHub Python SDK (<code>SyncEvalHubClient</code>).</li>
  <li>Wiki pages verified: <code>rhoai-workbench.md</code>, <code>creating-a-workbench.md</code>, <code>creating-custom-workbench-images.md</code>, <code>importing-custom-workbench-images.md</code>, <code>configuring-certificate-for-workbenches.md</code>, <code>creating-project-scoped-resources.md</code>, <code>how-rhoai-handles-certificates.md</code>, <code>migrating-from-openshift-ai-2.25-to-3.5.md</code>.</li>
</ul>
"""

    step07_body = "\n".join([
        triage_table_html,
        pt.fold_code("Rapid Workbench & Dashboard Triage Snapshot Script", CODE_TRIAGE_SNAPSHOT, "CLI"),
        pt.fold_note("Documentation and wiki references", sources_html, kind="info", hint="14 sources"),
    ])
    rhoai36_wb_notes = """<ul>
  <li><strong>New Minimal Multi-Arch Images (GA — <code>x86_64</code>, <code>aarch64</code>, <code>ppc64le</code>, <code>s390x</code>):</strong> <code>jupyter-universal-notebook</code> (<strong>Jupyter CPU universal</strong>: JupyterLab + Elyra + Kale TP) and <code>code-server-minimal-notebook</code> (<strong>Code Server CPU</strong>: Python 3.12 + VS Code).</li>
  <li><strong>GitHub Copilot in <code>code-server</code> v4.122.1 (GA):</strong> Built-in BYO script supports both connected Marketplace installs and disconnected VSIX files using Device Code Flow (works reliably behind OAuth/RBAC proxy).</li>
  <li><strong>ARM64 (<code>aarch64</code>) Support &amp; Admin Image Visibility (GA):</strong> Auto-selects ARM64 images on AWS Graviton / NVIDIA Grace Hopper; admins can hide pre-installed images via <code>opendatahub.io/notebook-image-hidden</code> (persists across upgrades).</li>
  <li><strong>Connection Verification (GA) &amp; 3.6 Python Index:</strong> Verify S3/OCI/URI connections with no feature flag; use <code>opendatahub.io/connection-type-protocol</code> (replaces deprecated <code>connection-type-ref</code>); point pip to <code>https://packages.redhat.com/api/pypi/public-rhai/rhoai/3.6/&lt;variant&gt;/simple/</code>.</li>
  <li><strong>3.6–3.8 Image Deprecation Timeline (Stage 1 Notice in 3.6):</strong> 5 legacy images deprecated in 3.6 (<code>odh-trustyai-notebook</code>, <code>jupyter-rocm-pytorch</code>, <code>jupyter-rocm-tensorflow</code>, <code>runtime-rocm-pytorch</code>, <code>runtime-rocm-tensorflow</code>) → hidden in 3.7 → sunset in 3.8. Migrate to <code>Jupyter CPU universal</code> or <code>Code Server CPU</code>.</li>
  <li><strong>Workbenches 2.0 (Developer Preview) &amp; Ingress Sharding (TP):</strong> Opt-in Workbenches v2 tab via DSC v3 <code>workbenches.workbenchesV2.managementState: Managed</code> + <code>OdhDashboardConfig</code> <code>workbenchesV2: true</code> + StorageClass label <code>notebooks.kubeflow.org/can-use=true</code>; shard ingress via <code>GatewayConfig.spec.additionalIngresses[]</code>.</li>
</ul>"""

    rhoai36_wb_cmd = """# 1. Inspect new RHOAI 3.6 minimal multi-arch workbench ImageStreams
oc get imagestream jupyter-universal-notebook code-server-minimal-notebook code-server-notebook -n redhat-ods-applications

# 2. (Optional) Enable Workbenches 2.0 Developer Preview tab alongside existing 1.x workbenches
oc patch datasciencecluster.v3 default-dsc --type=merge \\
  -p '{"spec":{"components":{"workbenches":{"workbenchesV2":{"managementState":"Managed"}}}}}'
oc patch odhdashboardconfig odh-dashboard-config -n redhat-ods-applications --type=merge \\
  -p '{"spec":{"dashboardConfig":{"workbenchesV2":true}}}'
oc label storageclass ocs-storagecluster-cephfs notebooks.kubeflow.org/can-use=true --overwrite

# 3. Configure RHOAI 3.6 Red Hat AI Python index inside a minimal workbench
pip config set global.extra-index-url https://packages.redhat.com/api/pypi/public-rhai/rhoai/3.6/cpu-ubi9/simple/"""

    parts.append(step_header(
        "rhoai36", "36", "RHOAI 3.6 Upgrades",
        "Minimal Multi-Arch Images, GitHub Copilot &amp; Workbenches 2.0",
        "__ICO_RH_AI__",
        "RHOAI 3.6 adds Jupyter CPU universal &amp; Code Server CPU images, ARM64 support, GitHub Copilot in code-server, Connection Verification GA, and Workbenches 2.0 (DP).",
        pt.fold_note("RHOAI 3.6 Workbench Enhancements &amp; 3.6–3.8 Deprecation Timeline", rhoai36_wb_notes, kind="info", hint="6 major 3.6 updates")
        + pt.fold_code("Inspect 3.6 Minimal Images, Configure 3.6 PyPI Index &amp; Optional Workbenches 2.0", rhoai36_wb_cmd, "Bash / oc"),
    ))

    parts.append(step_header(
        "troubleshoot", "07", "Step 07 · Triage & Audit",
        "Troubleshooting and references",
        "__ICO_STD_ALERT__",
        "Filter by symptom, then run the matching diagnostic command.",
        step07_body,
    ))

    return "\n".join(parts)


def main() -> None:
    verified_body = """
<ul>
  <li><strong>Gateway API &amp; AuthZ (3.x):</strong> Workbenches route via <code>data-science-gateway</code> (<code>https://rh-ai.apps.&lt;domain&gt;/notebook/&lt;ns&gt;/&lt;wb&gt;</code>) preserving <code>NB_PREFIX</code> and enforcing RBAC via <code>kube-rbac-proxy</code> instead of 2.x Routes + <code>oauth-proxy</code>.</li>
  <li><strong>RStudio Removal (3.5):</strong> Pre-installed RStudio ImageStreams/BuildConfigs are removed in 3.5; supported IDEs are <strong>JupyterLab</strong> and <strong>code-server</strong>, with documented R migration paths.</li>
  <li><strong>Zero-Config MLflow Hook (3.5):</strong> The notebook webhook auto-injects <code>MLFLOW_TRACKING_URI</code>, <code>MLFLOW_K8S_INTEGRATION=true</code>, and <code>MLFLOW_TRACKING_AUTH=kubernetes-namespaced</code> for 1:1 project-to-workspace tracking.</li>
  <li><strong>Enterprise CA Trust:</strong> <code>odh-trusted-ca-bundle</code> mounts at <code>/etc/pki/tls/custom-certs/ca-bundle.crt</code> and wires <code>SSL_CERT_FILE</code>, <code>REQUESTS_CA_BUNDLE</code>, <code>PIP_CERT</code>, <code>GIT_SSL_CAINFO</code>, and <code>KF_PIPELINES_SSL_SA_CERTS</code>.</li>
</ul>
"""
    verified_html = pt.fold_note(
        "Workbench requirements for OpenShift AI 3.6",
        verified_body,
        kind="ok",
        hint="3.x architecture notes",
        chip='<span class="chip v">RHOAI 3.6</span>',
    )

    badges_html = (
        '<span class="chip v">RHOAI 3.6.0 · Multi-Arch GA</span>'
        '<span class="chip v">GitHub Copilot · Connection Verify GA</span>'
        '<span class="chip d">Minimal CPU Images</span>'
        '<span class="chip tp">Workbenches 2.0 (DP)</span>'
        '<span class="chip dark">~65 min E2E</span>'
    )

    rail_items = [
        ("arch", "00", "Topology & Map"),
        ("project", "01", "Project & Connections"),
        ("profiles", "02", "HardwareProfiles"),
        ("launch", "03", "Launch & Culling"),
        ("custom-img", "04", "Custom UBI9 Images"),
        ("certs", "05", "CA Bundle Trust"),
        ("poc-workflow", "06", "MaaS/MLflow/EvalHub"),
        ("rhoai36", "36", "RHOAI 3.6 Updates"),
        ("troubleshoot", "07", "Triage & Audit"),
    ]

    out = pt.render_subguide(
        module_id="workbenches",
        page_title="Workbenches & Data Science IDEs",
        eyebrow="Module 07 · Red Hat OpenShift AI 3.6 PoC Super Guide",
        h1="Workbenches & Data Science IDEs",
        subtitle='Launch minimal multi-arch workbenches (JupyterLab / code-server + GitHub Copilot) and connect to MaaS/MLflow.',
        badges_html=badges_html,
        skus=[
            ("ICO_RH_OPENSHIFT", "OpenShift 4.22"),
            ("ICO_RH_AI", "OpenShift AI 3.6.0"),
            ("ICO_RH_RHEL", "UBI 9 / RHEL 9.8"),
        ],
        comps=[
            ("ICO_COMP_OPERATOR", "Notebook Controller"),
            ("ICO_COMP_ORCHESTRATOR", "HardwareProfiles & Kueue"),
            ("ICO_COMP_PLUGIN", "Custom ImageStreams"),
            ("ICO_COMP_OBSERVABILITY", "MLflow & EvalHub"),
        ],
        verified_html=verified_html,
        sections_html=build_sections(),
        rail_items=rail_items,
        out_path=OUT_PATH,
    )

    result = pt.verify_html(out)
    print(result)


if __name__ == "__main__":
    main()
