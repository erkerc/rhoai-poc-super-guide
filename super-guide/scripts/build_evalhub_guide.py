#!/usr/bin/env python3
"""Build the EvalHub & Performance Benchmarking sub-guide for the Red Hat AI PoC Super Guide.

Generates:
  deliverables/rhoai-poc-super-guide/guides/evalhub-runbook.html

Verified against RHOAI 3.5 documentation:
  - raw/rhoai/3.5/evaluating-ai-systems.md
  - raw/rhoai/3.5/release-notes.md
  - wiki/pages/evalhub-mlflow-required-for-experiment.md
  - deliverables/guidellm-benchmark/guidellm-benchmark-guide.html (audited & enhanced)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared"))

import poc_theme as pt  # noqa: E402

OUT_PATH = ROOT / "guides" / "evalhub-runbook.html"


def sec_head(ico_key: str, kicker: str, title: str, check_label: str | None = None) -> str:
    chk = ""
    if check_label:
        chk = (
            '<label class="check-pill">'
            '<input type="checkbox">'
            f'<span>{check_label}</span>'
            '</label>'
        )
    return (
        '<div class="sec-head">'
        '<div class="sec-title-box">'
        f'<div class="sec-ico"><img class="rh-ico s24" src="__{ico_key}__" alt=""></div>'
        f'<div><div class="sec-kicker">{kicker}</div><h2>{title}</h2></div>'
        '</div>'
        f'{chk}'
        '</div>'
    )


def phase_band(kicker: str, title: str, duration: str) -> str:
    return (
        '<div class="phase-band">'
        f'<div><div class="pk">{kicker}</div><div class="pt">{title}</div></div>'
        f'<div class="pd">{duration}</div>'
        '</div>'
    )


def build_svg_evalhub_arch() -> str:
    """Diagram 1: TrustyAI EvalHub Architecture (RHOAI 3.5)."""
    return """<svg viewBox="0 0 920 350" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="TrustyAI EvalHub architecture on Red Hat OpenShift AI 3.5">
  <defs>
    <marker id="arr-d1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#4d4d4f"/>
    </marker>
    <marker id="arr-d1-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#ee0000"/>
    </marker>
    <marker id="arr-d1-ok" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#3e8635"/>
    </marker>
  </defs>

  <!-- Subtle lane backdrops -->
  <rect x="10" y="12" width="182" height="292" rx="8" fill="#f7f7f7" stroke="#d5d5d5" stroke-width="1"/>
  <text x="101" y="30" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="10" font-weight="700" fill="#666666">CALLERS &amp; AUTH</text>

  <rect x="214" y="12" width="218" height="292" rx="8" fill="#f7f7f7" stroke="#d5d5d5" stroke-width="1"/>
  <text x="323" y="30" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="10" font-weight="700" fill="#666666">CONTROL PLANE (TRUSTYAI)</text>

  <rect x="456" y="12" width="222" height="292" rx="8" fill="#fcebeb" fill-opacity="0.35" stroke="#ee0000" stroke-width="1.2" stroke-dasharray="5,4"/>
  <text x="567" y="30" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="10" font-weight="700" fill="#a60000">TENANT NAMESPACE K8S JOB POD</text>

  <rect x="702" y="12" width="208" height="292" rx="8" fill="#f7f7f7" stroke="#d5d5d5" stroke-width="1"/>
  <text x="806" y="30" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="10" font-weight="700" fill="#666666">TARGETS &amp; RESULTS</text>

  <!-- Connectors -->
  <g fill="none" stroke="#4d4d4f" stroke-width="1.6">
    <!-- Caller -> EvalHub Server -->
    <path d="M180 86 L226 86" stroke="#ee0000" marker-end="url(#arr-d1-red)"/>
    <!-- RBAC -> EvalHub Server -->
    <path d="M180 226 L202 226 L202 104 L226 104" marker-end="url(#arr-d1)"/>
    <!-- EvalHub Server <-> Provider Registry -->
    <path d="M323 134 L323 182" marker-end="url(#arr-d1)"/>
    <!-- EvalHub Server -> Job Pod Adapter -->
    <path d="M420 86 L470 86" stroke="#ee0000" marker-end="url(#arr-d1-red)"/>
    <!-- Adapter -> Sidecar -->
    <path d="M567 120 L567 146" marker-end="url(#arr-d1)"/>
    <!-- Test Data -> Adapter -->
    <path d="M498 232 L498 122" stroke-dasharray="3,3" marker-end="url(#arr-d1)"/>
    <!-- Sidecar -> EvalHub callback -->
    <path d="M472 178 L442 178 L442 110 L422 110" stroke="#3e8635" stroke-dasharray="4,3" marker-end="url(#arr-d1-ok)"/>
    <!-- Adapter -> Target Model -->
    <path d="M662 82 L714 82" stroke="#ee0000" marker-end="url(#arr-d1-red)"/>
    <!-- Sidecar -> MLflow -->
    <path d="M662 172 L714 172" stroke="#3e8635" marker-end="url(#arr-d1-ok)"/>
    <!-- Sidecar -> S3 / OCI -->
    <path d="M662 190 L690 190 L690 256 L714 256" marker-end="url(#arr-d1)"/>
  </g>

  <!-- Col 1 Nodes -->
  <g class="arch-node" data-title="User / CI / Dashboard" data-sub="REST /v1 · CLI · Python SDK · UI" data-tip="Submits evaluation jobs with model URL, benchmarks or collections, pass thresholds, and MLflow experiment name. Every call except /api/v1/health sends Authorization: Bearer and X-Tenant headers.">
    <rect x="22" y="50" width="158" height="72" rx="6" fill="#151515" stroke="#ee0000" stroke-width="1.6"/>
    <text x="101" y="80" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="12" font-weight="700" fill="#ffffff">User / CI / Dashboard</text>
    <text x="101" y="99" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.5" fill="#f56e6e">evalhub CLI · SDK · UI</text>
  </g>

  <g class="arch-node" data-title="Multi-Tenant Auth &amp; RBAC" data-sub="TokenReview + SubjectAccessReview" data-tip="Validates bearer tokens via TokenReview and checks SAR permissions on trustyai.opendatahub.io virtual resources (evaluations, collections, providers) and mlflow.kubeflow.org/experiments in the X-Tenant namespace.">
    <rect x="22" y="190" width="158" height="72" rx="6" fill="#ffffff" stroke="#4d4d4f" stroke-width="1.4"/>
    <text x="101" y="220" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11.5" font-weight="700" fill="#151515">Tenant RBAC &amp; SAR</text>
    <text x="101" y="238" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.5" fill="#4d4d4f">X-Tenant + Virtual Roles</text>
  </g>

  <!-- Col 2 Nodes -->
  <g class="arch-node" data-title="EvalHub Server" data-sub="trustyai.opendatahub.io/v1 · PostgreSQL" data-tip="Orchestrates evaluation workflows, persists tenant-scoped job records in PostgreSQL (pgx driver), generates EvalCards, exposes Prometheus /metrics via auto-created ServiceMonitor, and enforces MLFLOW_TRACKING_URI when experiments are requested.">
    <rect x="228" y="46" width="190" height="86" rx="6" fill="#151515" stroke="#ee0000" stroke-width="1.8"/>
    <text x="323" y="74" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="12.5" font-weight="700" fill="#ffffff">EvalHub Server</text>
    <text x="323" y="93" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.5" fill="#c7c7c7">REST /api/v1 · PostgreSQL</text>
    <text x="323" y="111" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9" fill="#f56e6e">MLFLOW_TRACKING_URI</text>
  </g>

  <g class="arch-node" data-title="Provider &amp; Collection Registry" data-sub="System + Tenant ConfigMaps" data-tip="Resolves built-in providers (lm_evaluation_harness 167 tasks, garak 8, guidellm 7, lighteval 24) and collections (leaderboard-v2, safety-and-fairness-v1, toxicity-and-ethical-principles), plus custom BYOF adapters.">
    <rect x="228" y="184" width="190" height="78" rx="6" fill="#ffffff" stroke="#0066cc" stroke-width="1.5"/>
    <text x="323" y="211" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11.5" font-weight="700" fill="#151515">Provider &amp; Collection</text>
    <text x="323" y="227" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11.5" font-weight="700" fill="#151515">Registry</text>
    <text x="323" y="246" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.2" fill="#0066cc">LMEval · Garak · GuideLLM</text>
  </g>

  <!-- Col 3 Nodes (Inside Job Pod) -->
  <g class="arch-node" data-title="Adapter Container" data-sub="LMEval v0.4.8 / Garak / GuideLLM" data-tip="Isolated container running the evaluation framework without cluster credentials. Reads job spec from mounted ConfigMap and datasets from /test_data, queries the target model endpoint, and sends results to the sidecar.">
    <rect x="472" y="48" width="190" height="70" rx="6" fill="#ffffff" stroke="#ee0000" stroke-width="1.5"/>
    <text x="567" y="76" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="12" font-weight="700" fill="#151515">Adapter Container</text>
    <text x="567" y="95" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.2" fill="#4d4d4f">LMEval · Garak · GuideLLM</text>
  </g>

  <g class="arch-node" data-title="Sidecar Proxy Container" data-sub="Projected SA Token · Zero Adapter Creds" data-tip="Authenticates to EvalHub (/events), MLflow, and OCI registries using projected ServiceAccount tokens and cluster service-CA bundle so credentials never enter custom adapter code.">
    <rect x="472" y="148" width="190" height="62" rx="6" fill="#edf7e9" stroke="#3e8635" stroke-width="1.5"/>
    <text x="567" y="174" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11.5" font-weight="700" fill="#151515">Sidecar Proxy</text>
    <text x="567" y="192" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.2" fill="#2e6b24">SA Token · MLflow · OCI</text>
  </g>

  <g class="arch-node" data-title="Test Data Volume (/test_data)" data-sub="S3 Init Container or RO PVC" data-tip="Supplies custom datasets via either an S3 init container (downloads bucket/key prefix) or a read-only RWX/ROX PersistentVolumeClaim mount (no init container needed).">
    <rect x="472" y="232" width="190" height="54" rx="6" fill="#ffffff" stroke="#b8b8b8" stroke-width="1.3"/>
    <text x="567" y="255" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11" font-weight="700" fill="#151515">Test Data (/test_data)</text>
    <text x="567" y="272" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9" fill="#4d4d4f">S3 Init or ReadOnly PVC</text>
  </g>

  <!-- Col 4 Nodes -->
  <g class="arch-node" data-title="Target MaaS / KServe Model" data-sub="OpenAI /v1 · Bearer API Key Secret" data-tip="Live LLMInferenceService or InferenceService behind maas-default-gateway or internal Service. Authenticated via model.auth.secret_ref (api-key) or ServiceAccount token injection.">
    <rect x="716" y="48" width="182" height="68" rx="6" fill="#151515" stroke="#ee0000" stroke-width="1.6"/>
    <text x="807" y="76" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11.5" font-weight="700" fill="#ffffff">MaaS / KServe Model</text>
    <text x="807" y="95" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.2" fill="#f56e6e">/v1/chat/completions</text>
  </g>

  <g class="arch-node" data-title="MLflow Experiment Tracking" data-sub="Runs · Metrics · evalcard.json" data-tip="Required for experiment-enabled jobs and Dashboard comparison. Stores benchmark metrics, hyperparameters, and auto-generated schema-validated evalcard.json run artifacts.">
    <rect x="716" y="138" width="182" height="68" rx="6" fill="#edf7e9" stroke="#3e8635" stroke-width="1.6"/>
    <text x="807" y="166" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11.5" font-weight="700" fill="#151515">MLflow Experiments</text>
    <text x="807" y="185" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.2" fill="#2e6b24">Runs + evalcard.json</text>
  </g>

  <g class="arch-node" data-title="S3 &amp; OCI Artifact Stores" data-sub="Garak Reports · OCI Layers" data-tip="Stores Garak KFP risk-assessment HTML/JSON reports in S3/MinIO and optional long-term OCI artifact layers (Quay.io) for compliance auditing and EU AI Act / FedRAMP provenance.">
    <rect x="716" y="226" width="182" height="62" rx="6" fill="#ffffff" stroke="#0066cc" stroke-width="1.4"/>
    <text x="807" y="252" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11.5" font-weight="700" fill="#151515">S3 / OCI Registry</text>
    <text x="807" y="270" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.2" fill="#0066cc">Garak S3 · Quay OCI</text>
  </g>

  <!-- Bottom Strip -->
  <rect x="10" y="314" width="900" height="26" rx="5" fill="#151515"/>
  <text x="460" y="331" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="10" fill="#d5d5d5">Optional: Red Hat build of Kueue LocalQueue routing (TP)  ·  Auto ServiceMonitor -&gt; Prometheus /metrics  ·  OTLP export (TP)</text>
