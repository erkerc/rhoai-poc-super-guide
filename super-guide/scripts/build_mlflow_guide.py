#!/usr/bin/env python3
"""Build the Red Hat AI PoC Super Guide — Module 05: MLflow & Model Registry.

Generates:
  deliverables/rhoai-poc-super-guide/guides/mlflow-runbook.html

Verified against RHOAI 3.5 documentation:
  - raw/rhoai/3.5/working-with-mlflow.md
  - raw/rhoai/3.5/managing-model-registries.md
  - raw/rhoai/3.5/working-with-model-registries.md
  - raw/rhoai/3.5/working-with-the-model-catalog.md
  - raw/rhoai/3.5/manage-and-govern-model-catalog-sources.md
  - raw/rhoai/3.5/evaluating-ai-systems.md
  - wiki/pages/evalhub-mlflow-required-for-experiment.md
  - wiki/pages/enabling-playground-tracing.md
  - wiki/pages/saving-playground-prompts-and-agents.md
  - deliverables/model-catalog-registry-production-guide.html (audited & modernized)
"""
from __future__ import annotations

import html as hlib
import sys
from pathlib import Path

SUPER_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SUPER_DIR / "shared"))

import poc_theme as pt  # noqa: E402

OUT_HTML = SUPER_DIR / "guides" / "mlflow-runbook.html"


def step_header(step_num: str, kicker: str, title: str, ico_key: str, checkable: bool = True) -> str:
    check = (
        '<label class="check-pill"><input type="checkbox"> Mark done</label>'
        if checkable
        else ""
    )
    return (
        f'<div class="sec-head">\n'
        f'  <div class="sec-title-box">\n'
        f'    <div class="sec-ico"><img class="rh-ico s24" src="__{ico_key}__" alt=""></div>\n'
        f'    <div><div class="sec-kicker">{hlib.escape(kicker)}</div><h2>{hlib.escape(title)}</h2></div>\n'
        f'  </div>\n'
        f'  {check}\n'
        f'</div>'
    )


def phase_band(kicker: str, title: str, duration: str) -> str:
    return (
        f'<div class="phase-band">\n'
        f'  <div><div class="pk">{hlib.escape(kicker)}</div>'
        f'<div class="pt">{hlib.escape(title)}</div></div>\n'
        f'  <span class="pd">{hlib.escape(duration)}</span>\n'
        f'</div>'
    )


def build_svg_platform_arch() -> str:
    """Diagram 1: MLflow + Model Registry Platform Architecture on RHOAI 3.5."""
    return """<svg viewBox="0 0 920 350" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="MLflow and Model Registry Platform Architecture on RHOAI 3.5">
  <defs>
    <marker id="arr1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9z" fill="#4d4d4f"/>
    </marker>
    <marker id="arr1-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9z" fill="#ee0000"/>
    </marker>
  </defs>

  <rect x="0" y="0" width="920" height="350" fill="var(--surface)" rx="6"/>

  <!-- Column headers -->
  <g font-family="Red Hat Display, Overpass, sans-serif" font-size="10.5" font-weight="700" fill="var(--muted)" letter-spacing="0.06em">
    <text x="106" y="22" text-anchor="middle">CLIENTS &amp; WORKLOADS</text>
    <text x="320" y="22" text-anchor="middle">GATEWAY &amp; K8S RBAC</text>
    <text x="552" y="22" text-anchor="middle">RHOAI 3.5 CONTROL PLANE</text>
    <text x="801" y="22" text-anchor="middle">STORAGE &amp; SERVING</text>
  </g>

  <!-- Namespace zones in Col 3 -->
  <rect x="444" y="36" width="216" height="128" rx="8" fill="var(--bg)" stroke="var(--line)" stroke-dasharray="4 3"/>
  <text x="454" y="52" font-family="Red Hat Mono, monospace" font-size="10" font-weight="600" fill="var(--muted)">ns: redhat-ods-applications</text>

  <rect x="444" y="182" width="216" height="136" rx="8" fill="var(--bg)" stroke="var(--line)" stroke-dasharray="4 3"/>
  <text x="454" y="198" font-family="Red Hat Mono, monospace" font-size="10" font-weight="600" fill="var(--muted)">ns: rhoai-model-registries</text>

  <!-- Connectors -->
  <g fill="none" stroke="#4d4d4f" stroke-width="1.5">
    <path d="M192 77 L234 94" marker-end="url(#arr1)"/>
    <path d="M192 175 L212 175 L212 110 L234 110" marker-end="url(#arr1)"/>
    <path d="M192 273 L218 273 L218 126 L234 126" marker-end="url(#arr1)"/>
    <path d="M320 152 L320 190" stroke="#ee0000" marker-end="url(#arr1-red)"/>
    <path d="M406 108 L454 108" stroke="#ee0000" marker-end="url(#arr1-red)"/>
    <path d="M406 248 L454 248" marker-end="url(#arr1)"/>
    <path d="M648 92 L700 92" marker-end="url(#arr1)"/>
    <path d="M648 232 L676 232 L676 112 L700 112" marker-end="url(#arr1)"/>
    <path d="M648 256 L684 256 L684 188 L700 188" marker-end="url(#arr1)"/>
    <path d="M648 282 L700 282" stroke="#ee0000" marker-end="url(#arr1-red)"/>
    <path d="M801 224 L801 244" stroke-dasharray="4 3" marker-end="url(#arr1)"/>
  </g>

  <!-- Col 1 Nodes -->
  <g class="arch-node" data-title="Workbenches &amp; CLI" data-sub="opendatahub.io/mlflow-instance" data-tip="Annotated Notebook CRs receive MLFLOW_TRACKING_URI, MLFLOW_K8S_INTEGRATION=true, MLFLOW_TRACKING_AUTH=kubernetes-namespaced, and a namespace-scoped RoleBinding automatically.">
    <rect x="20" y="40" width="172" height="74" rx="7" fill="var(--surface)" stroke="#0066cc" stroke-width="1.6"/>
    <text x="106" y="70" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="var(--ink)">Workbenches &amp; CLI</text>
    <text x="106" y="90" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="var(--muted)">Auto-injected MLflow SDK</text>
  </g>

  <g class="arch-node" data-title="EvalHub Evaluation Jobs" data-sub="trustyai.opendatahub.io/v1" data-tip="EvalHub adapter pods run lm-eval, garak, or guidellm while the sidecar proxy authenticates to MLflow using MLFLOW_TRACKING_URI and uploads benchmark metrics plus JSON EvalCards.">
    <rect x="20" y="138" width="172" height="74" rx="7" fill="var(--surface)" stroke="#0066cc" stroke-width="1.6"/>
    <text x="106" y="168" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="var(--ink)">EvalHub Jobs</text>
    <text x="106" y="188" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="var(--muted)">Sidecar proxy &amp; EvalCards</text>
  </g>

  <g class="arch-node" data-title="GenAI Playground &amp; Agents" data-sub="OTel Collector + Prompt Registry" data-tip="Playground emits gen-ai-bff and GUARDRAIL OTel spans to MLflow (with genAiTracing enabled) and stores versioned {{variable}} system instructions in the MLflow prompt registry.">
    <rect x="20" y="236" width="172" height="74" rx="7" fill="var(--surface)" stroke="#0066cc" stroke-width="1.6"/>
    <text x="106" y="266" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="var(--ink)">Playground &amp; Agents</text>
    <text x="106" y="286" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="var(--muted)">OTel spans &amp; Prompts</text>
  </g>

  <!-- Col 2 Nodes -->
  <g class="arch-node" data-title="OpenShift Gateway &amp; OAuth Proxy" data-sub="https://&lt;gateway&gt;/mlflow" data-tip="Terminates TLS with the cluster or custom CA bundle and forwards the caller&#39;s OpenShift user or ServiceAccount bearer token to MLflow and Model Registry endpoints.">
    <rect x="234" y="66" width="172" height="86" rx="7" fill="var(--red-soft)" stroke="#ee0000" stroke-width="1.8"/>
    <text x="320" y="99" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="var(--ink)">Gateway &amp; Auth</text>
    <text x="320" y="119" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="var(--muted)">TLS edge · Bearer token</text>
    <text x="320" y="136" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="var(--red-deep)">/mlflow · /registry</text>
  </g>

  <g class="arch-node" data-title="Kubernetes Workspace RBAC" data-sub="SelfSubjectAccessReview" data-tip="MLflow checks mlflow.kubeflow.org pseudo-resources (experiments, registeredmodels, datasets) per project namespace. Model Registry enforces registry-users-&lt;name&gt; RoleBindings.">
    <rect x="234" y="192" width="172" height="96" rx="7" fill="var(--surface)" stroke="#4d4d4f" stroke-width="1.6"/>
    <text x="320" y="222" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="var(--ink)">K8s Workspace RBAC</text>
    <text x="320" y="242" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="var(--muted)">SelfSubjectAccessReview</text>
    <text x="320" y="260" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="var(--muted)">1 Project = 1 Workspace</text>
    <text x="320" y="276" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="var(--muted)">registry-users-&lt;name&gt;</text>
  </g>

  <!-- Col 3 Nodes -->
  <g class="arch-node" data-title="Cluster-Scoped MLflow Server" data-sub="mlflow.opendatahub.io/v1 · MLflow 3.14.0" data-tip="Single cluster-scoped MLflow CR named mlflow deployed by mlflowoperator. Supports HA replicas: 2 with PostgreSQL + S3 serveArtifacts proxy (mlflow-artifacts:/).">
    <rect x="456" y="64" width="192" height="86" rx="7" fill="#151515" stroke="#ee0000" stroke-width="1.8"/>
    <text x="552" y="94" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13.5" font-weight="700" fill="#ffffff">MLflow Server</text>
    <text x="552" y="114" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="#d5d5d5">Tracking · Traces · Prompts</text>
    <text x="552" y="133" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="#f56e6e">v3.13/3.14 · replicas: 2</text>
  </g>

  <g class="arch-node" data-title="Model Registry &amp; Model Catalog" data-sub="modelregistry.opendatahub.io/v1beta1 · v0.3.10" data-tip="ModelRegistry stores versioned governance metadata in external PostgreSQL (1 replica fixed by operator). Model Catalog serves curated Red Hat AI + validated benchmark data from a disposable emptyDir DB.">
    <rect x="456" y="210" width="192" height="94" rx="7" fill="#151515" stroke="#ee0000" stroke-width="1.8"/>
    <text x="552" y="239" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="#ffffff">Model Registry &amp; Catalog</text>
    <text x="552" y="259" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="#d5d5d5">Metadata · Versions · Benchmarks</text>
    <text x="552" y="278" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="#f56e6e">v0.3.10 · 1 replica + HA DB</text>
  </g>

  <!-- Col 4 Nodes -->
  <g class="arch-node" data-title="PostgreSQL HA &amp; S3 Object Storage" data-sub="TLS verify-full + Trace Archival CronJob" data-tip="Production external PostgreSQL 16.x backs MLflow metadata and Model Registry state. S3 stores MLflow proxied artifacts and archived OTLP trace protobufs (traces.pb).">
    <rect x="702" y="48" width="198" height="84" rx="7" fill="var(--ok-soft)" stroke="#3e8635" stroke-width="1.6"/>
    <text x="801" y="76" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="var(--ink)">PostgreSQL HA &amp; S3</text>
    <text x="801" y="95" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="var(--muted)">Metadata · Proxied Artifacts</text>
    <text x="801" y="113" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="var(--ok-deep)">TLS · Trace Archive CronJob</text>
  </g>

  <g class="arch-node" data-title="OCI Registry (ModelCar Images)" data-sub="Register and store · olot async Job" data-tip="Model Registry async transfer Jobs download weights from S3/HTTP/hf://, layer them onto busybox via olot, and push oci:// ModelCar images for fast KServe startup.">
    <rect x="702" y="152" width="198" height="72" rx="7" fill="var(--surface)" stroke="#f0561d" stroke-width="1.6"/>
    <text x="801" y="181" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="var(--ink)">OCI ModelCar Registry</text>
    <text x="801" y="201" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="var(--muted)">olot async packaging job</text>
  </g>

  <g class="arch-node" data-title="KServe &amp; MaaS Production Serving" data-sub="InferenceService · LLMInferenceService · MaaSModelRef" data-tip="Deploy approved Model Registry versions directly to KServe/vLLM using matched S3 connections or oci:// ModelCar URIs, then expose via MaaS subscriptions and AuthPolicies.">
    <rect x="702" y="244" width="198" height="72" rx="7" fill="var(--red-soft)" stroke="#ee0000" stroke-width="1.8"/>
    <text x="801" y="273" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="var(--ink)">KServe &amp; MaaS Serving</text>
    <text x="801" y="293" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="var(--muted)">vLLM · MaaSModelRef</text>
  </g>

  <!-- Legend -->
  <g font-family="Red Hat Text, sans-serif" font-size="10.5" fill="var(--muted)">
    <line x1="20" y1="336" x2="46" y2="336" stroke="#ee0000" stroke-width="1.8"/>
    <text x="52" y="340">Primary control/promotion path</text>
    <line x1="230" y1="336" x2="256" y2="336" stroke="#4d4d4f" stroke-width="1.5"/>
    <text x="262" y="340">Data / metadata persistence</text>
    <line x1="425" y1="336" x2="451" y2="336" stroke="#4d4d4f" stroke-width="1.5" stroke-dasharray="4 3"/>
    <text x="457" y="340">Cluster pull secret OCI ModelCar pull</text>
  </g>
</svg>"""