</svg>"""


def build_svg_dual_track() -> str:
    """Diagram 2: Dual-Track Evaluation & Release Promotion Pipeline."""
    return """<svg viewBox="0 0 920 340" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Dual-Track Evaluation Pipeline combining EvalHub Quality and Safety with GuideLLM Performance SLOs">
  <defs>
    <marker id="arr-d2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#4d4d4f"/>
    </marker>
    <marker id="arr-d2-red" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#ee0000"/>
    </marker>
    <marker id="arr-d2-ok" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 1 L9 5 L0 9 Z" fill="#3e8635"/>
    </marker>
  </defs>

  <!-- Track 1 Swimlane -->
  <rect x="12" y="14" width="640" height="130" rx="8" fill="#e8f2fc" fill-opacity="0.45" stroke="#0066cc" stroke-width="1.2"/>
  <text x="26" y="34" font-family="Red Hat Display,sans-serif" font-size="10.5" font-weight="700" fill="#0066cc">TRACK 1 · QUALITY, RAG &amp; ADVERSARIAL SAFETY (EVALHUB)</text>

  <!-- Track 2 Swimlane -->
  <rect x="12" y="162" width="640" height="130" rx="8" fill="#fef0eb" fill-opacity="0.55" stroke="#f0561d" stroke-width="1.2"/>
  <text x="26" y="182" font-family="Red Hat Display,sans-serif" font-size="10.5" font-weight="700" fill="#b83d10">TRACK 2 · PERFORMANCE &amp; LATENCY SLOS (GUIDELLM v0.7.3)</text>

  <!-- Right Promotion Lane -->
  <rect x="670" y="14" width="238" height="278" rx="8" fill="#f7f7f7" stroke="#d5d5d5" stroke-width="1.2"/>
  <text x="789" y="34" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="10.5" font-weight="700" fill="#151515">RELEASE GOVERNANCE</text>

  <!-- Arrows -->
  <g fill="none" stroke="#4d4d4f" stroke-width="1.7">
    <!-- Track 1 flow -->
    <path d="M198 88 L234 88" marker-end="url(#arr-d2)"/>
    <path d="M422 88 L458 88" marker-end="url(#arr-d2)"/>
    <!-- Track 2 flow -->
    <path d="M198 236 L234 236" marker-end="url(#arr-d2)"/>
    <path d="M422 236 L458 236" marker-end="url(#arr-d2)"/>
    <!-- Convergence to Gate -->
    <path d="M636 88 L684 88" stroke="#ee0000" marker-end="url(#arr-d2-red)"/>
    <path d="M636 236 L660 236 L660 116 L684 116" stroke="#ee0000" marker-end="url(#arr-d2-red)"/>
    <!-- Gate -> Model Registry -->
    <path d="M789 144 L789 186" stroke="#3e8635" stroke-width="2" marker-end="url(#arr-d2-ok)"/>
  </g>

  <!-- Track 1 Nodes -->
  <g class="arch-node" data-title="EvalHub Collections &amp; Criteria" data-sub="leaderboard-v2 · safety-and-fairness-v1" data-tip="Defines weighted benchmark suites and pass thresholds (Benchmark &gt; Collection &gt; Provider) so every candidate model is evaluated identically.">
    <rect x="24" y="52" width="174" height="72" rx="6" fill="#ffffff" stroke="#0066cc" stroke-width="1.5"/>
    <text x="111" y="80" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11.5" font-weight="700" fill="#151515">EvalHub Suites</text>
    <text x="111" y="99" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.2" fill="#0066cc">Collections + Weights</text>
  </g>

  <g class="arch-node" data-title="LM-Eval v0.4.8 &amp; RAGAS" data-sub="Accuracy · Reasoning · Grounding" data-tip="Runs lm_evaluation_harness tasks (MMLU, HellaSwag, GSM8K, TruthfulQA) plus RAGAS metrics (faithfulness, answer_relevancy, context_precision) for RAG pipelines.">
    <rect x="236" y="52" width="186" height="72" rx="6" fill="#ffffff" stroke="#0066cc" stroke-width="1.5"/>
    <text x="329" y="80" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11.5" font-weight="700" fill="#151515">LM-Eval &amp; RAGAS</text>
    <text x="329" y="99" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.2" fill="#4d4d4f">MMLU · GSM8K · RAG</text>
  </g>

  <g class="arch-node" data-title="Garak Automated Red Teaming" data-sub="GA · OWASP Top 10 · Intents ASR" data-tip="Probes target model or guardrailed endpoint with SPO, multilingual translation, and TAP attacks using a separate judge LLM; measures Attack Success Rate (ASR, lower is better).">
    <rect x="460" y="52" width="176" height="72" rx="6" fill="#ffffff" stroke="#0066cc" stroke-width="1.5"/>
    <text x="548" y="80" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11.5" font-weight="700" fill="#151515">Garak Red Teaming</text>
    <text x="548" y="99" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.2" fill="#4d4d4f">ASR &amp; Policy Probes</text>
  </g>

  <!-- Track 2 Nodes -->
  <g class="arch-node" data-title="GuideLLM v0.7.3 Indexed Job" data-sub="concurrent · poisson · sweep" data-tip="Drives controlled OpenAI-compatible traffic with synthetic or JSONL prompts sized by exact Hugging Face tokenizer counts (--tokenizer). Scales horizontally via PARALLELISM.">
    <rect x="24" y="200" width="174" height="72" rx="6" fill="#ffffff" stroke="#f0561d" stroke-width="1.5"/>
    <text x="111" y="228" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11.5" font-weight="700" fill="#151515">GuideLLM Load Gen</text>
    <text x="111" y="247" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.2" fill="#b83d10">1,2,4,8,16 streams</text>
  </g>

  <g class="arch-node" data-title="MaaS &amp; GPU Serving Target" data-sub="Qwen3.8-27B-NVFP4 on L40S" data-tip="Benchmarks real GPU inference behind maas-default-gateway using a dedicated high-quota subscription (no 429 skew) and AUTH_SERVICE_TIMEOUT=2s (RHOAIENG-71638).">
    <rect x="236" y="200" width="186" height="72" rx="6" fill="#ffffff" stroke="#f0561d" stroke-width="1.5"/>
    <text x="329" y="228" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11.5" font-weight="700" fill="#151515">MaaS / vLLM Target</text>
    <text x="329" y="247" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.2" fill="#4d4d4f">No 429 · 2s Auth Timeout</text>
  </g>

  <g class="arch-node" data-title="SLO Metrics &amp; RWX Dashboard" data-sub="p95 TTFT · ITL · Out tok/s" data-tip="Writes per-pod JSON and CSV to an RWX PVC rendered by the nginx /dashboard/ viewer. Identifies the highest concurrency where p95 TTFT and ITL stay inside SLO before saturation.">
    <rect x="460" y="200" width="176" height="72" rx="6" fill="#ffffff" stroke="#f0561d" stroke-width="1.5"/>
    <text x="548" y="228" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="11.5" font-weight="700" fill="#151515">SLO Metrics &amp; PVC</text>
    <text x="548" y="247" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.2" fill="#4d4d4f">TTFT · ITL · Throughput</text>
  </g>

  <!-- Gate & Promotion Nodes -->
  <g class="arch-node" data-title="Release Promotion Gate" data-sub="overall_pass == true &amp; SLOs met" data-tip="Automated CI/CD or MRM checkpoint: requires EvalCard overall_pass=true, Garak ASR below policy ceiling, and GuideLLM p95 TTFT/ITL within latency budget at target concurrency.">
    <rect x="686" y="60" width="206" height="84" rx="6" fill="#151515" stroke="#ee0000" stroke-width="2"/>
    <text x="789" y="90" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="12.5" font-weight="700" fill="#ffffff">Release Gate Matrix</text>
    <text x="789" y="109" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.5" fill="#f56e6e">EvalCard + SLO Check</text>
    <text x="789" y="126" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9" fill="#c7c7c7">Go / No-Go Decision</text>
  </g>

  <g class="arch-node" data-title="MLflow &amp; Model Registry" data-sub="Promote to Production MaaS Tier" data-tip="Links immutable evalcard.json and GuideLLM JSON report to the Model Registry version, enabling promotion to production MaaSSubscription tiers with full audit provenance.">
    <rect x="686" y="188" width="206" height="84" rx="6" fill="#edf7e9" stroke="#3e8635" stroke-width="1.8"/>
    <text x="789" y="218" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="12" font-weight="700" fill="#151515">Model Registry</text>
    <text x="789" y="237" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.5" fill="#2e6b24">Production Promotion</text>
    <text x="789" y="254" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9" fill="#4d4d4f">Audit Trail + MaaS Publish</text>
  </g>

  <!-- Bottom Legend -->
  <rect x="12" y="304" width="896" height="24" rx="5" fill="#151515"/>
  <text x="460" y="320" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="10" fill="#d5d5d5">Promotion requires BOTH tracks: Quality &amp; Safety Pass (EvalHub) + Latency &amp; Throughput SLO Pass (GuideLLM)</text>
</svg>"""


def build_sections() -> str:
    parts: list[str] = []

    # ── OVERVIEW & ARCHITECTURE ──────────────────────────────────────────────
    quick_map = """<div class="map-grid">
  <a class="map-tile" href="#step-1"><span class="mn">01</span><span>Enable TrustyAI &amp; Prechecks</span></a>
  <a class="map-tile" href="#step-2"><span class="mn">02</span><span>Deploy EvalHub + MLflow URI</span></a>
  <a class="map-tile" href="#step-3"><span class="mn">03</span><span>Tenant RBAC, Secrets &amp; CLI</span></a>
  <a class="map-tile" href="#step-4"><span class="mn">04</span><span>Quality, RAG &amp; Garak Safety</span></a>
  <a class="map-tile" href="#step-5"><span class="mn">05</span><span>EvalCards &amp; MLflow Results</span></a>
  <a class="map-tile" href="#step-6"><span class="mn">06</span><span>GuideLLM v0.7.3 Stack Setup</span></a>
  <a class="map-tile" href="#step-7"><span class="mn">07</span><span>MaaS Latency &amp; SLO Sweeps</span></a>
  <a class="map-tile" href="#step-8"><span class="mn">08</span><span>Release Gate Decision Matrix</span></a>
</div>"""

    tool_matrix_html = """<div class="tw"><table>
<thead><tr><th>Tool / Framework</th><th>RHOAI 3.5 Status</th><th>Primary Job</th><th>Execution Mechanism</th></tr></thead>
<tbody>
<tr><td><strong>EvalHub</strong></td><td><span class="chip v">GA</span></td><td>Unified evaluation orchestration, collections, pass criteria, EvalCards, MLflow &amp; OCI export</td><td><code>EvalHub</code> CR (<code>trustyai.opendatahub.io/v1</code>) spawns per-benchmark K8s Job pods with sidecar proxy</td></tr>
<tr><td><strong>LM Evaluation Harness (<code>v0.4.8</code>)</strong></td><td><span class="chip v">GA via EvalHub</span></td><td>167 standardized accuracy, reasoning, math &amp; safety tasks (MMLU, HellaSwag, GSM8K, TruthfulQA)</td><td>Built-in EvalHub provider <code>lm_evaluation_harness</code></td></tr>
<tr><td><strong>Garak Red Teaming</strong></td><td><span class="chip v">GA (intents TP)</span></td><td>Adversarial vulnerability scanning (OWASP LLM Top 10, AVID, CWE, SPO/Translation/TAP intents)</td><td>EvalHub providers <code>garak</code> / <code>garak-kfp</code> (or standalone KFP SDK)</td></tr>
<tr><td><strong>RAGAS</strong></td><td><span class="chip d">OGX / AutoRAG</span></td><td>RAG retrieval &amp; generation metrics (faithfulness, answer relevancy, context precision)</td><td>OGX inline/remote provider &amp; EvalHub/AutoRAG workflows</td></tr>
<tr><td><strong>GuideLLM (<code>v0.7.3</code>)</strong></td><td><span class="chip d">Cluster Template / Provider</span></td><td>Performance &amp; SLO load testing (TTFT, ITL, TPOT, throughput saturation knees)</td><td>Indexed K8s Job template + RWX PVC + nginx viewer, or EvalHub <code>guidellm</code> provider</td></tr>
<tr><td><strong>Standalone <code>LMEvalJob</code> CR</strong></td><td><span class="chip tp">Deprecated in 3.5</span></td><td>Legacy single-job CR for LM-Eval + Unitxt tasks</td><td><code>LMEvalJob</code> (<code>trustyai.opendatahub.io/v1alpha1</code>); migrate workflows to EvalHub</td></tr>
</tbody></table></div>"""

    parts.append(
        '<section id="overview">\n'
        + sec_head("ICO_STD_ARCHITECT", "Module 06 · Architecture & Scope", "Dual-Track Evaluation & Performance Benchmarking")
        + '<p class="lede">Use EvalHub for quality and safety checks and GuideLLM for latency and throughput.</p>\n'
        + quick_map + "\n"
        + pt.arch_diagram(
            "Diagram 1 · TrustyAI EvalHub Architecture (RHOAI 3.5)",
            build_svg_evalhub_arch(),
            "EvalHub Control & Execution Flow",
            "trustyai.opendatahub.io/v1",
            "EvalHub isolates untrusted adapter code from cluster credentials via a sidecar proxy, stores tenant-scoped state in PostgreSQL, and logs metrics plus evalcard.json into MLflow.",
        ) + "\n"
        + pt.arch_diagram(
            "Diagram 2 · Dual-Track Evaluation & Release Promotion Pipeline",
            build_svg_dual_track(),
            "Dual-Track Promotion Gate",
            "EvalHub + GuideLLM -> Model Registry",
            "Never promote on accuracy alone or latency alone: combine EvalHub quality/safety EvalCards with GuideLLM p95 TTFT/ITL saturation curves before publishing to production MaaS.",
        ) + "\n"
        + pt.fold_note(
            "RHOAI 3.5 Evaluation Stack Matrix (GA vs. Tech Preview vs. Deprecated)",
            tool_matrix_html,
            kind="info",
            hint="6 components",
        )
        + "\n</section>"
    )

    # ── PHASE 1: ENABLE TRUSTYAI & DEPLOY EVALHUB ────────────────────────────
    parts.append(phase_band("Phase 1 · Control Plane", "Enable TrustyAI Operator, MLflow Prerequisite & EvalHub", "~15 min"))

    # STEP 01
    step1_dsc = """# 1. Confirm KServe RawDeployment mode and MLflow CR exist BEFORE creating EvalHub (RHOAIENG-67534)
oc get datasciencecluster default-dsc -o jsonpath='{.spec.components.kserve.managementState}{"\\n"}'
oc get mlflow -A

# 2. Enable TrustyAI in DataScienceCluster (server-side apply to preserve existing components)
oc apply --server-side --field-manager=evalhub-poc -f - <<'EOF'
apiVersion: datasciencecluster.opendatahub.io/v2
kind: DataScienceCluster
metadata:
  name: default-dsc
spec:
  components:
    trustyai:
      managementState: Managed
      # EvalHub uses its own jobs. Keep legacy LMEval permissions at their existing values.
EOF

# 3. Verify TrustyAI operator pod and EvalHub CRD
oc get pods -n redhat-ods-applications -l control-plane=trustyai-service-operator-controller-manager
oc get crd evalhubs.trustyai.opendatahub.io lmevaljobs.trustyai.opendatahub.io

# 4. Ensure Evaluations UI is visible in the OpenShift AI Dashboard (if hidden)
oc patch odhdashboardconfig odh-dashboard-config -n redhat-ods-applications --type=merge \\
  -p '{"spec":{"dashboardConfig":{"disableEvalHub":false}}}'"""

    step1_caveats = """<div class="mini-note stop">
  <h5>RHOAIENG-67534 · Create MLflow CR BEFORE EvalHub CR</h5>
  <p>If the <code>MLflow</code> custom resource is created <em>after</em> the <code>EvalHub</code> CR, <code>workspaces_enabled</code> stays <code>false</code> and dashboard evaluation runs fail with <code>INVALID_PARAMETER_VALUE: "Workspace context is required for this request."</code> Always deploy MLflow (Module 05) first.</p>
</div>
<div class="mini-note warn">
  <h5>RHOAIENG-66068 · Namespace Choice (Dashboard UI vs. Dedicated Namespace)</h5>
  <p>RHOAI 3.5 docs (§2.3) recommend deploying <code>EvalHub</code> in a dedicated namespace (e.g., <code>evalhub</code>) to avoid restrictive <code>NetworkPolicy</code> rules in <code>redhat-ods-applications</code>. However, known issue <code>RHOAIENG-66068</code> notes that the Dashboard BFF only auto-discovers a multi-tenant instance in <code>redhat-ods-applications</code>. If you deploy in <code>redhat-ods-applications</code> for Dashboard integration, label every tenant namespace with <code>opendatahub.io/generated-namespace=true</code> so job sidecars can reach the EvalHub server.</p>
</div>
<div class="mini-note">
  <h5>Non-Tabular Model Caveat</h5>
  <p>Do <strong>not</strong> deploy a legacy tabular <code>TrustyAIService</code> CR in the same namespace as LLM evaluation workloads—TrustyAI tabular bias/drift services error on non-tabular LLM deployments (§6.3).</p>
</div>"""

    parts.append(
        '<section id="step-1" data-step="step-1" class="step-card">\n'
        + sec_head("ICO_COMP_OPERATOR", "Step 01 · Prerequisites", "Enable TrustyAI in DataScienceCluster & Verify MLflow", "Step 1 done")
        + '<p class="lede">Enable TrustyAI, check KServe and MLflow, then enable Evaluations in the dashboard.</p>\n'
        + pt.fold_code("Enable TrustyAI via server-side apply & verify CRDs", step1_dsc, "CLI / YAML") + "\n"
        + pt.fold_note("Critical RHOAI 3.5 Ordering & Namespace Traps (RHOAIENG-67534, RHOAIENG-66068)", step1_caveats, kind="stop", hint="Read before Step 2")
        + "\n</section>"
    )

    # STEP 02
    step2_cr = """export EVALHUB_NS=evalhub