def build_svg_tracing_promotion() -> str:
    """Diagram 2: GenAI Tracing, EvalHub Scoring & Model Promotion Flow."""
    return """<svg viewBox="0 0 920 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GenAI Tracing and Model Promotion Flow on RHOAI 3.5">
  <defs>
    <marker id="arr2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9z" fill="#4d4d4f"/>
    </marker>
    <marker id="arr2-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M0 1L10 5L0 9z" fill="#ee0000"/>
    </marker>
  </defs>

  <rect x="0" y="0" width="920" height="330" fill="var(--surface)" rx="6"/>

  <!-- Phase labels -->
  <text x="20" y="24" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="var(--red-deep)" letter-spacing="0.07em">PHASE A · LIVE GENAI OBSERVABILITY &amp; TRACING</text>
  <text x="20" y="180" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="var(--ok-deep)" letter-spacing="0.07em">PHASE B · EVALUATION GATE, REGISTRY GOVERNANCE &amp; PRODUCTION SERVING</text>

  <!-- Connectors -->
  <g fill="none" stroke="#4d4d4f" stroke-width="1.6">
    <!-- Row 1 left to right -->
    <path d="M206 83 L246 83" stroke="#ee0000" marker-end="url(#arr2-red)"/>
    <path d="M434 83 L474 83" stroke="#ee0000" marker-end="url(#arr2-red)"/>
    <path d="M662 83 L702 83" stroke="#ee0000" marker-end="url(#arr2-red)"/>
    <!-- Handoff right: Row 1 -> Row 2 -->
    <path d="M802 126 L802 194" stroke="#ee0000" marker-end="url(#arr2-red)"/>
    <!-- Row 2 right to left -->
    <path d="M626 239 L580 239" marker-end="url(#arr2)"/>
    <path d="M322 239 L276 239" stroke="#ee0000" marker-end="url(#arr2-red)"/>
    <!-- Continuous feedback loop left -->
    <path d="M113 196 L113 128" stroke="#ee0000" stroke-dasharray="5 3" marker-end="url(#arr2-red)"/>
  </g>

  <text x="790" y="164" text-anchor="end" font-family="Red Hat Mono, monospace" font-size="10" fill="var(--muted)">Experiment Run + Traces</text>
  <text x="124" y="164" text-anchor="start" font-family="Red Hat Mono, monospace" font-size="10" fill="var(--red-deep)">Continuous trace &amp; prompt loop</text>

  <!-- Row 1 Nodes -->
  <g class="arch-node" data-title="1. Prompt Template &amp; OpenAI Client" data-sub="mlflow.genai.load_prompt + autolog()" data-tip="Client loads a versioned prompt from MLflow Prompt Registry, calls mlflow.openai.autolog(), and targets the MaaS gateway base_url with a subscription API key.">
    <rect x="20" y="40" width="186" height="86" rx="7" fill="var(--surface)" stroke="#0066cc" stroke-width="1.6"/>
    <text x="113" y="67" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="var(--ink)">1. Prompt &amp; Client</text>
    <text x="113" y="87" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="var(--muted)">Prompt Registry + SDK</text>
    <text x="113" y="106" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="var(--info)">mlflow.openai.autolog()</text>
  </g>

  <g class="arch-node" data-title="2. MaaS Gateway (RHCL / Kuadrant)" data-sub="/v1/chat/completions" data-tip="Enforces AuthPolicy identity, MaaSSubscription token-rate limits, and priority routing before forwarding the OpenAI-compatible request to the model backend.">
    <rect x="248" y="40" width="186" height="86" rx="7" fill="var(--red-soft)" stroke="#ee0000" stroke-width="1.7"/>
    <text x="341" y="67" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="var(--ink)">2. MaaS Gateway</text>
    <text x="341" y="87" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="var(--muted)">Auth · Token Rate Limits</text>
    <text x="341" y="106" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="var(--red-deep)">/v1/chat/completions</text>
  </g>

  <g class="arch-node" data-title="3. vLLM Inference Server" data-sub="KServe / llm-d Runtime" data-tip="Executes generation on GPU/accelerator, returning streamed or batch completions together with prompt_tokens, completion_tokens, and server-side TTFT telemetry.">
    <rect x="476" y="40" width="186" height="86" rx="7" fill="var(--surface)" stroke="#4d4d4f" stroke-width="1.6"/>
    <text x="569" y="67" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="var(--ink)">3. vLLM Inference</text>
    <text x="569" y="87" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="var(--muted)">KServe / llm-d Engine</text>
    <text x="569" y="106" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="var(--muted)">Tokens · TTFT · Usage</text>
  </g>

  <g class="arch-node" data-title="4. MLflow Trace Span Tree" data-sub="Traces tab · OTLP / Autolog" data-tip="Stores full span trees (CHAIN, LLM, RETRIEVER, GUARDRAIL) with inputs, outputs, latency, and token metrics in the workspace experiment; older payloads archive to S3.">
    <rect x="704" y="40" width="196" height="86" rx="7" fill="#151515" stroke="#ee0000" stroke-width="1.8"/>
    <text x="802" y="67" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="#ffffff">4. MLflow Trace Span</text>
    <text x="802" y="87" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="#d5d5d5">Latency · Tokens · Prompts</text>
    <text x="802" y="106" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="#f56e6e">Experiments (MLflow)</text>
  </g>

  <!-- Row 2 Nodes (Right to Left) -->
  <g class="arch-node" data-title="5. EvalHub Benchmark &amp; EvalCard" data-sub="MLFLOW_TRACKING_URI · results.mlflow_experiment_url" data-tip="EvalHub runs standardized accuracy, safety, and latency suites (lm-eval, garak, guidellm), logs pass/fail scores and JSON EvalCard artifacts into MLflow for side-by-side comparison.">
    <rect x="626" y="196" width="274" height="86" rx="7" fill="var(--ok-soft)" stroke="#3e8635" stroke-width="1.6"/>
    <text x="763" y="223" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="var(--ink)">5. EvalHub Score &amp; EvalCard</text>
    <text x="763" y="243" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="var(--muted)">lm-eval · garak · guidellm benchmarks</text>
    <text x="763" y="262" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="var(--ok-deep)">Logs metrics + EvalCard to MLflow</text>
  </g>

  <g class="arch-node" data-title="6. Model Registry Version &amp; Promotion" data-sub="ModelRegistry CR · OCI ModelCar" data-tip="Validated artifacts are packaged as oci:// ModelCar images and registered with custom properties linking MLflow run URL, EvalCard pass status, and promotion stage (candidate -> production).">
    <rect x="322" y="196" width="256" height="86" rx="7" fill="#151515" stroke="#ee0000" stroke-width="1.8"/>
    <text x="450" y="223" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="#ffffff">6. Model Registry Version</text>
    <text x="450" y="243" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="#d5d5d5">OCI ModelCar + Lineage Properties</text>
    <text x="450" y="262" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="#f56e6e">stage: candidate → production</text>
  </g>

  <g class="arch-node" data-title="7. Production Serving (KServe / MaaS)" data-sub="Deploy from Registry -> MaaSModelRef" data-tip="One-click dashboard or GitOps deploy creates a KServe InferenceService/LLMInferenceService from the registered version and attaches a MaaSModelRef for governed production consumption.">
    <rect x="20" y="196" width="254" height="86" rx="7" fill="var(--red-soft)" stroke="#ee0000" stroke-width="1.8"/>
    <text x="147" y="223" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="13" font-weight="700" fill="var(--ink)">7. Production Serving</text>
    <text x="147" y="243" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="11" fill="var(--muted)">KServe Deployment + MaaSModelRef</text>
    <text x="147" y="262" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="10" fill="var(--red-deep)">Governed API · AI Asset Endpoint</text>
  </g>

  <!-- Bottom note -->
  <text x="20" y="312" font-family="Red Hat Text, sans-serif" font-size="10.5" fill="var(--muted)">Tip: Every span and EvalHub score stays anchored to the OpenShift project workspace, giving audit-ready lineage before Model Registry promotion.</text>
</svg>"""