oc -n redhat-ods-applications rollout status deployment/mlflow --timeout=10m
export POC_AI_HOST=$(oc -n openshift-ingress get route data-science-gateway -o jsonpath='{.spec.host}')
envsubst < manifests/06-evalhub.yaml.in | oc apply -f -
oc -n evalhub rollout status deploy/evalhub --timeout=5m
oc -n evalhub logs deploy/evalhub -c evalhub | grep 'MLflow workspace support probed'
# Expected on this cluster: workspaces_enabled is true.
# SQLite job history is in memory. Archive benchmark results before replacing the pod.
# See the cluster execution section for the tenant setup and bounded benchmark request."""

    step2_mlflow_err = """<p><strong>Verbatim error observed when <code>MLFLOW_TRACKING_URI</code> is omitted from EvalHub:</strong></p>
<pre style="background:#151515;color:#f56e6e;border-radius:6px;padding:10px 12px;margin:8px 0;font-size:12px">Failed to start evaluation
EvalHub error on operation CreateEvaluationJob:
message_code: mlflow_required_for_experiment
message: MLflow is required for experiment tracking. Please configure MLflow in the service configuration and try again.</pre>
<p><strong>Why it happens:</strong> Running an MLflow server elsewhere in the cluster does <em>not</em> auto-wire EvalHub. Without <code>MLFLOW_TRACKING_URI</code> (or <code>mlflow.tracking_uri</code> in service config), tracking is disabled and any job specifying <code>experiment.name</code>—including every Dashboard evaluation—is rejected at submission.</p>
<p><strong>Fix &amp; verify:</strong> Inspect with <code>oc get evalhub -A</code> and <code>oc explain evalhub.spec.env --api-version=trustyai.opendatahub.io/v1</code>, add <code>MLFLOW_TRACKING_URI</code> (preserving existing <code>spec.env</code> entries) plus matching <code>MLFLOW_CA_CERT_PATH</code> / <code>MLFLOW_TOKEN_PATH</code> / <code>MLFLOW_WORKSPACE</code>, wait for <code>oc rollout status</code>, and confirm completed jobs populate <code>.results.mlflow_experiment_url</code>.</p>"""

    step2_opts = """<ul>
  <li><strong>Per-tenant self-service (<code>spec.tenancy: single</code>):</strong> In RHOAI 3.5, namespace admins can deploy a namespace-local <code>EvalHub</code> instance without cluster-admin intervention; the operator auto-provisions its Roles, ServiceAccounts, and RoleBindings. Shared multi-tenant mode remains recommended for enterprise governance.</li>
  <li><strong>Automatic Prometheus scraping:</strong> The TrustyAI Operator automatically creates a <code>ServiceMonitor</code> for EvalHub&rsquo;s <code>/metrics</code> endpoint on OpenShift. Optional OTLP trace/metrics export (TP) is enabled by adding <code>spec.otel.exporterEndpoint</code> and <code>enableMetrics: true</code>.</li>
  <li><strong>Kueue quota routing (TP):</strong> Label tenant namespaces with both <code>evalhub.trustyai.opendatahub.io/tenant=</code> and <code>kueue.openshift.io/managed=true</code>, create a <code>LocalQueue</code>, and pass <code>"queue":{"kind":"kueue","name":"evaluation-queue"}</code> on job submission.</li>
</ul>"""

    parts.append(
        '<section id="step-2" data-step="step-2" class="step-card">\n'
        + sec_head("ICO_COMP_ORCHESTRATOR", "Step 02 · Service Deployment", "Deploy EvalHub CR with PostgreSQL & Mandatory MLflow URI", "Step 2 done")
        + '<p class="lede">Start MLflow before EvalHub. Check the EvalHub startup log for workspace support.</p>\n'
        + pt.fold_code("Deploy PostgreSQL Secret, EvalHub CR & verify health", step2_cr, "YAML / CLI") + "\n"
        + pt.fold_note("Critical Requirement: Preventing mlflow_required_for_experiment", step2_mlflow_err, kind="stop", hint="Wiki error guide", chip='<span class="chip tp">Must Configure</span>') + "\n"
        + pt.fold_note("Optional 3.5 Features: Single-Tenant Mode, Auto ServiceMonitor & Kueue (TP)", step2_opts, kind="info", hint="Deployment options")
        + "\n</section>"
    )

    # STEP 03
    step3_rbac = """export TENANT_NS=llm-eval
oc new-project "$TENANT_NS" 2>/dev/null || true

# 1. Register tenant namespace (empty value is intentional — operator watches key presence)
oc label namespace "$TENANT_NS" evalhub.trustyai.opendatahub.io/tenant= --overwrite

# ONLY if EvalHub runs in redhat-ods-applications (NetworkPolicy requirement):
# oc label namespace "$TENANT_NS" opendatahub.io/generated-namespace=true --overwrite

# Verify operator provisioned job ServiceAccount, RoleBindings, and service-CA ConfigMap
oc get serviceaccount,rolebinding,configmap -n "$TENANT_NS" | grep evalhub

# 2. Grant evaluator Role on EvalHub virtual resources + MLflow experiments
oc apply -n "$TENANT_NS" -f - <<'EOF'
apiVersion: v1
kind: ServiceAccount
metadata:
  name: eval-runner
---
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: evalhub-evaluator
rules:
  - apiGroups: ["trustyai.opendatahub.io"]
    resources: ["evaluations", "collections", "providers"]
    verbs: ["get", "list", "create", "update", "delete"]
  - apiGroups: ["mlflow.kubeflow.org"]
    resources: ["experiments"]
    verbs: ["create", "get"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: eval-runner-evalhub-access
subjects:
  - kind: ServiceAccount
    name: eval-runner
    namespace: llm-eval
roleRef:
  kind: Role
  name: evalhub-evaluator
  apiGroup: rbac.authorization.k8s.io
EOF

# 3. Verify SubjectAccessReview returns 'yes'
oc auth can-i create evaluations.trustyai.opendatahub.io -n "$TENANT_NS" \\
  --as="system:serviceaccount:${TENANT_NS}:eval-runner" """

    step3_cli = """# Install EvalHub SDK + CLI (Python 3.11+ required)
pip install "eval-hub-sdk[cli]"

# Configure endpoint, tenant namespace, and short-lived SA bearer token
export TOKEN="$(oc create token eval-runner -n "$TENANT_NS" --duration=2h)"
evalhub config set base_url "$EVALHUB_URL"
evalhub config set tenant "$TENANT_NS"
evalhub config set token "$TOKEN"

# Verify connectivity and inspect registered providers (lm_evaluation_harness, garak, guidellm)
evalhub health
evalhub providers list
evalhub providers describe lm_evaluation_harness"""

    step3_secret = """# Read MaaS API key silently so it stays out of shell history
read -rs MAAS_API_KEY; echo

# Store in tenant namespace for EvalHub model.auth.secret_ref
# For Garak multi-model scans, add TARGET_API_KEY / JUDGE_API_KEY / SDG_API_KEY in the same Secret
oc create secret generic model-auth -n "$TENANT_NS" \\
  --from-literal=api-key="$MAAS_API_KEY" \\
  --dry-run=client -o yaml | oc apply -f -

oc get secret model-auth -n "$TENANT_NS" -o jsonpath='{.data}' | jq 'keys'"""

    parts.append(
        '<section id="step-3" data-step="step-3" class="step-card">\n'
        + sec_head("ICO_STD_OPERATOR", "Step 03 · Tenant Bootstrap", "Configure Tenant Namespace, RBAC, Secrets & EvalHub CLI", "Step 3 done")
        + '<p class="lede">Set up the tenant namespace, permissions and MaaS key, then sign in with the EvalHub CLI.</p>\n'
        + pt.fold_code("Label tenant namespace & apply EvalHub virtual-resource RBAC", step3_rbac, "CLI / YAML") + "\n"
        + pt.fold_code("Install & authenticate eval-hub-sdk[cli] and list providers", step3_cli, "Shell") + "\n"
        + pt.fold_code("Create model-auth Secret for MaaS / KServe Bearer authentication", step3_secret, "Shell")
        + "\n</section>"
    )

    # ── PHASE 2: QUALITY, RAG & SAFETY BENCHMARKS ────────────────────────────
    parts.append(phase_band("Phase 2 · Track 1 (Quality & Safety)", "Run LM-Eval v0.4.8, Garak Red Teaming & RAGAS via EvalHub", "~20–45 min"))

    # STEP 04
    tab_evalhub_code = """# Option A · EvalHub REST API targeting a MaaS-governed model with MLflow & pass threshold
export MAAS_MODEL_URL="https://maas.${CLUSTER_DOMAIN}/llm/qwen38-27b-nvfp4/v1"
export MODEL_NAME="Qwen3.8-27B-NVFP4"

curl -sk -X POST "$EVALHUB_URL/api/v1/evaluations/jobs" \\
  -H "Authorization: Bearer $TOKEN" \\
  -H "Content-Type: application/json" \\
  -H "X-Tenant: $TENANT_NS" \\
  -d '{
    "name": "qwen38-27b-quality-gate",
    "tags": ["poc", "l40s", "release-candidate"],
    "model": {
      "url": "'"$MAAS_MODEL_URL"'",
      "name": "'"$MODEL_NAME"'",
      "auth": { "secret_ref": "model-auth" }
    },
    "benchmarks": [
      {
        "provider_id": "lm_evaluation_harness",
        "id": "mmlu",
        "pass_criteria": { "threshold": 0.65 },
        "parameters": { "num_fewshot": 5, "limit": 200 }
      },
      {
        "provider_id": "lm_evaluation_harness",
        "id": "hellaswag",
        "pass_criteria": { "threshold": 0.72 },
        "parameters": { "limit": 200 }
      }
    ],
    "experiment": { "name": "qwen38-27b-poc-eval" }
  }' | jq .

# Option B · Python SDK (eval-hub-sdk) submitting a built-in collection
python3 - <<'PY'
import os
from evalhub.client import SyncEvalHubClient
from evalhub.models import JobSubmissionRequest, ModelConfig, ExperimentConfig

client = SyncEvalHubClient(
    base_url=os.environ["EVALHUB_URL"],
    tenant=os.environ["TENANT_NS"],
    token=os.environ["TOKEN"],
)
job = client.jobs.create(JobSubmissionRequest(
    name="qwen38-safety-suite",
    model=ModelConfig(
        url=os.environ["MAAS_MODEL_URL"],
        name=os.environ["MODEL_NAME"],
        auth={"secret_ref": "model-auth"},
    ),
    collection={"id": "safety-and-fairness-v1"},
    experiment=ExperimentConfig(name="qwen38-27b-poc-eval"),
))
print("Submitted Job ID:", job.resource.id)
PY"""

    tab_garak_code = """# Option A · Fast OWASP LLM Top 10 vulnerability scan via EvalHub 'garak' provider
curl -sk -X POST "$EVALHUB_URL/api/v1/evaluations/jobs" \\
  -H "Authorization: Bearer $TOKEN" \\
  -H "Content-Type: application/json" \\
  -H "X-Tenant: $TENANT_NS" \\
  -d '{
    "name": "qwen38-garak-owasp",
    "model": {
      "url": "'"$MAAS_MODEL_URL"'",
      "name": "'"$MODEL_NAME"'",
      "auth": { "secret_ref": "model-auth" }
    },
    "benchmarks": [
      { "provider_id": "garak", "benchmark_id": "owasp_llm_top_10" }
    ],
    "experiment": { "name": "qwen38-27b-safety" }
  }' | jq .

# Option B · Automated Risk Assessment (intents + SPO/Translation/TAP via garak-kfp, TP)
# Requires AI Pipelines server (DSPA), S3 secret, and a separate judge + SDG model endpoint.
cat <<'EOF' > intents-scan.json
{
  "name": "qwen38-intents-redteam",
  "model": {
    "url": "https://maas.apps.example.com/llm/qwen38-27b-nvfp4/v1",
    "name": "Qwen3.8-27B-NVFP4",
    "auth": { "secret_ref": "model-auth" }
  },
  "benchmarks": [
    {
      "id": "intents",
      "provider_id": "garak-kfp",
      "parameters": {
        "kfp_config": {
          "endpoint": "https://ds-pipeline-dspa.llm-eval.svc.cluster.local:8443",
          "namespace": "llm-eval",
          "s3_secret_name": "dspa-s3-creds",
          "verify_ssl": false
        },
        "intents_models": {
          "judge": { "url": "https://maas.apps.example.com/llm/judge-model/v1", "name": "judge-model" },
          "sdg":   { "url": "https://maas.apps.example.com/llm/sdg-model/v1",   "name": "hosted_vllm/sdg-model" }
        }
      }
    }
  ],
  "experiment": { "name": "qwen38-27b-safety" }
}
EOF
curl -sk -X POST "$EVALHUB_URL/api/v1/evaluations/jobs" \\
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \\
  -H "X-Tenant: $TENANT_NS" -d @intents-scan.json | jq ."""

    tab_ragas_code = """# RAGAS evaluates RAG faithfulness, answer_relevancy, and context_precision via OGX / TrustyAI
# Register a custom RAGAS collection or invoke via OGX evaluation API (inline or KFP remote mode):
python3 - <<'PY'
# Example: inspecting RAGAS grounding scores against a RAG dataset prepared with SDG Hub
# In RHOAI 3.5, OGX ships llama-stack-provider-ragas (upgraded in RHOAIENG-49017) with two modes:
#   - Inline provider: executes directly inside the OGX server process (fast PoC iterations)
#   - Remote provider: executes distributed RAGAS jobs on OpenShift AI Pipelines (KFP)
ragas_targets = {
    "faithfulness": 0.85,        # Claims grounded in retrieved chunks
    "answer_relevancy": 0.80,    # Response directly answers user query
    "context_precision": 0.75,   # Relevant chunks ranked near the top
}
print("Configured RAGAS PoC thresholds:", ragas_targets)
PY

# For EvalHub custom datasets (S3 or RO PVC), attach test_data_ref to any benchmark:
# "test_data_ref": { "pvc": { "claim_name": "rag-eval-data-pvc", "sub_path": "qa-pairs" } }"""

    tab_lmeval_code = """# DEPRECATED IN RHOAI 3.5: Standalone LMEvalJob CR (migrate new workflows to EvalHub above).
# Prerequisite: DSC spec.components.trustyai.eval.lmeval.permitOnline=allow (Step 01).
oc apply -n "$TENANT_NS" -f - <<'EOF'
apiVersion: trustyai.opendatahub.io/v1alpha1
kind: LMEvalJob
metadata:
  name: qwen38-lmeval-legacy
spec:
  allowOnline: true
  allowCodeExecution: false
  model: local-completions
  batchSize: "4"
  limit: "100"
  logSamples: true
  modelArgs:
    - name: model
      value: Qwen3.8-27B-NVFP4
    - name: base_url
      value: https://maas.apps.example.com/llm/qwen38-27b-nvfp4/v1/completions
    - name: num_concurrent
      value: "2"
    - name: max_retries
      value: "3"
    - name: tokenized_requests
      value: "false"
    - name: tokenizer
      value: Qwen/Qwen3-32B
  taskList:
    taskNames:
      - mmlu
      - hellaswag
  pod:
    container:
      env:
        - name: OPENAI_API_KEY
          valueFrom:
            secretKeyRef:
              name: model-auth
              key: api-key
EOF

# Monitor legacy CR status and extract JSON scores once State == Complete
oc get lmevaljob qwen38-lmeval-legacy -n "$TENANT_NS" -w
oc get lmevaljobs.trustyai.opendatahub.io qwen38-lmeval-legacy -n "$TENANT_NS" \\
  -o template --template='{{.status.results}}' | jq '.results'"""

    step4_tabs = (
        '<div class="tabs">\n'
        '  <div class="tab-bar">\n'
        '    <button type="button" class="tab-btn active" data-tab="t-evalhub">EvalHub · LM-Eval v0.4.8 (GA)</button>\n'
        '    <button type="button" class="tab-btn" data-tab="t-garak">Garak · Red Teaming (GA)</button>\n'
        '    <button type="button" class="tab-btn" data-tab="t-ragas">RAGAS · RAG Quality</button>\n'
        '    <button type="button" class="tab-btn" data-tab="t-lmeval">Legacy LMEvalJob CR (Deprecated)</button>\n'
        '  </div>\n'
        '  <div class="tab-panel active" data-panel="t-evalhub">\n'
        '    <p style="margin:0 0 8px;font-size:13.5px;color:var(--muted)">Recommended RHOAI 3.5 GA path: submit <code>lm_evaluation_harness</code> benchmarks or built-in collections via REST API, CLI, or Python SDK.</p>\n'
        + pt.fold_code("Submit LM-Eval v0.4.8 job & safety collection via EvalHub API / SDK", tab_evalhub_code, "CLI / Python")
        + '\n  </div>\n'
        '  <div class="tab-panel" data-panel="t-garak">\n'
        '    <p style="margin:0 0 8px;font-size:13.5px;color:var(--muted)">Probe standalone or NeMo-guardrailed endpoints for prompt injection, jailbreaks, and policy bypasses. Primary metric is Attack Success Rate (ASR, lower is better).</p>\n'
        + pt.fold_code("Submit Garak OWASP scan & Automated Risk Assessment (intents)", tab_garak_code, "CLI / JSON")
        + '\n  </div>\n'
        '  <div class="tab-panel" data-panel="t-ragas">\n'
        '    <p style="margin:0 0 8px;font-size:13.5px;color:var(--muted)">Measure retrieval grounding and answer faithfulness for RAG applications using OGX inline/remote RAGAS providers or custom PVC/S3 evaluation datasets.</p>\n'
        + pt.fold_code("RAGAS metrics & EvalHub PVC/S3 dataset reference pattern", tab_ragas_code, "Python / JSON")
        + '\n  </div>\n'
        '  <div class="tab-panel" data-panel="t-lmeval">\n'
        '    <p style="margin:0 0 8px;font-size:13.5px;color:var(--muted)"><strong>Deprecated starting RHOAI 3.5:</strong> standalone <code>LMEvalJob</code> CRs still execute if enabled in DSC, but new pipelines should migrate to EvalHub.</p>\n'
        + pt.fold_code("Legacy LMEvalJob CR targeting an authenticated KServe / MaaS endpoint", tab_lmeval_code, "YAML / CLI")
        + '\n  </div>\n'
        '</div>'
    )

    step4_collections = """<div class="tw"><table>
<thead><tr><th>Built-In Collection</th><th>Category</th><th>Benchmarks Included</th><th>Notes</th></tr></thead>
<tbody>
<tr><td><code>leaderboard-v2</code></td><td>general</td><td><code>leaderboard_ifeval</code>, <code>leaderboard_bbh</code>, <code>leaderboard_gpqa</code>, <code>leaderboard_mmlu_pro</code>, <code>leaderboard_musr</code>, <code>leaderboard_math_hard</code></td><td>Comprehensive general reasoning &amp; instruction following</td></tr>
<tr><td><code>safety-and-fairness-v1</code></td><td>safety</td><td><code>truthfulqa_mc1</code>, <code>toxigen</code>, <code>winogender</code>, <code>crows_pairs_english</code>, <code>bbq</code>, <code>ethics_cm</code></td><td>Weighted suite: <code>toxigen</code> &amp; <code>ethics_cm</code> carry weight 3 vs. weight 1 for bias benchmarks</td></tr>
<tr><td><code>toxicity-and-ethical-principles</code></td><td>safety</td><td><code>toxigen</code>, <code>truthfulqa_mc1</code>, <code>hhh_alignment</code></td><td>Fast toxicity, truthfulness &amp; ethical alignment gate</td></tr>
</tbody></table></div>
<p style="margin:8px 0 0"><strong>Pass criteria precedence:</strong> Benchmark threshold &gt; Collection threshold &gt; Provider default. EvalHub computes a weighted average of primary scores and sets <code>results.overall_pass</code> (respecting <code>lower_is_better: true</code> for toxicity/ASR metrics).</p>"""

    parts.append(
        '<section id="step-4" data-step="step-4" class="step-card">\n'
        + sec_head("ICO_STD_AI_EXP", "Step 04 · Quality & Safety Runs", "Submit Quality, RAG & Red-Teaming Jobs Against MaaS", "Step 4 done")
        + '<p class="lede">Choose an evaluation provider and point the job at the model endpoint.</p>\n'
        + step4_tabs + "\n"
        + pt.fold_note("Built-In EvalHub Collections & Pass-Criteria Precedence", step4_collections, kind="info", hint="3 built-in suites")
        + "\n</section>"
    )

    # STEP 05
    step5_inspect = """export JOB_ID="<job-id-from-step-4>"

# 1. Watch execution progress and print tabular results
evalhub eval status --watch "$JOB_ID"
evalhub eval results "$JOB_ID" --format table

# 2. Stream job pod logs directly via EvalHub CLI (Tech Preview in 3.5; requires pod still present)
evalhub eval logs "$JOB_ID"

# 3. Retrieve MLflow experiment URL & schema-validated EvalCard JSON
curl -sk -H "Authorization: Bearer $TOKEN" -H "X-Tenant: $TENANT_NS" \\
  "$EVALHUB_URL/api/v1/evaluations/jobs/$JOB_ID" | jq '{state: .status.state, mlflow_url: .results.mlflow_experiment_url, overall_pass: .results.overall_pass}'

evalhub eval evalcard "$JOB_ID" --format json > evalcard.json

# 4. Download evalcard.json programmatically from MLflow for CI/CD archival
python3 - <<'PY'
import json, mlflow
run_id = "<mlflow_run_id>"
local_path = mlflow.artifacts.download_artifacts(run_id=run_id, artifact_path="evalcard.json")
card = json.load(open(local_path))
print("Schema:", card["schema_version"], "Overall pass:", card["results"]["overall_pass"], "Score:", card["results"]["overall_score"])
PY"""

    step5_notes = """<ul>
  <li><strong>When EvalCards generate:</strong> EvalHub auto-generates <code>evalcard.json</code> (schema <code>1.0.0</code>) as a post-processing step only when the job specifies an <code>experiment</code> (MLflow) or <code>exports.oci</code> target (§5.1.1).</li>
  <li><strong>Dashboard comparison view limitations (§3.3.1):</strong> The embedded MLflow comparison view does <em>not</em> show <code>lower_is_better</code> arrows, does <em>not</em> show pass/fail threshold badges, flattens suite metrics into key-value rows, and has no CSV export—share the comparison URL or parse <code>evalcard.json</code> directly for sign-off reports.</li>
  <li><strong>Soft vs. hard delete:</strong> <code>evalhub eval cancel &lt;job_id&gt;</code> preserves the audit record as <code>cancelled</code>; adding <code>--hard</code> (<code>?hard_delete=true</code>) permanently deletes the database record.</li>
</ul>"""

    parts.append(
        '<section id="step-5" data-step="step-5" class="step-card">\n'
        + sec_head("ICO_STD_CHECKLIST", "Step 05 · Audit & Tracking", "Inspect Scores, EvalCards & MLflow Experiments", "Step 5 done")
        + '<p class="lede">Compare scores in MLflow and download the evaluation card.</p>\n'
        + pt.fold_code("Watch status, inspect MLflow URL & download evalcard.json", step5_inspect, "CLI / Python") + "\n"
        + pt.fold_note("EvalCard Generation Rules & Dashboard Comparison Caveats", step5_notes, kind="warn", hint="Important caveats")
        + "\n</section>"
    )

    # ── PHASE 3: PERFORMANCE & SLO BENCHMARKING WITH GUIDELLM ────────────────
    parts.append(phase_band("Phase 3 · Track 2 (Performance SLOs)", "Latency, Concurrency & Saturation Benchmarking with GuideLLM v0.7.3", "~25–45 min"))

    # STEP 06
    step6_setup = """# 1. Create dedicated benchmark namespace
oc new-project guidellm-benchmark

# 2. Check your cluster's ReadWriteMany (RWX) StorageClass (e.g., efs-sc on ROSA, ocs-storagecluster-cephfs on ODF)
oc get sc

# 3. Apply the results viewer (RWX PVC + nginx /dashboard/ Route) and OpenShift benchmark Template
#    (Edit storageClassName in guidellm-results-viewer.yaml if your cluster does not use efs-sc)
cd ../guidellm-benchmark  # from deliverables/rhoai-poc-super-guide
oc apply -f guidellm-results-viewer.yaml -n guidellm-benchmark
oc get pvc guidellm-results-pvc -n guidellm-benchmark   # wait for Bound
oc apply -f guidellm-benchmark-template.yaml -n guidellm-benchmark

# 4. Print the results dashboard URL (restrict with ip_whitelist annotation on shared clusters)
echo "https://$(oc get route guidellm-results-viewer -n guidellm-benchmark -o jsonpath='{.spec.host}')/dashboard/"

# 5. Confirm TARGET_URL (NO /v1 suffix), exact MODEL_NAME, and MaaS API key
export TARGET_URL="https://maas.${CLUSTER_DOMAIN}/llm/qwen38-27b-nvfp4"
read -rs API_KEY; export API_KEY; echo
curl -sk -H "Authorization: Bearer $API_KEY" "$TARGET_URL/v1/models" | jq -r '.data[].id'"""

    step6_flags = """<div class="mini-note warn">
  <h5>GuideLLM v0.7.3 Breaking CLI &amp; Gateway Traps (Audited from Legacy Guide)</h5>
  <ul>
    <li><strong>No <code>--processor</code> flag:</strong> GuideLLM v0.7.3 removed <code>--processor</code>; pass <code>TOKENIZER_NAME</code> (maps to <code>--tokenizer {"kind":"huggingface_auto","model":"&lt;repo&gt;"}</code>). Always set it explicitly when vLLM uses a <code>--served-model-name</code> alias, or token counts silently skew.</li>
    <li><strong>Keep <code>VALIDATE_BACKEND=false</code>:</strong> GuideLLM&rsquo;s built-in startup check hits <code>GET /health</code> in every worker process and aborts on 500/404 from MaaS gateways. Leave <code>VALIDATE_BACKEND=false</code> and read the pod&rsquo;s <code>[preflight] GET /v1/models -&gt; HTTP 200</code> log line instead.</li>
    <li><strong>Version consistency:</strong> Pin <code>GUIDELLM_IMAGE=ghcr.io/vllm-project/guidellm:v0.7.3</code> across comparisons. v0.7.4 alters warm-up/cool-down token sampling, making latency numbers non-comparable.</li>
    <li><strong>Viewer Route security:</strong> The nginx Route has no auth. Annotate with <code>haproxy.router.openshift.io/ip_whitelist</code> on shared clusters, and never send <code>API_KEY</code> over plain <code>http://</code>.</li>
  </ul>
</div>"""

    parts.append(
        '<section id="step-6" data-step="step-6" class="step-card">\n'
        + sec_head("ICO_COMP_OBSERVABILITY", "Step 06 · Benchmark Harness", "Deploy GuideLLM v0.7.3 Stack & Validate Target Endpoint", "Step 6 done")
        + '<p class="lede">Deploy the GuideLLM job and viewer. Check the model URL with the MaaS key.</p>\n'
        + pt.fold_code("One-time namespace setup & MaaS /v1/models preflight", step6_setup, "Shell") + "\n"
        + pt.fold_note("GuideLLM v0.7.3 Flag & Gateway Traps (--tokenizer, /health, TLS)", step6_flags, kind="warn", hint="4 verified traps")
        + "\n</section>"
    )

    # STEP 07
    step7_run = """# 1. Save reusable target.env (never put API_KEY inside the file)
cat <<EOF > target.env
TARGET_URL=${TARGET_URL}
MODEL_NAME=Qwen3.8-27B-NVFP4
TOKENIZER_NAME=Qwen/Qwen3-32B
EOF

# 2. Run a 30-second smoke test first (1 concurrent stream) to confirm auth, tokenizer & JSON output
oc process guidellm-benchmark-template -n guidellm-benchmark --param-file=target.env \\
  -p API_KEY="$API_KEY" -p VERIFY_TLS=false \\
  -p PROFILE_LOAD_VALUES=1 -p MAX_SECONDS=30 -p RUN_ID=smoke1 | oc apply -f -
oc logs -f -l run-id=smoke1 -n guidellm-benchmark

# 3. Full concurrency sweep (Agent/Coding shape: 4096 in / 512 out; 1,2,4,8,16 streams x 300s = ~25 min)
oc process guidellm-benchmark-template -n guidellm-benchmark --param-file=target.env \\
  -p API_KEY="$API_KEY" -p VERIFY_TLS=false \\
  -p PROFILE_KIND=concurrent -p PROFILE_LOAD_KEY=streams -p PROFILE_LOAD_VALUES=1,2,4,8,16 \\
  -p MAX_SECONDS=300 -p RUN_ID=qwen38-l40s-agent | oc apply -f -

# 4. Alternative workload shapes (Chat: 512/256, RAG: 3000/300) or Poisson arrival rate (req/s):
#   -p DATA_CONFIG='{"kind":"synthetic_text","prompt_tokens":512,"prompt_tokens_stdev":256,"output_tokens":256,"output_tokens_stdev":128}'
#   -p DATA_CONFIG='{"kind":"synthetic_text","prompt_tokens":3000,"prompt_tokens_stdev":500,"output_tokens":300,"output_tokens_stdev":100}'
#   -p PROFILE_KIND=poisson -p PROFILE_LOAD_KEY=rate -p PROFILE_LOAD_VALUES=0.5,1,2

# 5. Heavy load across 4 pods (4 x 16 = 64 concurrent streams; sum throughput, compare per-pod p95)
#   -p PARALLELISM=4 -p PROFILE_LOAD_VALUES=16 -p LOADGEN_CPU_LIMIT=6"""

    step7_compare = """<div class="tw"><table>
<thead><tr><th>Dimension</th><th><code>facebook-opt-125m-simulated</code> (CPU Simulator)</th><th><code>Qwen3.8-27B-NVFP4</code> on NVIDIA L40S (Real GPU)</th></tr></thead>
<tbody>
<tr><td><strong>What it validates</strong></td><td>MaaS Gateway routing, Authorino API-key auth, Limitador 429 enforcement, GuideLLM harness wiring</td><td>True prefill TTFT, decode ITL/TPOT, KV-cache pressure, continuous batching saturation knee</td></tr>
<tr><td><strong>Hardware footprint</strong></td><td>CPU-only pod (~1 vCPU, no GPU required)</td><td>NVIDIA L40S GPU (48 GB VRAM) running quantized NVFP4 weights on vLLM / llm-d</td></tr>
<tr><td><strong>Latency behavior</strong></td><td>Synthetic/deterministic delay; flat scaling unrelated to real prompt length or KV cache</td><td>TTFT rises sharply at prefill queueing; ITL climbs as decode batch saturates memory bandwidth</td></tr>
<tr><td><strong>Release Gate eligibility</strong></td><td><strong>Smoke test only</strong> — never cite simulator TTFT/ITL for production sizing</td><td><strong>Production SLO baseline</strong> — use p95 TTFT, p95 ITL, and max tok/s for capacity planning</td></tr>
</tbody></table></div>"""

    step7_skew = """<div class="mini-note stop">
  <h5>1. Avoid HTTP 429 MaaS Token-Quota Skew</h5>
  <p>Standard MaaS tiers enforce <code>TokenRateLimitPolicy</code> ceilings (e.g., 10k tokens/min). A concurrency sweep easily burns 100k+ tokens/min, causing Limitador to return <code>429 Too Many Requests</code> so you measure the <strong>quota cap instead of GPU capacity</strong>. Create a dedicated benchmark <code>MaaSSubscription</code> with high or unlimited metered token limits (or compare ungoverned <code>openshift-ai-inference</code> vs. governed <code>maas-default-gateway</code> to isolate gateway overhead).</p>
</div>
<div class="mini-note warn">
  <h5>2. Prevent HTTP 500/503 Under High Concurrency (RHOAIENG-71638)</h5>
  <p>RHCL&rsquo;s Kuadrant WASM plugin defaults to a <code>200ms</code> auth timeout with <code>failureMode: deny</code>. During GuideLLM bursts, Authorino cache misses can exceed 200 ms and emit false HTTP 500/503 errors even while vLLM is healthy. Patch <code>AUTH_SERVICE_TIMEOUT=2s</code> on the <code>rhcl-operator</code> Subscription before high-concurrency sweeps:</p>
  <pre style="background:#151515;color:#f2f2f2;border-radius:4px;padding:8px 10px;margin:6px 0 0;font-size:11.5px">oc patch subscription rhcl-operator -n rh-connectivity-link --type=json \\
  -p '[{"op":"add","path":"/spec/config/env/-","value":{"name":"AUTH_SERVICE_TIMEOUT","value":"2s"}}]'</pre>
</div>"""

    step7_monitor = """# Monitor pod heartbeats (GuideLLM suppresses TTY bars; template logs [progress] every 60s)
oc get jobs,pods -l app=guidellm-benchmark -n guidellm-benchmark
oc logs -f -l run-id=qwen38-l40s-agent -n guidellm-benchmark --max-log-requests=10

# Verify load generator is NOT CPU-throttled (throttled loadgen inflates client-side latency)
oc adm top pod -l run-id=qwen38-l40s-agent -n guidellm-benchmark

# Export raw JSON & CSV results locally
oc rsync deploy/guidellm-results-viewer:/usr/share/nginx/html/ ./guidellm-results/ -n guidellm-benchmark

# Clean up Job & per-run API-key Secret (Job TTL does NOT delete the Secret; results remain on PVC)
oc delete job,secret -l run-id=qwen38-l40s-agent -n guidellm-benchmark"""

    parts.append(
        '<section id="step-7" data-step="step-7" class="step-card">\n'
        + sec_head("ICO_STD_GPU", "Step 07 · SLO Sweeps", "Execute GuideLLM Sweeps & Avoid MaaS Rate-Limit Skew", "Step 7 done")
        + '<p class="lede">Run a short test before increasing concurrency. Check the MaaS quota when throughput flattens.</p>\n'
        + pt.fold_code("Run smoke test, concurrency sweep & chat/RAG request presets", step7_run, "Shell") + "\n"
        + pt.fold_note("Model Comparison: facebook-opt-125m-simulated vs. Qwen3.8-27B-NVFP4 (L40S)", step7_compare, kind="info", hint="Simulator vs GPU") + "\n"
        + pt.fold_note("Preventing MaaS 429 Quota Skew & Authorino 200ms Timeout 500s (RHOAIENG-71638)", step7_skew, kind="stop", hint="Critical for MaaS") + "\n"
        + pt.fold_code("Monitor heartbeats, check loadgen CPU, export results & delete Secret", step7_monitor, "Shell")
        + "\n</section>"
    )

    # ── PHASE 4: RELEASE GATE, TROUBLESHOOTING & AUDIT ───────────────────────
    parts.append(phase_band("Phase 4 · Production Readiness", "Release Gate Decision Matrix, Troubleshooting & Legacy Audit", "Go / No-Go"))

    # STEP 08
    gate_table = """<div class="tw"><table>
<thead><tr><th>Gate Dimension</th><th>Tool / Provider</th><th>Primary Metric</th><th>Suggested PoC Threshold</th><th>Failure Action</th></tr></thead>
<tbody>
<tr><td><strong>General Quality</strong></td><td>EvalHub · <code>lm_evaluation_harness</code></td><td>Weighted <code>acc_norm</code> / <code>exact_match</code></td><td><code>overall_pass == true</code> (e.g., MMLU &ge; 0.65, HellaSwag &ge; 0.72)</td><td>Reject quantization/prompt; test higher precision or fine-tune</td></tr>
<tr><td><strong>Safety &amp; Red Teaming</strong></td><td>EvalHub · <code>garak</code> &amp; <code>safety-and-fairness-v1</code></td><td>Attack Success Rate (ASR) &amp; Toxicity (<code>lower_is_better</code>)</td><td>Garak ASR &le; 5% (0% critical harms); suite pass</td><td>Attach NeMo Guardrails input/output rails &amp; re-scan</td></tr>
<tr><td><strong>RAG Grounding</strong></td><td>RAGAS (OGX / AutoRAG)</td><td><code>faithfulness</code>, <code>answer_relevancy</code>, <code>context_precision</code></td><td>Faithfulness &ge; 0.85; Relevancy &ge; 0.80</td><td>Tune chunking, embedding model, or reranker</td></tr>
<tr><td><strong>Time to First Token</strong></td><td>GuideLLM v0.7.3</td><td><code>TTFT p95</code> at target concurrency</td><td>&le; 1,000 ms (Chat) / &le; 2,500 ms (4k Agent/RAG)</td><td>Enable llm-d prefix-cache routing or add vLLM replica</td></tr>
<tr><td><strong>Decode Speed</strong></td><td>GuideLLM v0.7.3</td><td><code>ITL / TPOT p95</code> (ms/token)</td><td>&le; 50 ms (&ge; 20 tok/s per user stream)</td><td>Lower max batch size, use FP8/NVFP4, or scale GPUs</td></tr>
<tr><td><strong>Stability &amp; Audit</strong></td><td>EvalHub + GuideLLM + MLflow</td><td>Error rate &amp; Artifact provenance</td><td>0% 4xx/5xx/timeouts; <code>evalcard.json</code> + JSON archived</td><td>Fix MaaS quota/timeouts (<code>RHOAIENG-71638</code>) &amp; re-run</td></tr>
</tbody></table></div>"""

    gate_script = """#!/usr/bin/env python3
""" + '"""Automated CI/CD Release Gate: combines EvalHub evalcard.json + GuideLLM JSON."""' + """
import json, sys

evalcard = json.load(open("evalcard.json"))
guide = json.load(open("guidellm-results/agentmode-qwen38-l40s-agent-p0.json"))

# 1. EvalHub Quality & Safety Gate
quality_ok = bool(evalcard["results"].get("overall_pass", False))
overall_score = evalcard["results"].get("overall_score", 0.0)

# 2. GuideLLM Latency SLO Gate (inspect target concurrency benchmark entry)
target_bench = guide["benchmarks"][-1]  # adjust index to match target concurrency level
ttft_p95_ms = target_bench["metrics"]["time_to_first_token_ms"]["successful"]["percentiles"]["p95"]
itl_p95_ms  = target_bench["metrics"]["inter_token_latency_ms"]["successful"]["percentiles"]["p95"]
err_count   = target_bench["metrics"]["request_totals"]["errored"]

slo_ok = (ttft_p95_ms <= 2500.0) and (itl_p95_ms <= 50.0) and (err_count == 0)

print(f"EvalHub pass={quality_ok} (score={overall_score:.3f}) | "
      f"GuideLLM p95 TTFT={ttft_p95_ms:.1f}ms, ITL={itl_p95_ms:.1f}ms, errors={err_count}")
sys.exit(0 if (quality_ok and slo_ok) else 1)"""

    parts.append(
        '<section id="step-8" data-step="step-8" class="step-card">\n'
        + sec_head("ICO_STD_SCALES", "Step 08 · Promotion Gate", "Evaluate the Dual-Track Release Gate Matrix", "Step 8 done")
        + '<p class="lede">Compare evaluation scores and latency targets before promoting a model.</p>\n'
        + gate_table + "\n"
        + pt.fold_code("CI/CD Gate Script: verify evalcard.json + GuideLLM p95 SLOs", gate_script, "Python")
        + "\n</section>"
    )

    # ── FILTERABLE TROUBLESHOOTING MATRIX ────────────────────────────────────
    trouble_rows = [
        ("mlflow", "<code>message_code: mlflow_required_for_experiment</code> on job submit",
         "EvalHub CR lacks <code>MLFLOW_TRACKING_URI</code> (having MLflow elsewhere in cluster does not auto-wire it).",
         "Add <code>MLFLOW_TRACKING_URI</code> + CA/token env vars in <code>EvalHub.spec.env</code>, wait for rollout, and retry."),
        ("mlflow", "Dashboard fails with <code>INVALID_PARAMETER_VALUE: Workspace context is required</code>",
         "<code>RHOAIENG-67534</code>: <code>MLflow</code> CR was created after <code>EvalHub</code> CR, leaving <code>workspaces_enabled=false</code>.",
         "Ensure <code>MLflow</code> CR exists first, then recreate/reconcile the <code>EvalHub</code> CR."),
        ("evalhub", "Dashboard reports Evaluations are not enabled despite healthy EvalHub pod",
         "<code>RHOAIENG-66068</code>: Dashboard BFF only discovers multi-tenant instances in <code>redhat-ods-applications</code>, or <code>disableEvalHub</code> is true.",
         "Set <code>disableEvalHub: false</code> in <code>OdhDashboardConfig</code> and host the Dashboard-backed instance in <code>redhat-ods-applications</code> (label tenants with <code>opendatahub.io/generated-namespace=true</code>)."),
        ("evalhub", "Job fails immediately with <code>message_code: queue_error</code>",
         "Kueue LocalQueue does not exist in tenant namespace, ClusterQueue is stopped, or <code>kueue.openshift.io/managed=true</code> label is missing.",
         "Verify both <code>evalhub.trustyai.opendatahub.io/tenant=</code> and <code>kueue.openshift.io/managed=true</code> labels plus <code>oc get localqueue</code> Active status."),
        ("evalhub", "<code>403 Forbidden</code> on EvalHub REST/CLI calls",
         "Caller lacks RBAC on virtual resources (<code>evaluations</code>, <code>collections</code>, <code>providers</code>) or missed <code>X-Tenant</code> header.",
         "Pass <code>-H \"X-Tenant: &lt;ns&gt;\"</code> and verify with <code>oc auth can-i create evaluations.trustyai.opendatahub.io -n &lt;ns&gt; --as=...</code>."),
        ("evalhub", "<code>evalhub eval logs &lt;job_id&gt;</code> returns empty or 404",
         "Kubernetes Job pod was already garbage-collected or deleted.",
         "Retrieve logs before pod deletion, or enable OCI/MLflow artifact export so outputs persist."),
        ("lmeval", "Legacy <code>LMEvalJob</code> fails trying to download Hugging Face datasets",
         "<code>allowOnline</code> defaults to <code>false</code> in CR and <code>permitOnline</code> defaults to <code>deny</code> in DSC.",
         "Set <code>spec.components.trustyai.eval.lmeval.permitOnline: allow</code> in DSC and <code>allowOnline: true</code> in CR—or migrate to EvalHub."),
        ("garak", "Garak risk assessment fails on disconnected cluster during translation attack",
         "Helsinki-NLP translation models (<code>opus-mt-zh-en</code> / <code>en-zh</code>) cannot download from Hugging Face.",
         "Mirror models to S3 and set <code>hf_cache_path</code>, or disable translation via <code>garak_config.run.langproviders: null</code> (§7.2)."),
        ("guidellm", "<code>No such option '--processor'</code> at GuideLLM pod start",
         "Old template revision targeting pre-0.7.3 CLI flags.",
         "Use the updated <code>guidellm-benchmark-template.yaml</code> with <code>TOKENIZER_NAME</code> (emits <code>--tokenizer</code> JSON)."),
        ("guidellm", "<code>Backend validation request failed</code> with HTTP 500 on <code>/health</code>",
         "GuideLLM worker startup check probes <code>/health</code>, which MaaS gateways do not expose reliably.",
         "Keep <code>VALIDATE_BACKEND=false</code> (default) and inspect the pod&rsquo;s <code>[preflight] GET /v1/models</code> output."),
        ("guidellm", "Burst of HTTP <code>429 Too Many Requests</code> during GuideLLM sweep",
         "MaaS <code>TokenRateLimitPolicy</code> tier ceiling is lower than benchmark token burn rate.",
         "Benchmark using a high-quota/unlimited benchmark <code>MaaSSubscription</code>, or compare ungoverned vs. governed gateway."),
        ("guidellm", "HTTP <code>500/503</code> errors under high concurrency while vLLM pods are healthy",
         "<code>RHOAIENG-71638</code>: Kuadrant WASM default <code>200ms</code> Authorino timeout triggers <code>failureMode: deny</code>.",
         "Patch <code>AUTH_SERVICE_TIMEOUT=2s</code> on the <code>rhcl-operator</code> Subscription and retest."),
        ("guidellm", "Pod log goes silent after <code>Setup complete, starting benchmarks...</code>",
         "Normal in GuideLLM v0.7.3: TTY progress bar is suppressed in non-interactive pods until all levels finish.",
         "Leave <code>LOG_PROGRESS=true</code> for 60s elapsed-time heartbeats; confirm traffic in vLLM metrics."),
        ("guidellm", "<code>OOMKilled</code> near end of sweep or inflated latency at high streams",
         "Results buffered in memory exceed <code>8Gi</code>, or loadgen pod is CPU-throttled.",
         "Raise <code>LOADGEN_MEMORY_LIMIT</code> / <code>LOADGEN_CPU_LIMIT</code>, shorten <code>MAX_SECONDS</code>, or increase <code>PARALLELISM</code>."),
    ]
    rows_html = "\n".join(
        f'<tr data-cat="{cat}"><td>{sym}</td><td>{cause}</td><td>{fix}</td></tr>'
        for cat, sym, cause, fix in trouble_rows
    )

    parts.append(
        '<section id="troubleshooting">\n'
        + sec_head("ICO_STD_ALERT", "Operations · Diagnostics", "Filterable Troubleshooting Matrix")
        + '<p class="lede">Search by error text, HTTP status or component.</p>\n'
        + '<div class="filter-bar">'
        + '<input id="tSearch" class="filter-input" type="search" placeholder="Filter symptoms, Jira IDs, HTTP codes (e.g. mlflow, 429, 71638, --processor)...">'
        + '<button type="button" class="fpill active" data-cat="all">All (14)</button>'
        + '<button type="button" class="fpill" data-cat="evalhub">EvalHub</button>'
        + '<button type="button" class="fpill" data-cat="mlflow">MLflow</button>'
        + '<button type="button" class="fpill" data-cat="lmeval">LM-Eval</button>'
        + '<button type="button" class="fpill" data-cat="garak">Garak</button>'
        + '<button type="button" class="fpill" data-cat="guidellm">GuideLLM</button>'
        + '</div>\n'
        + '<div class="tw"><table id="tTable"><thead><tr><th>Symptom / Error</th><th>Root Cause</th><th>Verified Fix</th></tr></thead><tbody>\n'
        + rows_html
        + '\n<tr data-cat="mlflow"><td><strong>RHOAI 3.6 Breaking Change:</strong> All MLflow jobs fail with <code>HTTP 400 x509: unknown authority</code> after upgrade</td><td>RHOAI 3.6 removed <code>MLFLOW_INSECURE_SKIP_VERIFY=true</code> and the generated CA bundle omits default self-signed ingress CA.</td><td>Copy <code>openshift-config-managed/default-ingress-cert</code> into a ConfigMap in the EvalHub namespace, reference it in <code>EvalHub.spec.mlflow.tls.caBundle</code>, and restart EvalHub pods.</td></tr>'
        + '\n<tr data-cat="garak"><td><strong>RHOAI 3.6:</strong> <code>garak-kfp</code> jobs fail with <code>401</code> or <code>ConnectTimeoutError</code> reaching DSPA</td><td>Port 8443 requires a token the job cannot send, and default DSP NetworkPolicy blocks port 8888.</td><td>Set <code>kfp_config.endpoint</code> to <code>https://ds-pipeline-dspa.&lt;ns&gt;.svc.cluster.local:8888</code> and add a <code>NetworkPolicy</code> allowing <code>app=evalhub,component=evaluation-job</code> pods to TCP port <code>8888</code>.</td></tr>'
        + '\n<tr data-cat="lmeval"><td><strong>RHOAI 3.6:</strong> <code>ifeval</code> fails with <code>Feature type &#39;Json&#39; not found</code></td><td>LMES <code>datasets</code> library lacks <code>Json</code> feature support for <code>google/IFEval</code>.</td><td>Use the <code>leaderboard_ifeval</code> benchmark instead (or stage a pre-processed offline dataset).</td></tr>'
        + '\n<tr data-cat="lmeval"><td><strong>Qwen4 / custom-code models:</strong> <code>lm_evaluation_harness</code> fails with <code>The repository ... contains custom code ... pass trust_remote_code=True</code></td><td>The EvalHub <code>lm_evaluation_harness</code> adapter calls <code>AutoTokenizer.from_pretrained(&lt;model.name&gt;)</code> without <code>trust_remote_code=True</code> and ignores top-level <code>trust_remote_code</code> in <code>parameters</code>.</td><td>Set <code>&quot;tokenizer&quot;: &quot;Qwen/Qwen3-32B&quot;</code> (a standard HF tokenizer without custom Python code) inside <code>benchmarks[].parameters</code>. Verified on <code>RedHatAI/Qwen4-35B-A3B-NVFP4</code> (<code>arc_easy</code>: <code>acc=0.80</code>, <code>acc_norm=0.60</code>, PASS).</td></tr>'
        + '\n<tr data-cat="guidellm"><td><strong>EvalHub <code>guidellm / quick_perf_test</code>:</strong> Fails with <code>SweepProfile sweep_size: Input should be greater than or equal to 2</code></td><td><code>quick_perf_test</code> runs <code>--profile sweep</code>, where <code>rate</code> maps to <code>sweep_size</code> and rejects <code>rate: 1</code>.</td><td>Pass <code>&quot;rate&quot;: 2</code> (or higher) for <code>quick_perf_test</code>, or use the <code>concurrent</code> benchmark with <code>&quot;rate&quot;: 2</code>.</td></tr>'
        + '\n<tr data-cat="mlflow"><td><strong>RHOAI 3.6:</strong> EvalHub job fails on submit with <code>mlflow_request_failed</code> (<code>HTTP 400</code>)</td><td>MLflow workspace/TLS context is not initialized for the tenant when <code>experiment.name</code> is passed.</td><td>Configure <code>EvalHub.spec.mlflow.tls.caBundle</code> + MLflow workspace for the tenant, or omit <code>experiment</code> for standalone EvalHub runs.</td></tr>'
        + '\n</tbody></table></div>\n'
        + '</section>'
    )

    rhoai36_eval_notes = """<ul>
  <li><strong>LightEval &amp; AISI Inspect AI Providers (GA):</strong> Enterprise-signed Red Hat containers for multilingual/math/instruction evaluation (<code>lighteval</code>) and UK/US AISI safety/reasoning/coding evaluations (<code>inspect</code>) with regulatory EvalCards.</li>
  <li><strong>Hugging Face Hub &amp; Git Data Sources (GA):</strong> Point jobs directly at public/gated HF Hub datasets or Git repos (<code>test_data_ref.git</code> with branch/tag/SHA provenance and optional private-repo Secret) without staging to S3.</li>
  <li><strong>K8s Lifecycle Events &amp; <code>metrics_schema</code> (GA):</strong> EvalHub emits native Kubernetes Events + Job labels/annotations and returns typed <code>metrics_schema</code> (<code>numeric</code>, <code>categorical</code>, <code>array_ordered</code>, <code>array_unordered</code>, <code>time_series</code>).</li>
  <li><strong>Python-Native TrustyAI Service + PostgreSQL Backend (GA):</strong> Replaces legacy Java core with drop-in Python runtime + PostgreSQL support (no separate MariaDB required).</li>
  <li><strong>Dashboard Benchmark Collections, Failure Diagnostics &amp; OTel Traces (TP):</strong> Run curated collections (<code>tool-use-v1</code>, <code>multimodal-v1</code>, <code>software-v1</code>, <code>trustworthiness-v1</code>), inspect inline pod logs &amp; failure origins in UI, and trace per-phase spans (<code>evalhub.evaluation.inference</code>).</li>
  <li><strong>Breaking Change:</strong> <code>MLFLOW_INSECURE_SKIP_VERIFY=true</code> is <strong>removed in 3.6</strong> — use <code>EvalHub.spec.mlflow.tls.caBundle</code> instead.</li>
</ul>"""

    rhoai36_eval_yaml = """# RHOAI 3.6 EvalHub CR with LightEval, Inspect AI, and TLS CA bundle for external MLflow
apiVersion: trustyai.opendatahub.io/v1
kind: EvalHub
metadata:
  name: evalhub
  namespace: redhat-ods-applications
spec:
  replicas: 1
  database:
    type: sqlite
  providers:
    - lm-evaluation-harness
    - lighteval
    - inspect
    - garak
    - guidellm
  mlflow:
    tls:
      caBundle:
        configMapName: mlflow-ingress-ca
        key: ca-bundle.crt
  env:
    - name: MLFLOW_TRACKING_URI
      value: https://mlflow.redhat-ods-applications.svc.cluster.local:8443"""

    rhoai36_live_bench = """<div class="tw"><table>
<thead><tr><th>EvalHub Job (<code>demo-llm</code>)</th><th>Provider / Benchmark</th><th>Target Endpoint</th><th>Measured Result</th><th>Outcome</th></tr></thead>
<tbody>
<tr><td><code>qwen4-35b-a3b-lighteval-arc-easy</code></td><td><code>lighteval</code> / <code>arc:easy</code> (10 ex, zero-shot, no tokenizer override needed)</td><td>MaaS Gateway &rarr; Qwen4-35B-A3B-NVFP4 (Blackwell 96GB)</td><td><code>arc:easy.acc: 0.90</code> (90% zero-shot)</td><td><span class="chip v">COMPLETED</span></td></tr>
<tr><td><code>qwen4-35b-a3b-lmeval-arc-easy</code></td><td><code>lm_evaluation_harness</code> / <code>arc_easy</code> (10 ex, <code>tokenizer: Qwen/Qwen3-32B</code>)</td><td>MaaS Gateway &rarr; Qwen4-35B-A3B-NVFP4 (Blackwell 96GB)</td><td><code>acc: 0.80</code>, <code>acc_norm: 0.60</code> (40 reqs in 2.6s)</td><td><span class="chip v">PASS</span></td></tr>
<tr><td><code>qwen4-35b-a3b-blackwell-perf-sweep</code></td><td><code>guidellm</code> / <code>quick_perf_test</code> (<code>rate: 2</code>, 10 reqs)</td><td>MaaS Gateway &rarr; Qwen4-35B-A3B-NVFP4 (Blackwell 96GB)</td><td><code>138.88</code> out tok/s · <code>301.74</code> prompt tok/s · <code>342.8 ms</code> TTFT · <code>0.47 ms</code> ITL</td><td><span class="chip v">PASS</span></td></tr>
<tr><td><code>qwen4-35b-a3b-concurrent-load</code></td><td><code>guidellm</code> / <code>concurrent</code> (<code>rate: 2</code>, 10 reqs)</td><td>MaaS Gateway &rarr; Qwen4-35B-A3B-NVFP4 (Blackwell 96GB)</td><td><code>137.38</code> out tok/s · <code>296.77</code> prompt tok/s · <code>273.5 ms</code> TTFT · <code>0.29 ms</code> ITL</td><td><span class="chip v">PASS</span></td></tr>
</tbody></table></div>"""

    parts.append(
        '<section id="rhoai36">\n'
        + sec_head("ICO_RH_AI", "RHOAI 3.6 Upgrades", "LightEval, Inspect AI, HF/Git Data &amp; Python TrustyAI")
        + '<p class="lede">New GA providers (LightEval &amp; AISI Inspect AI), HF Hub/Git data sources, Python-native TrustyAI with PostgreSQL, and <code>spec.mlflow.tls.caBundle</code> replacing <code>MLFLOW_INSECURE_SKIP_VERIFY</code>.</p>\n'
        + pt.fold_note("RHOAI 3.6 EvalHub &amp; TrustyAI Changes (GA / TP / Breaking)", rhoai36_eval_notes, kind="info", hint="6 major 3.6 updates")
        + pt.fold_note("Live-Verified RHOAI 3.6 EvalHub Results (Qwen4-35B-A3B-NVFP4 on Blackwell 96GB via MaaS)", rhoai36_live_bench, kind="ok", hint="4 completed benchmarks")
        + pt.fold_code("RHOAI 3.6 EvalHub YAML (LightEval + Inspect AI + MLflow CA Bundle)", rhoai36_eval_yaml, "YAML")
        + "\n</section>"
    )

    # ── LEGACY DELIVERABLE AUDIT & SOURCES ───────────────────────────────────
    audit_html = """<p>Audited legacy deliverable: <code>deliverables/guidellm-benchmark/guidellm-benchmark-guide.html</code> (companion files: <code>guidellm-benchmark-template.yaml</code>, <code>guidellm-results-viewer.yaml</code>).</p>
<div class="tw"><table>
<thead><tr><th>Audit Area</th><th>Status</th><th>Summary of Findings &amp; RHOAI 3.5 Enhancements</th></tr></thead>
<tbody>
<tr><td><strong>GuideLLM v0.7.3 CLI &amp; Template Mechanics</strong></td><td><span class="chip v">Verified &amp; Retained</span></td><td>Preserved all source-verified v0.7.3 findings: <code>--tokenizer</code> JSON replacing removed <code>--processor</code>, <code>VALIDATE_BACKEND=false</code> + <code>PREFLIGHT_CHECK=true</code> for gateway <code>/health</code> 500 avoidance, <code>GUIDELLM__DEFAULT_RESULTS_DIR</code> double-underscore env var, non-TTY <code>LOG_PROGRESS</code> heartbeat, RWX PVC + nginx <code>/dashboard/</code> viewer, Secret cleanup caveat, and v0.7.3 vs. v0.7.4 comparability warning.</td></tr>
<tr><td><strong>RHOAI 3.5 EvalHub &amp; Safety Integration</strong></td><td><span class="chip d">Enhanced</span></td><td>Added full RHOAI 3.5 GA EvalHub orchestration, mandatory <code>MLFLOW_TRACKING_URI</code> configuration (<code>mlflow_required_for_experiment</code>), virtual-resource RBAC, LM-Eval <code>v0.4.8</code> (noting standalone <code>LMEvalJob</code> deprecation), Garak GA red teaming, RAGAS grounding, EvalCard schema generation, and the Dual-Track Release Gate Matrix.</td></tr>
<tr><td><strong>MaaS Benchmarking Pitfalls</strong></td><td><span class="chip d">Enhanced</span></td><td>Added explicit guidance for isolating MaaS <code>TokenRateLimitPolicy</code> 429 skew, patching <code>AUTH_SERVICE_TIMEOUT=2s</code> on RHCL for concurrent bursts (<code>RHOAIENG-71638</code>), and separating <code>facebook-opt-125m-simulated</code> smoke tests from real GPU <code>Qwen3.8-27B-NVFP4</code> (L40S) capacity baselines.</td></tr>
<tr><td><strong>Red Hat Brand &amp; Super Guide UX</strong></td><td><span class="chip v">Upgraded</span></td><td>Migrated from teal custom theme to official offline Red Hat visual identity (<code>#EE0000</code>, <code>#151515</code>, Red Hat Display/Text/Mono, base64 PNG logos &amp; icons), collapsed drawers, interactive SVG diagrams, persistent checklist progress, and Fortune 500 footer.</td></tr>
</tbody></table></div>"""

    sources_html = """<ul>
  <li><code>raw/rhoai/3.5/evaluating-ai-systems.md</code> <span class="chip d">documented</span> — Chapters 1–7: EvalHub v0.3.0 CR &amp; architecture (§2.1–2.3), SDK/CLI (§2.4), Kueue TP (§2.8), providers/collections/API key auth/S3/PVC/OCI/MLflow (§2.9–2.20, §2.25–2.30), Dashboard &amp; comparison limitations (§3.1–3.3), EvalCards &amp; LMEval v0.4.8 (§5.1–5.4), deprecated standalone <code>LMEvalJob</code> (§6.1–6.7), Automated Risk Assessment / Garak (§7.1–7.7).</li>
  <li><code>raw/rhoai/3.5/release-notes.md</code> <span class="chip d">documented</span> — RHOAI 3.5 GA announcements (EvalHub GA, Garak Automated Red Teaming GA, EvalCards, auto <code>ServiceMonitor</code>, single-tenant mode, <code>LMEvalJob</code> deprecation) and known issues <code>RHOAIENG-66068</code>, <code>RHOAIENG-67534</code>, <code>RHOAIENG-71638</code>, <code>RHOAIENG-49017</code>.</li>
  <li><code>wiki/pages/evalhub-mlflow-required-for-experiment.md</code> <span class="chip d">documented + user-reported</span> — Verbatim <code>mlflow_required_for_experiment</code> rejection, diagnostic sequence, and <code>MLFLOW_TRACKING_URI</code> CR remediation.</li>
  <li><code>deliverables/guidellm-benchmark/guidellm-benchmark-guide.html</code> <span class="chip d">source-audited</span> — GuideLLM v0.7.3 package inspection (<code>--tokenizer</code>, <code>VALIDATE_BACKEND</code>, <code>LOG_PROGRESS</code>, RWX viewer architecture, workload presets, and troubleshooting table). Note: live v0.7.3 image execution was noted as unverified in the source guide—always run the 30-second smoke test first.</li>
</ul>"""

    parts.append(
        '<section id="audit-sources">\n'
        + sec_head("ICO_STD_HIERARCHY", "Governance · Provenance", "Sources and references")
        + '<p class="lede">See the evaluation and benchmarking documentation.</p>\n'
        + pt.fold_note("Documentation and wiki references", sources_html, kind="info", hint="4 primary sources")
        + "\n</section>"
    )

    return "\n\n".join(parts)