def build_verified_and_audit() -> str:
    quick_map = """<div class="map-grid">
  <a class="map-tile" href="#arch"><span class="mn">00</span><span>Architecture &amp; Trace Diagrams</span></a>
  <a class="map-tile" href="#step-1"><span class="mn">01</span><span>Enable MLflow Operator</span></a>
  <a class="map-tile" href="#step-2"><span class="mn">02</span><span>Deploy MLflow CR &amp; Storage</span></a>
  <a class="map-tile" href="#step-3"><span class="mn">03</span><span>Workbench &amp; CLI Tracking</span></a>
  <a class="map-tile" href="#step-4"><span class="mn">04</span><span>MaaS GenAI Tracing &amp; Prompts</span></a>
  <a class="map-tile" href="#step-5"><span class="mn">05</span><span>Model Registry &amp; Catalog</span></a>
  <a class="map-tile" href="#step-6"><span class="mn">06</span><span>Feed EvalHub &amp; EvalCards</span></a>
  <a class="map-tile" href="#step-7"><span class="mn">07</span><span>OCI ModelCar &amp; Promotion</span></a>
</div>"""

    baseline_body = """<div class="tw"><table>
  <thead><tr><th>Component</th><th>RHOAI 3.5 Version / State</th><th>Scope &amp; Namespace</th><th>Key Config Contract</th></tr></thead>
  <tbody>
    <tr><td><b>MLflow Operator</b></td><td><code>mlflowoperator: Managed</code> (default <code>Removed</code>); MLflow <code>3.13.0</code> GA / <code>3.14.0</code> on 3.5.4</td><td>Cluster-scoped <code>MLflow</code> CR named <code>mlflow</code> in <code>redhat-ods-applications</code></td><td>Requires SDK <code>mlflow[kubernetes]&gt;=3.11</code>; <code>OdhDashboardConfig.spec.dashboardConfig.mlflow</code> is deprecated (do not confuse with active <code>mlflowPipelines</code>).</td></tr>
    <tr><td><b>Model Registry</b></td><td><code>modelregistry: Managed</code> (default on fresh 3.5 installs); v<code>0.3.10</code> on 3.5.4</td><td><code>ModelRegistry</code> CRs in <code>rhoai-model-registries</code> (immutable once set)</td><td>Production requires external PostgreSQL 16.x (or single-writer MySQL) with TLS CA; operator fixes pod at <code>replicas: 1</code>.</td></tr>
    <tr><td><b>Model Catalog</b></td><td>Bundled with <code>modelregistry</code> module</td><td><code>Catalog</code> CR + <code>model-catalog-sources</code> CM in <code>rhoai-model-registries</code></td><td>Disposable <code>emptyDir</code> Postgres; built-in Red Hat AI + Validated benchmarks + Safety &amp; Security insights work offline.</td></tr>
    <tr><td><b>EvalHub Bridge</b></td><td><code>trustyai.opendatahub.io/v1</code> <code>EvalHub</code> CR</td><td>Dedicated tenant/service namespace (avoid <code>redhat-ods-applications</code>)</td><td>Must set <code>MLFLOW_TRACKING_URI</code> in <code>spec.env</code> or experiment jobs fail with <code>mlflow_required_for_experiment</code>.</td></tr>
  </tbody>
</table></div>"""

    audit_body = """<p>Audited legacy deliverable <code>deliverables/model-catalog-registry-production-guide.html</code> (written Oct 15, 2026) against RHOAI 3.5 product documentation and incorporated its strongest production patterns while fixing gaps:</p>
<div class="tw"><table>
  <thead><tr><th>Audit Dimension</th><th>Legacy Deliverable Finding</th><th>Correction / Enhancement in This Runbook</th></tr></thead>
  <tbody>
    <tr><td><b>Scope &amp; Lifecycle</b></td><td>Covered Model Registry and Model Catalog only; omitted MLflow Operator, experiment tracking, MaaS GenAI tracing, Prompt Registry, and EvalHub integration.</td><td>Unified full RHOAI 3.5 lifecycle: MLflow Operator &rarr; Workbench/CLI tracking &rarr; MaaS <code>mlflow.openai.autolog()</code> &rarr; EvalHub EvalCards &rarr; Model Registry &rarr; KServe/MaaS serving.</td></tr>
    <tr><td><b>RHOAI 3.5 Features</b></td><td>Missing RHOAI 3.5 dashboard flows: <b>Register and store</b> (async OCI ModelCar packaging via <code>olot</code>), <b>Model performance view</b> (Pareto-optimal filtering, Cold start load time, Minimum vRAM, Container size), and <b>Safety &amp; security insights</b>.</td><td>Documented all RHOAI 3.5 Catalog &amp; ModelCar flows with exact dashboard navigation (<code>AI hub &rarr; Models &rarr; Catalog</code> / <code>Registry</code>) and offline-capable security insights.</td></tr>
    <tr><td><b>Epistemic Hygiene</b></td><td>Blended operator-source-derived knobs (<code>Catalog</code> CR <code>spec.proxy</code>, <code>hf</code> ConfigMap source, <code>enable_database_upgrade</code>) with documented procedures.</td><td>Preserved the valuable HA 1-replica reality and proxy/TLS guidance, explicitly tagging source-derived vs. documented RHOAI 3.5 fields so PoC teams verify CRD schemas before committing.</td></tr>
    <tr><td><b>Red Hat Brand &amp; UX</b></td><td>Used off-brand palette (<code>#c9190b</code>, <code>#fbfaf8</code>), system fonts, zero official Red Hat logos/icons, open walls of YAML, and no Fortune 500 footer.</td><td>Rebuilt on <code>poc_theme.py</code>: official <code>#EE0000</code>/<code>#151515</code> palette, Red Hat Display/Text/Mono stacks, embedded SKU/component icons, collapsed copy-ready drawers, 2 interactive SVGs, and persistent progress tracking.</td></tr>
  </tbody>
</table></div>"""

    return (
        quick_map
        + pt.fold_note(
            "RHOAI 3.5.4 Platform Baseline &amp; Compatibility Matrix",
            baseline_body,
            kind="ok",
            hint="Versions &amp; CRDs",
        )
    )


def build_sections() -> str:
    parts: list[str] = []

    # ── Phase 0: Architecture ────────────────────────────────────────────────
    parts.append(phase_band("PHASE 0 · ARCHITECTURE & DATA FLOW", "Platform Topology & GenAI Promotion Loop", "5 min read"))
    parts.append(
        f'<section id="arch">\n'
        f'  {step_header("00", "Platform Blueprint", "Interactive Architecture & Tracing Flow", "ICO_STD_ARCHITECT", checkable=False)}\n'
        f'  <p class="lede">Follow an experiment from its MLflow run to a model version.</p>\n'
        f'  {pt.arch_diagram("Diagram 1 · MLflow & Model Registry Platform Architecture (RHOAI 3.5)", build_svg_platform_arch(), "RHOAI 3.5 Unified Control Plane", "MLflow 3.14.0 + Model Registry v0.3.10", "Hover or click any component to inspect CRDs, namespaces, RBAC enforcement, and persistence layers.")}\n'
        f'  {pt.arch_diagram("Diagram 2 · GenAI Tracing, EvalHub Scoring & Promotion Flow", build_svg_tracing_promotion(), "Closed-Loop GenAI Lifecycle", "MaaS -> MLflow -> EvalHub -> Registry -> KServe", "Hover or click any stage to inspect tracing spans, EvalCard generation, and ModelCar promotion.")}\n'
        f'</section>'
    )

    # ── Phase 1: Enable MLflow Platform & Storage ────────────────────────────
    parts.append(phase_band("PHASE 1 · PLATFORM ENABLEMENT", "Enable MLflow Operator & Deploy Cluster Instance", "~15 min"))

    # Step 1
    s1_cli = """# 1. Inspect current DataScienceCluster name
oc get datasciencecluster

# 2. Enable MLflow Operator (default managementState is Removed)
oc patch datasciencecluster default-dsc \\
  --type=merge \\
  -p '{"spec":{"components":{"mlflowoperator":{"managementState":"Managed"}}}}'

# 3. Verify operator pod and DSC status
oc get pods -n redhat-ods-applications -l app=mlflow-operator --field-selector status.phase=Running
oc get datasciencecluster default-dsc -o jsonpath='{.status.installedComponents.mlflowoperator}{"\\n"}'
# Expected: true"""

    s1_notes = """<div class="mini-note warn">
  <h5>Deprecated Dashboard Flag Trap (RHOAI 3.4+)</h5>
  <p>Do <b>not</b> edit <code>OdhDashboardConfig.spec.dashboardConfig.mlflow</code> — it is deprecated and has no effect. Setting <code>mlflowoperator: Managed</code> in <code>DataScienceCluster</code> automatically exposes <b>Develop &amp; train &rarr; Experiments (MLflow)</b> and configures the notebook controller with <code>MLFLOW_ENABLED=true</code> and <code>GATEWAY_URL</code>.</p>
</div>
<div class="mini-note">
  <h5>Keep mlflowPipelines Distinct</h5>
  <p><code>OdhDashboardConfig.spec.dashboardConfig.mlflowPipelines</code> remains <b>active</b> and controls whether AI Pipeline run tables display the MLflow experiment column.</p>
</div>"""

    parts.append(
        f'<section id="step-1" data-step="s1">\n'
        f'  {step_header("01", "Step 01 · Control Plane", "Enable the MLflow Operator in DataScienceCluster", "ICO_COMP_OPERATOR")}\n'
        f'  <p class="lede">Set <code>mlflowoperator</code> to <code>Managed</code> in the DataScienceCluster.</p>\n'
        f'  {pt.fold_code("CLI · Patch DataScienceCluster & Verify MLflow Operator", s1_cli, "bash")}\n'
        f'  {pt.fold_note("Dashboard Flag Deprecation & Notebook Controller Wiring", s1_notes, kind="warn", hint="Gotchas")}\n'
        f'</section>'
    )

    # Step 2
    s2_secrets = """# Create PostgreSQL backend URI secret in redhat-ods-applications
cat <<'EOF' | oc apply -f -
apiVersion: v1
kind: Secret
metadata:
  name: mlflow-db-credentials
  namespace: redhat-ods-applications
type: Opaque
stringData:
  backend-store-uri: "postgresql+psycopg2://mlflow:<strong-password>@pg-rw.db.svc.cluster.local:5432/mlflow?sslmode=verify-full"
---
# Create S3-compatible artifact storage secret in redhat-ods-applications
apiVersion: v1
kind: Secret
metadata:
  name: mlflow-s3-credentials
  namespace: redhat-ods-applications
type: Opaque
stringData:
  AWS_ACCESS_KEY_ID: "<your_s3_access_key>"
  AWS_SECRET_ACCESS_KEY: "<your_s3_secret_key>"
  AWS_DEFAULT_REGION: "us-east-1"
  MLFLOW_S3_ENDPOINT_URL: "https://minio.storage.svc.cluster.local:9000"
EOF"""

    s2_prod_cr = """# Cluster-scoped MLflow CR (must be named 'mlflow') — Production HA + S3 Proxy + Trace Archival
cat <<'EOF' | oc apply -f -
apiVersion: mlflow.opendatahub.io/v1
kind: MLflow
metadata:
  name: mlflow
  namespace: redhat-ods-applications
spec:
  replicas: 2
  backendStoreUriFrom:
    name: mlflow-db-credentials
    key: backend-store-uri
  artifactsDestination: "s3://my-mlflow-bucket/artifacts"
  serveArtifacts: true
  envFrom:
    - secretRef:
        name: mlflow-s3-credentials
  traceArchival:
    enabled: true
    schedule: "0 */6 * * *"
    location: "s3://my-mlflow-bucket/trace-archive"
    retention: "30d"
    maxTracesPerPass: 1000
EOF

# Verify MLflow pods, CR status, and Trace Archival CronJob
oc get mlflow mlflow -o wide
oc get pods,cronjob -n redhat-ods-applications | grep -i mlflow"""

    s2_dev_and_override = """# PoC: SQLite on a PVC plus S3 artifact serving.
# Create the ObjectBucketClaim and export the two variables in the live PoC section first.
envsubst < manifests/02-mlflow.yaml.in | oc apply --validate=strict -f -
oc -n redhat-ods-applications rollout status deployment/mlflow --timeout=10m

# Option B: Per-Project S3 Artifact Override (namespace-scoped, MUST be named 'mlflow')
# Note: Clients access S3 directly when MLflowConfig overrides storage (serveArtifacts bypassed).
apiVersion: v1
kind: Secret
metadata:
  name: mlflow-artifact-connection
  namespace: my-ds-project
  annotations:
    opendatahub.io/connection-type-protocol: "s3"
type: Opaque
stringData:
  AWS_ACCESS_KEY_ID: "<project_s3_key>"
  AWS_SECRET_ACCESS_KEY: "<project_s3_secret>"
  AWS_S3_BUCKET: "ds-team-bucket"
  AWS_S3_ENDPOINT: "https://minio.storage.svc.cluster.local:9000"
---
apiVersion: mlflow.kubeflow.org/v1
kind: MLflowConfig
metadata:
  name: mlflow
  namespace: my-ds-project
spec:
  artifactRootSecret: mlflow-artifact-connection
  artifactRootPath: mlflow-artifacts"""

    s2_rbac_notes = """<div class="tw"><table>
  <thead><tr><th>Mechanism</th><th>RHOAI 3.5 Behavior</th></tr></thead>
  <tbody>
    <tr><td><b>Workspace Isolation</b></td><td>Every OpenShift Project maps 1:1 to an MLflow Workspace. Workspaces are created/deleted via OpenShift Projects, never via the MLflow API. Default artifact path: <code>&lt;default_artifact_root&gt;/workspaces/&lt;project_name&gt;</code>.</td></tr>
    <tr><td><b>K8s RBAC Enforcement</b></td><td>Every API call runs a <code>SelfSubjectAccessReview</code> against pseudo-resources in <code>mlflow.kubeflow.org</code> (<code>experiments</code>, <code>registeredmodels</code>, <code>datasets</code>) inside the target project namespace. Standard OpenShift <code>view</code>, <code>edit</code>, and <code>admin</code> roles aggregate <code>mlflow-view</code> and <code>mlflow-edit</code> automatically; service accounts use <code>mlflow-integration</code>. Supports <code>resourceName</code> scoping per experiment.</td></tr>
    <tr><td><b><code>serveArtifacts</code> Rule</b></td><td>When <code>serveArtifacts: true</code>, leave <code>defaultArtifactRoot</code> unset so it defaults to <code>mlflow-artifacts:/</code>. Setting it to <code>s3://</code> bypasses the tracking server proxy. Never pair <code>serveArtifacts: true</code> with <code>file://</code> + <code>spec.storage</code>.</td></tr>
    <tr><td><b>TLS &amp; CA Trust</b></td><td>For custom/self-signed CAs, add the root PEM to OpenShift's cluster-wide CA or RHOAI's <code>odh-trusted-ca-bundle</code> ConfigMap (<code>ca-bundle.crt</code> / <code>odh-ca-bundle.crt</code>). Set <code>MLFLOW_TRACKING_INSECURE_TLS=true</code> only for disposable PoC clusters.</td></tr>
  </tbody>
</table></div>"""

    parts.append(
        f'<section id="step-2" data-step="s2">\n'
        f'  {step_header("02", "Step 02 · Tracking Server", "Deploy Cluster-Scoped MLflow CR (PostgreSQL, S3 & TLS)", "ICO_STD_CLUSTER")}\n'
        f'  <p class="lede">Create the cluster MLflow instance and configure its database and artifact storage.</p>\n'
        f'  {pt.fold_code("YAML · PostgreSQL & S3 Secrets (redhat-ods-applications)", s2_secrets, "YAML")}\n'
        f'  {pt.fold_code("YAML · Production MLflow CR (replicas: 2, serveArtifacts, Trace Archival)", s2_prod_cr, "YAML")}\n'
        f'  {pt.fold_code("YAML · Minimal PoC CR (SQLite) & Per-Project MLflowConfig Override", s2_dev_and_override, "YAML")}\n'
        f'  {pt.fold_note("Workspace RBAC, Pseudo-Resources, serveArtifacts & TLS Rules", s2_rbac_notes, kind="info", hint="Deep dive")}\n'
        f'</section>'
    )

    # ── Phase 2: Experiment Tracking & GenAI Tracing with MaaS ───────────────
    parts.append(phase_band("PHASE 2 · TRACKING & GENAI TRACING", "Log Experiments & Trace Live MaaS Endpoints", "~20 min"))

    # Step 3
    s3_wb = """# Dashboard-created workbenches get this annotation automatically when
# Dashboard, MLflow, and Workbenches are all Managed in DataScienceCluster.
# For GitOps / CLI-managed Notebook CRs (workbench MUST be stopped first):
oc annotate notebook my-workbench -n my-ds-project \\
  opendatahub.io/mlflow-instance=mlflow

# After starting the workbench, verify injected env vars and RoleBinding
POD=$(oc get pods -n my-ds-project -l notebook-name=my-workbench -o jsonpath='{.items[0].metadata.name}')
oc exec -n my-ds-project "$POD" -c my-workbench -- env | grep MLFLOW
# Expected:
#   MLFLOW_TRACKING_URI=https://<gateway_hostname>/mlflow
#   MLFLOW_K8S_INTEGRATION=true
#   MLFLOW_TRACKING_AUTH=kubernetes-namespaced

oc get rolebinding my-workbench-mlflow -n my-ds-project"""

    s3_cli_auth = """# 1. Install compatible SDK (pre-installed in RHOAI 3.4+ non-minimal workbenches)
pip install "mlflow[kubernetes]>=3.11"

# 2. Discover gateway URL for MLflow
DASHBOARD_HOST=$(oc get route -n openshift-ingress -o jsonpath='{.items[?(@.metadata.name=="data-science-gateway")].spec.host}' 2>/dev/null || oc get gateway data-science-gateway -n openshift-ingress -o jsonpath='{.spec.listeners[0].hostname}')
export MLFLOW_TRACKING_URI="https://${DASHBOARD_HOST}/mlflow"

# 3a. Recommended: Kubernetes-native auth (reads SA token in-pod or active kubeconfig locally)
export MLFLOW_TRACKING_AUTH="kubernetes-namespaced"

# 3b. Manual PoC fallback (non-production only)
# export MLFLOW_TRACKING_TOKEN="$(oc whoami --show-token)"
# export MLFLOW_WORKSPACE="my-ds-project"

# Optional for self-signed PoC TLS (prefer REQUESTS_CA_BUNDLE in production)
# export MLFLOW_TRACKING_INSECURE_TLS=true

# 4. Verify workspace connectivity
python -c "import mlflow; print(mlflow.list_workspaces())" """

    s3_track_py = """import json, tempfile, mlflow

# Optional override if targeting another authorized OpenShift project
# mlflow.set_workspace("my-ds-project")

mlflow.set_experiment("poc-granite-finetune")

with mlflow.start_run(run_name="lora-r16-baseline") as run:
    mlflow.log_params({
        "base_model": "ibm-granite/granite-3.3-8b-instruct",
        "lora_r": 16,
        "learning_rate": 2e-4,
        "epochs": 3,
    })
    for step, (loss, acc) in enumerate([(0.62, 0.78), (0.39, 0.87), (0.24, 0.93)], start=1):
        mlflow.log_metric("eval_loss", loss, step=step)
        mlflow.log_metric("eval_accuracy", acc, step=step)

    mlflow.set_tags({"owner": "ai-platform-poc", "stage": "candidate"})

    # Log artifact (proxied via mlflow-artifacts:/ when serveArtifacts: true)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tf:
        json.dump({"dataset": "enterprise-qa-v1", "samples": 1200}, tf)
        mlflow.log_artifact(tf.name, artifact_path="metadata")

    print("Logged MLflow Run ID:", run.info.run_id)"""

    s3_notes = """<div class="mini-note stop">
  <h5>Validating Webhook Trap: Stopping Before Removing Annotation</h5>
  <p>Removing <code>opendatahub.io/mlflow-instance-</code> from a running <code>Notebook</code> CR is rejected by a validating webhook. You must first stop the workbench (via Dashboard or <code>oc annotate notebook &lt;name&gt; kubeflow-resource-stopped=true</code>), wait for the pod to terminate, and then remove the annotation.</p>
</div>
<div class="mini-note warn">
  <h5>Environment Variable Name &amp; S3 Artifact Caveat</h5>
  <p>RHOAI 3.5 MLflow uses <code>MLFLOW_WORKSPACE</code> (not <code>MLFLOW_TRACKING_WORKSPACE</code>) when setting the workspace manually, or <code>mlflow.set_workspace("&lt;project&gt;")</code> in Python. With <code>MLFLOW_TRACKING_AUTH=kubernetes-namespaced</code>, the workspace is derived automatically from the pod namespace or active <code>oc project</code>. Note that auto-injected workbenches do not auto-wire direct S3 credentials for <code>MLflowConfig</code> overrides; enable <code>serveArtifacts: true</code> on the cluster <code>MLflow</code> CR for seamless client artifact uploads.</p>
</div>"""

    parts.append(
        f'<section id="step-3" data-step="s3">\n'
        f'  {step_header("03", "Step 03 · Experiment Tracking", "Connect Workbenches & CLI and Log Runs", "ICO_STD_DEVELOPER")}\n'
        f'  <p class="lede">Choose a workspace and log parameters, metrics and an artifact.</p>\n'
        f'  {pt.fold_code("CLI · Verify Auto-Injected Workbench Env Vars & RoleBinding", s3_wb, "bash")}\n'
        f'  {pt.fold_code("CLI · Local Workstation / Pod SDK Authentication & Workspace Test", s3_cli_auth, "bash")}\n'
        f'  {pt.fold_code("Python · Log Experiment Parameters, Step Metrics & Artifacts", s3_track_py, "python")}\n'
        f'  {pt.fold_note("Workbench Webhook Guardrails & Env Var Gotchas", s3_notes, kind="stop", hint="Important caveats")}\n'
        f'</section>'
    )

    # Step 4
    s4_trace_py = """import os
import mlflow
from openai import OpenAI

# 1. Point MLflow at your RHOAI workspace & enable OpenAI autolog tracing
mlflow.set_experiment("maas-genai-tracing-poc")
mlflow.openai.autolog()  # Auto-captures LLM spans, prompts, completions, latency & tokens

# 2. Configure OpenAI client against your live MaaS Gateway endpoint
client = OpenAI(
    base_url=os.environ["MAAS_ENDPOINT_URL"],  # e.g. https://maas.<apps-domain>/maas-models/granite-3-8b/v1
    api_key=os.environ["MAAS_API_KEY"],        # MaaS subscription token / API key
)

@mlflow.trace(name="rag_maas_pipeline", span_type="CHAIN")
def ask_enterprise_assistant(question: str, context: str) -> str:
    # Nested LLM call is automatically linked under the parent CHAIN span
    resp = client.chat.completions.create(
        model=os.environ.get("MAAS_MODEL_NAME", "granite-3-8b-instruct"),
        temperature=0.2,
        max_tokens=256,
        messages=[
            {"role": "system", "content": "Answer strictly using the provided context."},
            {"role": "user", "content": f"Context: {context}\\n\\nQuestion: {question}"},
        ],
    )
    return resp.choices[0].message.content

answer = ask_enterprise_assistant(
    question="How does MLflow authorize API calls on RHOAI 3.5?",
    context="MLflow runs Kubernetes SelfSubjectAccessReview against mlflow.kubeflow.org pseudo-resources per project namespace.",
)
print(answer)
# Inspect trace spans in Dashboard: Develop & train -> Experiments (MLflow) -> GenAI -> Traces"""

    s4_prompts_py = """import mlflow

# Register a versioned system prompt with {{variable}} templates (stored in MLflow Prompt Registry)
prompt = mlflow.genai.register_prompt(
    name="enterprise-rag-system-prompt",
    template=(
        "You are a Red Hat OpenShift AI assistant for {{team_name}}. "
        "Cite policy {{policy_id}} and never fabricate cluster commands."
    ),
    commit_message="v1: add strict grounding and policy citation",
)
print(f"Registered prompt {prompt.name} v{prompt.version}")

# Load a specific version in application code or GenAI Studio Playground
loaded = mlflow.genai.load_prompt(f"prompts:/{prompt.name}/{prompt.version}")
rendered = loaded.format(team_name="Platform Engineering", policy_id="SEC-402")
print(rendered)

# Optional (Tech Preview): Label a shared namespace as Global Prompt Registry
# oc label namespace shared-prompts opendatahub.io/global-mlflow-workspace=true
# Operator auto-creates odh-group-mlflow-view / odh-group-mlflow-edit RoleBindings within ~60s."""

    s4_notes = """<div class="mini-note">
  <h5>Gen AI Playground Built-in OTel Tracing (Tech Preview)</h5>
  <p>In addition to SDK <code>mlflow.openai.autolog()</code>, enabling the platform observability stack (<code>data-science-collector-collector</code>) plus the <code>genAiTracing</code> feature flag lets the Playground emit OpenTelemetry traces directly into MLflow. Look for root span service <code>gen-ai-bff</code> with <code>GUARDRAIL</code> child spans and inline <b>Response latency</b>, <b>Tokens</b>, and server-side <b>TTFT</b> metrics.</p>
</div>
<div class="mini-note warn">
  <h5>Trace Archival Search Behavior</h5>
  <p>Once the <code>traceArchival</code> CronJob moves span payloads (<code>traces.pb</code>) to S3, traces remain viewable in the UI and searchable by metadata/tags, but full-text payload filters (<code>trace.text</code>, <code>span.content</code>, <code>span.attributes.*</code>) no longer match archived traces. Archival is irreversible.</p>
</div>"""

    parts.append(
        f'<section id="step-4" data-step="s4">\n'
        f'  {step_header("04", "Step 04 · GenAI Observability", "Trace Live MaaS Calls & Version Prompts", "ICO_COMP_OBSERVABILITY")}\n'
        f'  <p class="lede">Enable OpenAI autologging on a MaaS request and save the prompt version.</p>\n'
        f'  {pt.fold_code("Python · Trace MaaS /v1/chat/completions with mlflow.openai.autolog()", s4_trace_py, "python")}\n'
        f'  {pt.fold_code("Python & CLI · MLflow Prompt Versioning & Global Prompt Namespace", s4_prompts_py, "python / bash")}\n'
        f'  {pt.fold_note("Playground OTel Tracing & Trace Archival Search Limits", s4_notes, kind="info", hint="Details")}\n'
        f'</section>'
    )

    # ── Phase 3: Model Registry, Model Catalog & EvalHub Promotion ───────────
    parts.append(phase_band("PHASE 3 · GOVERNANCE & PROMOTION", "Model Registry, EvalHub & OCI ModelCar Deployment", "~25 min"))

    # Step 5
    s5_enable_db = """# 1. Verify modelregistry is Managed in DataScienceCluster (default on fresh 3.5 installs)
oc patch datasciencecluster default-dsc --type=merge -p '{
  "spec":{"components":{"modelregistry":{
    "managementState":"Managed",
    "registriesNamespace":"rhoai-model-registries"
  }}}
}'
oc get ns rhoai-model-registries
oc get deploy model-registry-operator-controller-manager -n redhat-ods-applications

# 2. Pre-create external PostgreSQL 16.x role & DB on your HA primary:
#    CREATE ROLE modelregistry LOGIN PASSWORD '<strong-password>';
#    CREATE DATABASE modelregistry OWNER modelregistry ENCODING 'UTF8';
#    REVOKE ALL ON DATABASE modelregistry FROM PUBLIC;

# 3. Create DB password Secret and CA ConfigMap in rhoai-model-registries
oc -n rhoai-model-registries create secret generic mr-db-credentials \\
  --from-literal=database-password='<strong-password>'

oc -n rhoai-model-registries create configmap mr-db-ca \\
  --from-file=ca.crt=./db-ca.pem"""

    s5_cr_rbac = """# Production ModelRegistry CR (v1beta1) — External HA PostgreSQL with verify-full TLS
# Tip: Copy the version-specific kubeRBACProxy block from a dashboard-created CR first.
cat <<'EOF' | oc apply -f -
apiVersion: modelregistry.opendatahub.io/v1beta1
kind: ModelRegistry
metadata:
  name: prod-registry
  namespace: rhoai-model-registries
spec:
  rest:
    port: 8080
    serviceRoute: enabled
  postgres:
    host: pg-rw.db.example.com
    port: 5432
    database: modelregistry
    username: modelregistry
    passwordSecret:
      name: mr-db-credentials
      key: database-password
    skipDBCreation: true
    sslMode: verify-full
    sslRootCertificateConfigMap:
      name: mr-db-ca
      key: ca.crt
EOF

# Grant access via auto-created OpenShift Group or Project ServiceAccounts RoleBinding
oc adm groups add-users prod-registry-users alice
oc -n rhoai-model-registries create rolebinding mr-ds-project \\
  --role=registry-users-prod-registry \\
  --group=system:serviceaccounts:my-ds-project

# Verify registry readiness
oc get modelregistry,pods -n rhoai-model-registries"""

    s5_catalog = """# Inspect built-in Model Catalog sources (Red Hat AI, Red Hat AI Validated, Other)
oc get cm model-catalog-sources -n rhoai-model-registries -o yaml
oc get deploy,pods -n rhoai-model-registries | grep -i catalog

# Regulated / Air-Gapped Governance: Add curated YAML catalog source (no internet needed)
# Merge into ConfigMap/model-catalog-sources in rhoai-model-registries:
#   sources.yaml:
#     catalogs:
#       - name: Corp Approved Models
#         id: corp_approved
#         type: yaml
#         enabled: true
#         properties:
#           yamlCatalogPath: corp-catalog.yaml
#         labels:
#           - Corp Approved
#
# Note: Hugging Face sources support public non-gated models only and require external egress.
# In proxied clusters, verify Catalog CR (catalogs.aihub.opendatahub.io) proxy inheritance first."""

    s5_ha_notes = """<div class="tw"><table>
  <thead><tr><th>Dimension</th><th>Model Registry (Production)</th><th>Model Catalog (Discovery)</th></tr></thead>
  <tbody>
    <tr><td><b>Persistence &amp; HA</b></td><td><b>External HA PostgreSQL 16.x</b> (Patroni / CloudNativePG / Managed multi-AZ) with single writer DNS + SAN. Operator fixes pod at <code>replicas: 1</code>; HA = HA DB + stateless pod reschedule (or multiple <code>ModelRegistry</code> instances per team).</td><td>Disposable <code>emptyDir</code> PostgreSQL rebuilt from container data image and Git-managed <code>model-catalog-sources</code> on startup. 1 replica (<code>Recreate</code>).</td></tr>
    <tr><td><b>RHOAI 3.5 Insights</b></td><td>Stores registered versions, labels, clickable URL custom properties, OCI ModelCar URIs, and deployment lineage.</td><td><b>Model performance view</b> (Pareto-optimal ranking by TTFT/ITL/E2E/Max RPS, <code>Minimum vRAM</code>, <code>Container size</code>, <code>Cold start load time</code>, vLLM <code>Runtime command</code>) + offline <b>Safety &amp; security insights</b> (OWASP LLM / AVID).</td></tr>
    <tr><td><b>Important Limits</b></td><td>Default in-cluster DB is <b>non-production only</b>. Deleting a <code>ModelRegistry</code> CR does <b>not</b> drop the external database.</td><td>Hugging Face sources reject gated/private models and disconnected clusters. Use YAML catalog sources for air-gapped environments.</td></tr>
  </tbody>
</table></div>"""

    parts.append(
        f'<section id="step-5" data-step="s5">\n'
        f'  {step_header("05", "Step 05 · Governance Layer", "Configure Production Model Registry, RBAC & Catalog", "ICO_COMP_ORCHESTRATOR")}\n'
        f'  <p class="lede">Configure the registry database, then grant project access.</p>\n'
        f'  {pt.fold_code("CLI · Enable Model Registry & Create DB Secret / CA ConfigMap", s5_enable_db, "bash")}\n'
        f'  {pt.fold_code("YAML & CLI · Production ModelRegistry CR & RBAC Grants", s5_cr_rbac, "YAML / bash")}\n'
        f'  {pt.fold_code("CLI · Inspect & Govern Model Catalog Sources", s5_catalog, "bash")}\n'
        f'  {pt.fold_note("Model Registry vs. Model Catalog: HA Reality & RHOAI 3.5 Benchmarks", s5_ha_notes, kind="warn", hint="Architecture rules")}\n'
        f'</section>'
    )

    # Step 6
    s6_evalhub_cr = """# Configure MLflow tracking inside the EvalHub CR (required to avoid mlflow_required_for_experiment)
# Discover existing EvalHub CR first: oc get evalhubs.trustyai.opendatahub.io -A
oc edit evalhub evalhub -n evalhub-system

# Ensure spec.env contains your MLflow endpoint, CA bundle, token path, and workspace:
# spec:
#   env:
#     - name: MLFLOW_TRACKING_URI
#       value: "https://<gateway_hostname>/mlflow"
#     - name: MLFLOW_CA_CERT_PATH
#       value: "/etc/pki/ca-trust/extracted/pem/tls-ca-bundle.pem"
#     - name: MLFLOW_TOKEN_PATH
#       value: "/var/run/secrets/mlflow/token"
#     - name: MLFLOW_WORKSPACE
#       value: "my-ds-project"

# Verify rollout after patching EvalHub CR
oc rollout status deployment/evalhub -n evalhub-system"""

    s6_evalhub_job = """# Submit an EvalHub job wired to an MLflow experiment (REST API)
curl -sS -X POST "${EVALHUB_URL}/api/v1/evaluations/jobs" \\
  -H "Authorization: Bearer $(oc whoami --show-token)" \\
  -H "Content-Type: application/json" \\
  -H "X-Tenant: my-ds-project" \\
  -d '{
    "name": "granite-3-8b-release-gate",
    "model": {
      "url": "https://maas.<apps-domain>/maas-models/granite-3-8b/v1",
      "name": "granite-3-8b-instruct"
    },
    "benchmarks": [
      {"provider_id": "lm_evaluation_harness", "benchmark_id": "mmlu"},
      {"provider_id": "garak", "benchmark_id": "promptinject"}
    ],
    "experiment": {
      "name": "granite-3-8b-promotion-gate"
    }
  }' | jq '{id: .resource.id, state: .status.state}'

# After completion, retrieve the MLflow experiment URL & benchmark metrics
curl -sS -H "Authorization: Bearer $(oc whoami --show-token)" \\
  -H "X-Tenant: my-ds-project" \\
  "${EVALHUB_URL}/api/v1/evaluations/jobs/<job_id>" | jq '{mlflow_url: .results.mlflow_experiment_url, benchmarks: .results.benchmarks}'"""

    s6_notes = """<div class="mini-note ok">
  <h5>How MLflow Feeds EvalHub &amp; Release Gating</h5>
  <p>Each EvalHub benchmark runs as a Kubernetes Job with an isolated <b>adapter</b> container and an authenticated <b>sidecar proxy</b>. The sidecar forwards metrics and a schema-validated JSON <b>EvalCard</b> artifact directly into the configured MLflow experiment—keeping credentials out of custom evaluation code. Teams can then compare candidate runs side by side in the Dashboard (Technology Preview) using Parallel Coordinates or Contour plots before approving Model Registry promotion.</p>
</div>"""

    parts.append(
        f'<section id="step-6" data-step="s6">\n'
        f'  {step_header("06", "Step 06 · Evaluation Bridge", "Connect EvalHub to MLflow for Gated Scoring", "ICO_STD_SCALES")}\n'
        f'  <p class="lede">Point EvalHub at MLflow to store scores and evaluation cards.</p>\n'
        f'  {pt.fold_code("YAML & CLI · Configure MLflow Env Vars on EvalHub CR", s6_evalhub_cr, "YAML / bash")}\n'
        f'  {pt.fold_code("CLI · Submit Experiment-Linked EvalHub Job & Read MLflow URL", s6_evalhub_job, "bash")}\n'
        f'  {pt.fold_note("Sidecar Auth Proxy, EvalCards & Side-by-Side Comparison", s6_notes, kind="ok", hint="How it works")}\n'
        f'</section>'
    )

    # Step 7
    s7_register_py = """import os
from model_registry import ModelRegistry

# Connect to your RHOAI 3.5 Model Registry REST endpoint using OpenShift token
registry = ModelRegistry(
    server_address=os.environ["MODEL_REGISTRY_URL"],  # https://prod-registry-rest.<apps-domain>
    port=443,
    author="ai-platform-poc",
    user_token=os.environ["OC_TOKEN"],
    is_secure=True,
)

# Register a fine-tuned / validated model with clickable MLflow & EvalHub lineage metadata
registered = registry.register_model(
    name="granite-3-8b-enterprise-rag",
    uri="oci://quay.io/my-org/granite-3-8b-enterprise-rag:v1.2-modelcar",
    model_format_name="vLLM",
    model_format_version="1",
    version="1.2.0",
    description="LoRA fine-tuned Granite 3.3 8B validated via EvalHub MMLU + Garak gates",
    metadata={
        "stage": "production",
        "eval_status": "passed",
        "mmlu_acc": 0.68,
        "mlflow_run_url": "https://<gateway_hostname>/mlflow/#/experiments/42/runs/<run_id>",
        "evalhub_job_id": "<job_id>",
        "license": "https://www.apache.org/licenses/LICENSE-2.0",
    },
)
print("Registered model ID:", registered.id)"""

    s7_modelcar = """# Dashboard Workflow: Register and Store as OCI ModelCar (RHOAI 3.5)
# 1. AI hub -> Models -> Registry -> Select registry -> Register model (or Register new version)
# 2. Model location & storage -> Select 'Register and store'
#    - Source: S3 Object storage OR URI (https://, http://, hf://)
#    - Destination: OCI registry (e.g. quay.io), URI (myorg/granite-7b:v1), credentials
# 3. Click Register -> RHOAI launches an async Kubernetes Job using 'olot' + busybox base
#    to layer weights into an OCI ModelCar image and register the oci:// URI.

# Monitor the async Model Transfer Job via CLI (in the target project namespace)
oc get jobs -n my-ds-project -l modelregistry.opendatahub.io/job-type=async-upload
oc get events -n my-ds-project --sort-by='.lastTimestamp' | tail -15"""

    s7_promote = """# 1. Deploy from Model Registry (Dashboard):
#    AI hub -> Registry -> Model -> Version (⋮) -> Deploy
#    - Auto-matches project S3 connections or uses global cluster pull secret for oci:// ModelCar
#    - On Advanced settings: check 'Add as AI asset endpoint' for Playground & MaaS visibility
#
# 2. Verify KServe InferenceService / LLMInferenceService created from Registry
oc get inferenceservice,llminferenceservice -n my-ds-project

# 3. Expose the promoted serving endpoint via Models-as-a-Service (MaaSModelRef)
cat <<'EOF' | oc apply -f -
apiVersion: maas.opendatahub.io/v1alpha1
kind: MaaSModelRef
metadata:
  name: granite-3-8b-enterprise-rag
  namespace: my-ds-project
spec:
  modelRef:
    kind: LLMInferenceService
    name: granite-3-8b-enterprise-rag
EOF

oc get maasmodelref granite-3-8b-enterprise-rag -n my-ds-project -o wide"""

    s7_notes = """<div class="mini-note warn">
  <h5>Promotion &amp; Archival Guardrails</h5>
  <ul>
    <li><b>URI Deployments</b>: Deploying a model registered by direct URI is supported for OCI ModelCar repositories (using the global cluster pull secret for private registries); use <b>Register and store</b> to convert S3 or <code>hf://</code> weights into ModelCar first.</li>
    <li><b>Clickable Audit Trail</b>: Any custom property value formatted as an <code>https://</code> URL (such as <code>mlflow_run_url</code> or license URL) renders as a clickable link in the Model Registry UI.</li>
    <li><b>Archiving Rule</b>: You cannot archive a model or version that has active deployments. Delete its deployments from <b>AI hub &rarr; Deployments</b> first, then archive (reversible via <b>View archived models</b>).</li>
  </ul>
</div>"""

    parts.append(
        f'<section id="step-7" data-step="s7">\n'
        f'  {step_header("07", "Step 07 · Model Promotion", "Register, Package (ModelCar) & Deploy to KServe / MaaS", "ICO_COMP_PLUGIN")}\n'
        f'  <p class="lede">Link the ModelCar version to its run and evaluation before deployment.</p>\n'
        f'  {pt.fold_code("Python · Register Model Version with MLflow & EvalHub Lineage", s7_register_py, "python")}\n'
        f'  {pt.fold_code("Workflow & CLI · Register and Store as OCI ModelCar (olot Job)", s7_modelcar, "bash")}\n'
        f'  {pt.fold_code("YAML & CLI · Deploy to KServe & Expose via MaaSModelRef", s7_promote, "YAML / bash")}\n'
        f'  {pt.fold_note("OCI URI Rules, Clickable Lineage Properties & Archival Constraints", s7_notes, kind="warn", hint="Governance rules")}\n'
        f'</section>'
    )

    # ── Phase 4: Troubleshooting & Sources ───────────────────────────────────
    parts.append(phase_band("PHASE 4 · OPERATIONS & REFERENCE", "Troubleshooting Matrix & Verified Sources", "Day-2 reference"))

    t_rows = [
        ("mlflow", "<code>mlflowoperator</code> enabled but no MLflow UI in Dashboard", "Cluster-scoped <code>MLflow</code> CR named <code>mlflow</code> not yet created, or operator pod not Running.", "Run <code>oc get mlflow mlflow</code> and <code>oc get pods -n redhat-ods-applications -l app=mlflow-operator</code>. Ignore deprecated <code>OdhDashboardConfig.mlflow</code>."),
        ("mlflow", "Artifact upload fails when using PVC (<code>file://</code>) storage", "<code>serveArtifacts: true</code> is unsupported with <code>file://</code> + <code>spec.storage</code>, or <code>defaultArtifactRoot</code> was manually set to <code>s3://</code>.", "Use S3 + PostgreSQL when enabling <code>serveArtifacts: true</code> and omit <code>defaultArtifactRoot</code> so it defaults to <code>mlflow-artifacts:/</code>."),
        ("auth", "SDK returns HTML login page instead of JSON", "Missing or expired OpenShift bearer token, or wrong auth mode.", "Run <code>oc login</code> and export <code>MLFLOW_TRACKING_AUTH=kubernetes-namespaced</code> (or refresh <code>MLFLOW_TRACKING_TOKEN</code>)."),
        ("auth", "403 Forbidden or workspace not found in MLflow SDK", "Caller lacks <code>mlflow.kubeflow.org</code> RBAC in project, or workspace unset.", "Check <code>oc auth can-i create experiments.mlflow.kubeflow.org -n &lt;proj&gt;</code>; set <code>MLFLOW_TRACKING_AUTH=kubernetes-namespaced</code> or <code>MLFLOW_WORKSPACE</code>."),
        ("auth", "Webhook rejects removing <code>opendatahub.io/mlflow-instance</code>", "Notebook lacks <code>kubeflow-resource-stopped</code> annotation (webhook checks annotation, not pod state).", "Stop workbench via Dashboard or <code>oc annotate notebook &lt;name&gt; kubeflow-resource-stopped=true</code>, wait for pod exit, then remove annotation."),
        ("auth", "Workbench starts without <code>MLFLOW_TRACKING_URI</code> (<code>ConnectionError</code>)", "Non-blocking webhook skipped URI injection because Gateway hostname was unavailable at admission, or <code>mlflow-operator-mlflow-integration</code> ClusterRole pending.", "Check <code>oc get events -n &lt;ns&gt; --field-selector reason=MLflowClusterRolePending</code> and restart workbench once Gateway &amp; MLflow CR are Ready."),
        ("tracing", "Archived traces missing from <code>trace.text</code> / <code>span.content</code> queries", "<code>traceArchival</code> CronJob moved span payloads to S3 <code>traces.pb</code>; payload-content filters skip archived traces.", "Filter by trace metadata or tags instead; inspect CronJob logs via <code>oc logs job/&lt;job&gt; -n redhat-ods-applications</code> if archival stalls."),
        ("tracing", "Playground <b>View trace</b> button does not appear", "Observability stack (<code>data-science-collector-collector</code>), <code>genAiTracing</code> flag, or MLflow instance missing.", "Verify collector pod is Running in monitoring namespace and <code>genAiTracing</code> is enabled; retry if trace ingestion is still flushing."),
        ("evalhub", "<code>EvalHub error: mlflow_required_for_experiment</code>", "Job requested an <code>experiment</code> block, but EvalHub CR lacks <code>MLFLOW_TRACKING_URI</code>.", "Add <code>MLFLOW_TRACKING_URI</code> (plus CA/token/workspace env vars) to <code>EvalHub</code> CR <code>spec.env</code> and verify deployment rollout."),
        ("registry", "ModelRegistry pod <code>CrashLoopBackOff</code> (<code>x509</code> or <code>permission denied</code>)", "Missing DB CA ConfigMap, cert SAN mismatch under <code>verify-full</code>, or pre-created DB without <code>skipDBCreation: true</code>.", "Verify <code>sslRootCertificateConfigMap</code> matches DB primary DNS SAN, confirm role owns DB, and set <code>skipDBCreation: true</code>."),
        ("registry", "<code>oc scale deploy/&lt;registry&gt; --replicas=2</code> reverts to 1", "<code>model-registry-operator</code> hard-codes 1 replica per <code>ModelRegistry</code> CR.", "Design HA at the external PostgreSQL layer and deploy separate <code>ModelRegistry</code> CRs per team/environment for isolation."),
        ("registry", "Hugging Face catalog source stuck <b>Starting</b> or TLS error", "Proxy blocks <code>huggingface.co</code>, empty <code>spec.proxy</code> overrides cluster proxy, or TLS-inspecting proxy CA untrusted.", "Test egress from <code>rhoai-model-registries</code>, tunnel <code>huggingface.co</code> without TLS inspection, or switch to offline YAML catalog sources."),
    ]
    tr_html = "\n".join(
        f'<tr data-cat="{cat}"><td>{sym}</td><td>{cause}</td><td>{fix}</td></tr>'
        for cat, sym, cause, fix in t_rows
    )

    parts.append(
        f'<section id="troubleshooting">\n'
        f'  {step_header("TS", "Day-2 Diagnostics", "Filterable Troubleshooting Matrix", "ICO_STD_ALERT", checkable=False)}\n'
        f'  <p class="lede">Search by symptom or filter by component.</p>\n'
        f'  <div class="filter-bar">\n'
        f'    <input id="tSearch" class="filter-input" type="search" placeholder="Search error message, CRD, env var, or symptom...">\n'
        f'    <button type="button" class="fpill active" data-cat="all">All (12)</button>\n'
        f'    <button type="button" class="fpill" data-cat="mlflow">MLflow CR</button>\n'
        f'    <button type="button" class="fpill" data-cat="auth">Auth &amp; RBAC</button>\n'
        f'    <button type="button" class="fpill" data-cat="tracing">Tracing</button>\n'
        f'    <button type="button" class="fpill" data-cat="evalhub">EvalHub</button>\n'
        f'    <button type="button" class="fpill" data-cat="registry">Registry &amp; Catalog</button>\n'
        f'  </div>\n'
        f'  <div class="tw"><table id="tTable">\n'
        f'    <thead><tr><th>Observed Symptom</th><th>Root Cause</th><th>Verification &amp; Fix</th></tr></thead>\n'
        f'    <tbody>\n{tr_html}\n    </tbody>\n'
        f'  </table></div>\n'
        f'</section>'
    )

    sources_body = """<ul>
  <li><code>raw/rhoai/3.5/working-with-mlflow.md</code> — MLflow Operator enablement, <code>MLflow</code> &amp; <code>MLflowConfig</code> CRs, <code>mlflow.kubeflow.org</code> RBAC pseudo-resources, Workbench annotation injection, SDK auth (<code>kubernetes-namespaced</code>), and Trace Archival CronJob.</li>
  <li><code>raw/rhoai/3.5/managing-model-registries.md</code> — <code>modelregistry</code> DSC component, <code>rhoai-model-registries</code> namespace, external PostgreSQL 16.x / MySQL TLS setup, and <code>registry-users-&lt;name&gt;</code> RBAC.</li>
  <li><code>raw/rhoai/3.5/working-with-model-registries.md</code> — Registering versions, async OCI ModelCar transfer jobs (<code>olot</code>), editing metadata, deploying to KServe, and archiving/restoring.</li>
  <li><code>raw/rhoai/3.5/working-with-the-model-catalog.md</code> &amp; <code>manage-and-govern-model-catalog-sources.md</code> — Model performance view (Pareto-optimal, vRAM, cold start), offline Safety &amp; security insights, YAML vs. Hugging Face catalog governance.</li>
  <li><code>raw/rhoai/3.5/evaluating-ai-systems.md</code> &amp; <code>wiki/pages/evalhub-mlflow-required-for-experiment.md</code> — EvalHub <code>MLFLOW_TRACKING_URI</code> configuration, sidecar proxy, and JSON EvalCard logging.</li>
  <li><code>wiki/pages/enabling-playground-tracing.md</code> &amp; <code>wiki/pages/saving-playground-prompts-and-agents.md</code> — Playground OTel tracing (<code>gen-ai-bff</code> / <code>GUARDRAIL</code> spans) and versioned MLflow Prompt Registry.</li>
  <li><code>deliverables/model-catalog-registry-production-guide.html</code> — Audited legacy deliverable for external HA PostgreSQL, <code>v1beta1</code> CR fields, proxy mechanics, and 1-replica HA architecture.</li>
</ul>"""

    rhoai36_mlflow = """<ul>
  <li><strong>MLflow 3.17.0 &amp; Dedicated Agent Observability Nav (GA):</strong> GenAI traces, evaluations, prompts, and feedback move to <strong>Observe &amp; monitor → Agent observability</strong> (the old view toggle inside <em>Experiments</em> is removed).</li>
  <li><strong>High-Scale Traces &amp; Streaming Artifacts (GA):</strong> Denormalized trace/span analytics + nightly SQL rollups keep million-trace views responsive; constant-memory streaming uploads with atomic visibility and automatic presigned S3/Azure/GCS URLs.</li>
  <li><strong>Workspace-Aware Artifact Serving (GA):</strong> Combine <code>--artifacts-only</code> + <code>--enable-workspaces</code> + <code>--workspace-store-uri</code> so MLflow Operator deploys an isolated artifacts-only Deployment/HTTPRoute enforcing workspace RBAC (fails closed if workspace store is unreachable).</li>
  <li><strong>Skill Registry (Tech Preview):</strong> Register, version, alias, tag, and download reusable <code>SKILL.md</code> AI agent skills from Git, OCI images, ZIP archives, or MLflow artifacts with workspace RBAC.</li>
  <li><strong>AI Hub &amp; Data Registry (DSC v3):</strong> <code>spec.components.modelregistry</code> is renamed to <code>spec.components.aiHub</code> (<code>instancesNamespace</code>); Model Catalog simplifies into two default categories (<strong>Red Hat Validated Models</strong> &amp; <strong>Other Models</strong>); <strong>Data Registry (TP)</strong> adds Iceberg REST metadata discovery under <code>spec.components.data.dataRegistry</code>.</li>
</ul>"""

    parts.append(
        f'<section id="rhoai36">\n'
        f'  {step_header("36", "RHOAI 3.6 Upgrades", "MLflow 3.17, Agent Observability, Skill Registry &amp; AI Hub", "ICO_RH_AI", checkable=False)}\n'
        f'  <p class="lede">MLflow upgrades to 3.17.0 with dedicated Agent Observability, streaming/workspace-isolated artifacts, Skill Registry (TP), and DSC v3 AI Hub.</p>\n'
        f'  {pt.fold_note("What&#39;s New in RHOAI 3.6 for MLflow, AI Hub &amp; Data Registry", rhoai36_mlflow, kind="info", hint="5 major 3.6 updates")}\n'
        f'</section>'
    )

    parts.append(
        f'<section id="sources">\n'
        f'  {step_header("REF", "Provenance", "Documentation and wiki references", "ICO_STD_CHECKLIST", checkable=False)}\n'
        f'  <p class="lede">See the documentation for tracking and model registration.</p>\n'
        f'  {pt.fold_note("Full Source Citations & Evidence Map", sources_body, kind="info", hint="7 sources")}\n'
        f'</section>'
    )

    return "\n".join(parts)