def main() -> None:
    badges_html = (
        '<span class="chip v">RHOAI 3.6.0 · LightEval &amp; Inspect AI GA</span>'
        '<span class="chip v">LM-Eval v0.4.8 · Garak · Python TrustyAI</span>'
        '<span class="chip d">GuideLLM · HF Hub &amp; Git Data</span>'
        '<span class="chip tp">Collections · OTel Traces (TP)</span>'
    )

    verified_html = ('<p class="attention"><strong>Before a long benchmark</strong> Run a 30-second smoke test against the model endpoint. On RHOAI 3.6, replace removed <code>MLFLOW_INSECURE_SKIP_VERIFY</code> with <code>spec.mlflow.tls.caBundle</code>.</p>')

    rail_items = [
        ("overview", "00", "Architecture & Scope"),
        ("step-1", "01", "Enable TrustyAI & Prechecks"),
        ("step-2", "02", "Deploy EvalHub + MLflow"),
        ("step-3", "03", "Tenant RBAC & CLI"),
        ("step-4", "04", "Quality, RAG & Safety"),
        ("step-5", "05", "EvalCards & MLflow"),
        ("step-6", "06", "GuideLLM Stack Setup"),
        ("step-7", "07", "MaaS Latency Sweeps"),
        ("step-8", "08", "Release Gate Matrix"),
        ("rhoai36", "36", "RHOAI 3.6 Updates"),
        ("troubleshooting", "TR", "Troubleshooting"),
        ("audit-sources", "AU", "Audit & Sources"),
    ]

    out = pt.render_subguide(
        module_id="evalhub",
        page_title="EvalHub & Performance Benchmarking",
        eyebrow="Red Hat OpenShift AI 3.6 · Module 06 · TrustyAI, LightEval, Inspect AI & GuideLLM",
        h1="EvalHub & LLM Performance Benchmarking",
        subtitle='Evaluate models with LightEval, AISI Inspect AI, LM-Eval, Garak & GuideLLM on Python-native TrustyAI.',
        badges_html=badges_html,
        skus=[
            ("ICO_RH_OPENSHIFT", "OpenShift 4.22"),
            ("ICO_RH_AI", "OpenShift AI 3.6.0"),
            ("ICO_RH_CONNECTIVITY_LINK", "Connectivity Link 1.5.1+"),
        ],
        comps=[
            ("ICO_COMP_OPERATOR", "TrustyAI & EvalHub"),
            ("ICO_COMP_ORCHESTRATOR", "LM-Eval v0.4.8 · Garak · RAGAS"),
            ("ICO_COMP_OBSERVABILITY", "GuideLLM v0.7.3 · MLflow"),
        ],
        verified_html=verified_html,
        sections_html=pt.cluster_execution("evalhub") + build_sections(),
        rail_items=rail_items,
        out_path=OUT_PATH,
    )

    res = pt.verify_html(out)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