def main() -> None:
    rail_items = [
        ("arch", "00", "Architecture & Flow"),
        ("step-1", "01", "Enable MLflow Operator"),
        ("step-2", "02", "Deploy MLflow CR"),
        ("step-3", "03", "Workbench & CLI Tracking"),
        ("step-4", "04", "MaaS Tracing & Prompts"),
        ("step-5", "05", "Model Registry & Catalog"),
        ("step-6", "06", "EvalHub Integration"),
        ("step-7", "07", "ModelCar & Promotion"),
        ("rhoai36", "36", "RHOAI 3.6 Updates"),
        ("troubleshooting", "TS", "Troubleshooting"),
        ("sources", "REF", "Sources"),
    ]

    badges_html = (
        '<span class="chip v">RHOAI 3.6.0 · MLflow 3.17.0</span>'
        '<span class="chip d">AI Hub (DSC v3) · v0.3.17</span>'
        '<span class="chip dark">Agent Observability · Streaming</span>'
        '<span class="chip tp">Skill Registry · Data Registry</span>'
    )

    out = pt.render_subguide(
        module_id="mlflow",
        page_title="05 · MLflow & Model Registry",
        eyebrow="MODULE 05 · EXPERIMENT TRACKING, AGENT OBSERVABILITY & AI HUB · RHOAI 3.6",
        h1="MLflow, Agent Observability &amp; AI Hub Registry",
        subtitle='Track runs, inspect Agent Observability in MLflow 3.17, register models & agent skills.',
        badges_html=badges_html,
        skus=[
            ("ICO_RH_AI", "Red Hat OpenShift AI 3.6.0"),
            ("ICO_RH_OPENSHIFT", "OpenShift 4.22"),
            ("ICO_RH_CONNECTIVITY_LINK", "RH Connectivity Link 1.5.1+"),
        ],
        comps=[
            ("ICO_COMP_OPERATOR", "MLflow Operator"),
            ("ICO_COMP_OBSERVABILITY", "GenAI Tracing & EvalHub"),
            ("ICO_COMP_ORCHESTRATOR", "Model Registry & Catalog"),
            ("ICO_COMP_PLUGIN", "KServe / ModelCar"),
        ],
        verified_html=build_verified_and_audit(),
        sections_html=pt.cluster_execution("mlflow") + build_sections(),
        rail_items=rail_items,
        out_path=OUT_HTML,
    )

    result = pt.verify_html(out)
    print(f"Generated: {out}")
    print(f"Verification: {result}")


if __name__ == "__main__":
    main()
