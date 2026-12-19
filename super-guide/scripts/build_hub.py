#!/usr/bin/env python3
"""Build the pluggable Red Hat AI Enterprise PoC Super Guide Hub (index.html).

Reads registry.json and renders a standalone, offline-ready, Red Hat-branded
portal linking all PoC modules (keeping maas-guide/maas-poc-runbook.html
untouched) with live cross-module progress tracking, track presets, and an
interactive clickable end-to-end architecture map.
"""
from __future__ import annotations

import html as hlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "shared"))
import poc_theme  # noqa: E402


HUB_EXTRA_CSS = r"""
.hub-shell{max-width:1320px;margin:0 auto;padding:24px 20px 52px}
.hub-hero{display:flex;align-items:center;justify-content:space-between;gap:12px;background:#151515;color:white;border-left:3px solid var(--red);border-radius:6px;padding:14px 20px;margin-bottom:14px}
.hub-hero h1{font:650 clamp(20px,2.4vw,28px)/1.15 var(--font-display);margin:0}
.hub-progress{font:500 12px var(--font-text);color:#d5d5d5;white-space:nowrap}
.hub-progress strong{color:white;margin-left:4px}
#architecture .arch-card{max-width:850px;margin:10px 0 0;padding:0;border:0;background:transparent}
#architecture .arch-svg-wrap{padding:3px}
#architecture .arch-inspector{min-height:30px;margin-top:4px;padding:5px 10px}
#architecture .ai-t:empty{display:none}
/* Interactive Track Selector */
.track-bar{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:14px 0 18px}
.track-btn{text-align:left;background:var(--surface);border:1px solid var(--line);border-top:3px solid var(--line-strong);border-radius:var(--radius);padding:12px 14px;cursor:pointer;transition:all .15s ease;color:var(--ink)}
.track-btn:hover{border-top-color:var(--red);transform:translateY(-1px)}
.track-btn.active{border-color:var(--red);border-top:3px solid var(--red);background:var(--red-soft)}
.track-top{display:flex;align-items:center;justify-content:space-between;gap:6px;margin-bottom:4px}
.track-name{font:700 13.5px/1.2 var(--font-display);color:var(--ink)}
.track-dur{font:600 10.5px var(--font-mono);color:var(--muted);background:var(--subtle);padding:2px 6px;border-radius:4px;white-space:nowrap}
.track-desc{font:400 12px/1.35 var(--font-text);color:var(--muted)}

/* Filter & Search Controls */
.ctrl-row{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;margin-bottom:14px}
.cat-pills{display:flex;flex-wrap:wrap;gap:6px}
.cat-pill{background:var(--surface);border:1px solid var(--line);color:var(--muted);border-radius:999px;padding:5px 12px;font:600 12px var(--font-display);cursor:pointer}
.cat-pill:hover{border-color:var(--red);color:var(--ink)}
.cat-pill.active{background:#151515;border-color:#151515;color:#fff}
.hub-search{background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:6px 12px;font:400 13px var(--font-text);color:var(--ink);min-width:240px}
.hub-search:focus{outline:none;border-color:var(--red)}

/* Pluggable Module Cards */
.mod-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(360px,1fr));gap:16px;margin-bottom:22px}
.mod-card{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:18px 20px;display:flex;flex-direction:column;gap:10px;transition:transform .15s ease,border-color .15s ease,box-shadow .15s ease;position:relative}
.mod-card:hover{border-color:var(--red);transform:translateY(-2px);box-shadow:0 8px 22px rgba(0,0,0,.08)}
.mod-card.dimmed{opacity:.38}
.mod-card.hidden{display:none}
.mod-top{display:flex;align-items:flex-start;justify-content:space-between;gap:10px}
.mod-head-left{display:flex;align-items:center;gap:12px;min-width:0}
.mod-ico{width:42px;height:42px;border-radius:6px;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.mod-ico.sku{background:#151515;border:1px solid #333}
.mod-ico.comp{background:#ffffff;border:1px solid var(--line)}
.mod-code{font:700 10.5px var(--font-mono);color:var(--red-deep);letter-spacing:.06em;text-transform:uppercase}
.mod-title{font:700 17px/1.2 var(--font-display);margin:2px 0 0;color:var(--ink)}
.mod-sum{font:400 13.5px/1.45 var(--font-text);color:var(--muted);margin:0}
.mod-tags{display:flex;flex-wrap:wrap;gap:5px}
.mod-tag{font:600 11px var(--font-mono);background:var(--subtle);color:var(--ink);border:1px solid var(--line);border-radius:4px;padding:2px 7px}
.mod-prog-row{display:flex;align-items:center;gap:8px;margin-top:auto;padding-top:6px;border-top:1px solid var(--line)}
.mod-bar{flex:1;height:6px;background:var(--subtle);border-radius:3px;overflow:hidden}
.mod-fill{height:100%;width:0%;background:var(--ok);transition:width .25s ease}
.mod-pct{font:600 11px var(--font-mono);color:var(--muted);min-width:56px;text-align:right}
.mod-foot{display:flex;align-items:center;justify-content:space-between;gap:8px;padding-top:4px}
.mod-meta{font:500 11.5px var(--font-mono);color:var(--muted)}
.mod-open{display:inline-flex;align-items:center;gap:6px;background:#151515;color:#fff;border:1px solid #151515;border-radius:5px;padding:6px 13px;font:700 12.5px var(--font-display);text-decoration:none}
.mod-open:hover{background:var(--red);border-color:var(--red);color:#fff;text-decoration:none}

/* Track Order Banner */
.track-order{display:none;background:var(--surface);border:1px solid var(--line);border-left:4px solid var(--red);border-radius:6px;padding:10px 14px;margin-bottom:14px;font:500 13px var(--font-text);align-items:center;flex-wrap:wrap;gap:8px}
.track-order.show{display:flex}
.track-step-chip{display:inline-flex;align-items:center;gap:5px;background:var(--subtle);border:1px solid var(--line);border-radius:4px;padding:3px 8px;font:600 12px var(--font-display);color:var(--ink);text-decoration:none}
.track-step-chip:hover{border-color:var(--red);color:var(--red-deep);text-decoration:none}

@media(max-width:960px){
  .track-bar{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:600px){
  .track-bar{grid-template-columns:1fr}
  .mod-grid{grid-template-columns:1fr}
}
"""


def build_e2e_svg() -> str:
    """Clean, zero-overlap clickable End-to-End Red Hat AI PoC Architecture SVG."""
    svg = """<svg viewBox="0 0 940 370" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Red Hat AI Enterprise PoC End-to-End Architecture">
  <defs>
    <marker id="arr-rh" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0,1 L10,5 L0,9 z" fill="#4d4d4f"/>
    </marker>
    <marker id="arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0,1 L10,5 L0,9 z" fill="#ee0000"/>
    </marker>
  </defs>

  <!-- Layer 1: Developer & Consumer Entry -->
  <rect x="14" y="14" width="912" height="78" rx="8" fill="#f7f7f7" stroke="#d5d5d5"/>
  <text x="28" y="33" font-family="Red Hat Display,sans-serif" font-size="10.5" font-weight="700" fill="#a60000" letter-spacing="1">EXPERIENCE &amp; CONSUMPTION LAYER</text>

  <g class="arch-node" data-mod="workbenches" data-href="guides/workbenches-runbook.html" data-tip="07 Workbenches &amp; IDEs — JupyterLab, VSCode &amp; RStudio with GPU HardwareProfiles, custom UBI9 images, CA trust, and MaaS/MLflow SDK wiring. Click card to open.">
    <rect x="28" y="42" width="205" height="40" rx="6" fill="#ffffff" stroke="#151515" stroke-width="1.5"/>
    <text x="130" y="60" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="12.5" font-weight="700" fill="#151515">07 · Workbenches &amp; IDEs</text>
    <text x="130" y="74" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.5" fill="#4d4d4f">Jupyter · VSCode · Custom Images</text>
  </g>

  <g class="arch-node" data-mod="agents" data-href="guides/agent-management-runbook.html" data-tip="04 Agent Management &amp; Guardrails — GenAI Playground, Llama Stack (OGX), RAG vector stores, FMS Orchestrator + NeMo Guardrails, and sandboxed OpenShell agents.">
    <rect x="258" y="42" width="225" height="40" rx="6" fill="#ffffff" stroke="#151515" stroke-width="1.5"/>
    <text x="370" y="60" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="12.5" font-weight="700" fill="#151515">04 · Agents &amp; Guardrails</text>
    <text x="370" y="74" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.5" fill="#4d4d4f">Playground · Llama Stack · Safety</text>
  </g>

  <g class="arch-node" data-mod="evalhub" data-href="guides/evalhub-runbook.html" data-tip="06 EvalHub &amp; Benchmarking — TrustyAI EvalHub v0.3, LMEval, Garak safety suites, and GuideLLM latency/throughput SLO sweeps feeding promotion gates.">
    <rect x="508" y="42" width="195" height="40" rx="6" fill="#ffffff" stroke="#151515" stroke-width="1.5"/>
    <text x="605" y="60" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="12.5" font-weight="700" fill="#151515">06 · EvalHub &amp; SLOs</text>
    <text x="605" y="74" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.5" fill="#4d4d4f">LMEval · Garak · GuideLLM</text>
  </g>

  <g class="arch-node" data-mod="mlflow" data-href="guides/mlflow-runbook.html" data-tip="05 MLflow &amp; Model Registry — Managed MLflow 3.14 experiment tracking, OpenAI/MaaS GenAI trace spans, and Model Registry + Catalog lifecycle governance.">
    <rect x="728" y="42" width="184" height="40" rx="6" fill="#ffffff" stroke="#151515" stroke-width="1.5"/>
    <text x="820" y="60" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="12.5" font-weight="700" fill="#151515">05 · MLflow &amp; Registry</text>
    <text x="820" y="74" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.5" fill="#4d4d4f">Traces · Experiments · Catalog</text>
  </g>

  <!-- Layer 2: Governance & Gateway Plane -->
  <rect x="14" y="114" width="912" height="104" rx="8" fill="#151515" stroke="#ee0000" stroke-width="1.5"/>
  <text x="28" y="135" font-family="Red Hat Display,sans-serif" font-size="10.5" font-weight="700" fill="#f56e6e" letter-spacing="1">GOVERNANCE, GATEWAY &amp; TELEMETRY CONTROL PLANE (RHCL / KUADRANT / ENVOY)</text>

  <g class="arch-node" data-mod="maas" data-href="maas-guide/maas-poc-runbook.html" data-tip="01 Models-as-a-Service (live inference and key revocation verified) — API keys, MaaSSubscription token budgets, AuthPolicy/TokenRateLimitPolicy, Redis AOF Limitador, Prometheus metrics, and Loki + Perses usage logs.">
    <rect x="28" y="146" width="420" height="58" rx="6" fill="#262626" stroke="#ee0000" stroke-width="1.5"/>
    <text x="238" y="168" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="13.5" font-weight="700" fill="#ffffff">01 · Models-as-a-Service (MaaS) Gateway</text>
    <text x="238" y="186" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="10" fill="#f56e6e">API Keys · Token Quotas · Prometheus · Loki Usage Logs</text>
  </g>

  <g class="arch-node" data-mod="mcp" data-href="guides/mcp-management-runbook.html" data-tip="03 MCP Management — MCP Catalog/Registry, MCP Lifecycle Operator, MCP Gateway + Virtual MCP Servers, OAuth/JWT tool RBAC, and audit logging.">
    <rect x="478" y="146" width="434" height="58" rx="6" fill="#262626" stroke="#f0561d" stroke-width="1.5"/>
    <text x="695" y="168" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="13.5" font-weight="700" fill="#ffffff">03 · MCP Gateway, Lifecycle &amp; Registry</text>
    <text x="695" y="186" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="10" fill="#f48157">Tool Catalog · Virtual MCP · OAuth/Authorino · Audit</text>
  </g>

  <!-- Layer 3: Inference & GPU Infrastructure Plane -->
  <rect x="14" y="240" width="912" height="114" rx="8" fill="#f7f7f7" stroke="#d5d5d5"/>
  <text x="28" y="259" font-family="Red Hat Display,sans-serif" font-size="10.5" font-weight="700" fill="#151515" letter-spacing="1">OPENSHIFT AI 3.6 ACCELERATOR, SERVING &amp; STORAGE FOUNDATION</text>

  <g class="arch-node" data-mod="gpu" data-href="guides/gpu-management-runbook.html" data-tip="02 GPU Management &amp; Serving (single-GPU path verified) — NVIDIA GPU Operator, HardwareProfiles (NVidia GPU L40s 48GB / g6e.2xlarge), Kueue queues, RWX CephFS model weights, vLLM (Marlin NVFP4/FP8), and llm-d EPP routing.">
    <rect x="28" y="270" width="380" height="70" rx="6" fill="#ffffff" stroke="#3e8635" stroke-width="1.5"/>
    <text x="218" y="294" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="13" font-weight="700" fill="#151515">02 · GPU Serving (vLLM / llm-d)</text>
    <text x="218" y="313" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.5" fill="#2e6b24">L40S 48GB · Kueue · CephFS RWX</text>
    <text x="218" y="329" text-anchor="middle" font-family="Red Hat Text,sans-serif" font-size="9.5" fill="#4d4d4f">Qwen3.8-27B-NVFP4 · OPT-125M</text>
  </g>

  <g class="arch-node" data-mod="external-models" data-href="guides/external-models-runbook.html" data-tip="08 External Models (OpenAI, Claude &amp; Cloud LLMs) — Native inference.opendatahub.io ExternalProvider + ExternalModel CRDs, Multi-Provider API Passthrough (/v1/messages &amp; /v1/responses), Claude Code single-URL routing, Azure/Vertex/Bedrock, and weighted routing.">
    <rect x="424" y="270" width="314" height="70" rx="6" fill="#ffffff" stroke="#ee0000" stroke-width="1.5"/>
    <text x="581" y="294" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="13" font-weight="700" fill="#151515">08 · External Models (Cloud LLMs)</text>
    <text x="581" y="313" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9.5" fill="#a60000">OpenAI · Claude · Azure · Vertex · Bedrock</text>
    <text x="581" y="329" text-anchor="middle" font-family="Red Hat Text,sans-serif" font-size="9.5" fill="#4d4d4f">API Passthrough · Single-URL Routing</text>
  </g>

  <g class="arch-node" data-mod="pluggable" data-tip="Pluggable Architecture — Drop any new PoC capability runbook into guides/ and add 1 JSON block in registry.json.">
    <rect x="754" y="270" width="158" height="70" rx="6" fill="#ffffff" stroke="#0066cc" stroke-width="1.5" stroke-dasharray="6 4"/>
    <text x="833" y="295" text-anchor="middle" font-family="Red Hat Display,sans-serif" font-size="12" font-weight="700" fill="#0066cc">+ Pluggable Slots</text>
    <text x="833" y="313" text-anchor="middle" font-family="Red Hat Mono,monospace" font-size="9" fill="#4d4d4f">registry.json</text>
    <text x="833" y="329" text-anchor="middle" font-family="Red Hat Text,sans-serif" font-size="9" fill="#4d4d4f">Fine-Tuning · Edge</text>
  </g>

  <!-- Clean vertical connectors (zero text overlap) -->
  <line x1="130" y1="82" x2="130" y2="144" stroke="#ee0000" stroke-width="1.6" marker-end="url(#arr-red)"/>
  <line x1="330" y1="82" x2="330" y2="144" stroke="#ee0000" stroke-width="1.6" marker-end="url(#arr-red)"/>
  <line x1="420" y1="82" x2="540" y2="144" stroke="#f0561d" stroke-width="1.6" marker-end="url(#arr-rh)"/>
  <line x1="605" y1="82" x2="415" y2="144" stroke="#4d4d4f" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#arr-rh)"/>
  <line x1="703" y1="62" x2="726" y2="62" stroke="#4d4d4f" stroke-width="1.4" marker-end="url(#arr-rh)"/>
  <line x1="218" y1="204" x2="218" y2="268" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-red)"/>
  <line x1="360" y1="204" x2="520" y2="268" stroke="#ee0000" stroke-width="1.8" marker-end="url(#arr-red)"/>
  <line x1="833" y1="204" x2="833" y2="268" stroke="#4d4d4f" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#arr-rh)"/>
</svg>"""
    return (
        f'<div class="arch-card"><div class="arch-svg-wrap">{svg}</div>'
        '<div class="arch-inspector"><strong class="ai-t"></strong>'
        '<span class="ai-d">Select a component to find its module.</span></div></div>'
    )


def build_hub() -> Path:
    reg = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
    assets = poc_theme.load_brand_assets()
    modules = sorted(reg["modules"], key=lambda m: m["order"])
    tracks = reg["tracks"]
    categories = ["All"] + list(dict.fromkeys(m["category"] for m in modules))

    # Build track selector buttons
    track_btns = []
    for idx, t in enumerate(tracks):
        active = " active" if idx == 0 else ""
        track_btns.append(
            f'<button class="track-btn{active}" data-track="{hlib.escape(t["id"])}" '
            f'data-mods="{hlib.escape(",".join(t["modules"]))}">'
            f'<div class="track-top"><span class="track-name">{hlib.escape(t["name"])}</span>'
            f'<span class="track-dur">{hlib.escape(t["duration"])}</span></div>'
            f'<div class="track-desc">{hlib.escape(t["summary"])}</div>'
            f'</button>'
        )

    # Build category pills
    cat_pills = []
    for idx, c in enumerate(categories):
        active = " active" if idx == 0 else ""
        cat_pills.append(
            f'<button class="cat-pill{active}" data-cat="{hlib.escape(c)}">{hlib.escape(c)}</button>'
        )

    # Build module cards
    cards_html = []
    for m in modules:
        ico_src = assets.get(m["icon"], assets["ICO_RH_AI"])
        badge_cls = "sku" if m["badgeType"] == "sku" else "comp"
        search_blob = " ".join([
            m["title"], m["category"], m["summary"],
            " ".join(m["capabilities"]), " ".join(m["prerequisites"]),
        ]).lower()
        cards_html.append(
            f'<article class="mod-card" id="card-{hlib.escape(m["id"])}" '
            f'data-id="{hlib.escape(m["id"])}" data-cat="{hlib.escape(m["category"])}" '
            f'data-search="{hlib.escape(search_blob)}" '
            f'data-storage="{hlib.escape(m["storageKey"])}" data-total="{int(m["totalSteps"])}">'
            f'<div class="mod-top">'
            f'<div class="mod-head-left">'
            f'<div class="mod-ico {badge_cls}"><img class="rh-ico s24" src="{ico_src}" alt=""></div>'
            f'<div><div class="mod-code">MODULE {hlib.escape(m["code"])} · {hlib.escape(m["category"])}</div>'
            f'<h3 class="mod-title">{hlib.escape(m["title"])}</h3></div>'
            f'</div>'
            f'</div>'
            f'<p class="mod-sum">{hlib.escape(m["summary"])}</p>'
            f'<div class="mod-prog-row">'
            f'<div class="mod-bar"><div class="mod-fill" data-fill="{hlib.escape(m["id"])}"></div></div>'
            f'<span class="mod-pct" data-pct="{hlib.escape(m["id"])}">0/{int(m["totalSteps"])} done</span>'
            f'</div>'
            f'<div class="mod-foot">'
            f'<span class="mod-meta">⏱ {hlib.escape(m["duration"])}</span>'
            f'<a class="mod-open" href="{hlib.escape(m["href"])}">Open tutorial →</a>'
            f'</div>'
            f'</article>'
        )

    console_links = " · ".join(
        f'<a href="{hlib.escape(url)}">{hlib.escape(label)}</a>'
        for module in modules for label, url in module.get("consoleLinks", {}).items()
    )
    console_drawer = poc_theme.fold_note("Open cluster resources", console_links)
    rhoai36_drawer = poc_theme.fold_note(
        "What's New in Red Hat OpenShift AI 3.6 GA (Platform & Module Highlights)",
        """<ul>
          <li><strong>Platform (Module 00 / G0):</strong> <code>DataScienceCluster</code> v3 API (<code>aiHub</code>, <code>dashboard.standard</code> / <code>maasPortal</code>, <code>data.featureStore</code> / <code>dataRegistry</code>; retired <code>trainingoperator</code>, <code>llamastackoperator</code>, <code>kserve.wva</code>), <code>rhai-cli</code> pre-upgrade lint, automatic operand <code>NetworkPolicy</code> (CIS 5.3.2), Central TLS Profile, and RHCL <code>1.5.1+</code> requirement.</li>
          <li><strong>MaaS &amp; External Models (Modules 01 / 08):</strong> External model egress <strong>GA</strong>, <strong>Praxis ExtProc</strong>, Loki-based showback <strong>GA</strong>, MaaS Guardrails <strong>GA</strong> (<code>AIGuardrail</code>), Dashboard external-model CRUD (TP), non-default tenant external models (TP), MaaS Portal (TP), Embedding models (TP), Inference Priority (TP), and Bulk API Key Revocation.</li>
          <li><strong>Serving &amp; GPU (Module 02):</strong> 11 built-in <code>ClusterServingRuntime</code>s (<code>v3-6-0-csr-kserve-*</code>), shared RWX <code>LocalModelNamespaceCache.spec.pvcRef</code> (GA), KEDA autoscaling replacing removed WVA, llm-d 1.0 (Hierarchical KV Tiering, InfiniBand P/D Disaggregation, OpenAI Batch API <code>/v1/batches</code>, Tool-Calling Observability, KServe Audit Logs), Kueue Cluster Queue Utilization (GA), and DRA MIG (TP).</li>
          <li><strong>MCP &amp; Agents (Modules 03 / 04):</strong> MCP Lifecycle Operator <strong>GA</strong>, Feast MCP Server <strong>GA</strong>, Gen AI Studio <strong>GA</strong>, AutoRAG <strong>GA</strong> (OCR &amp; audio), <strong>FMS Guardrails removed</strong> (NeMo Guardrails sole runtime + built-in offline CPU profiles), Red Hat OpenShell (TP), and callable Playground agents via Agent Sandbox (DP).</li>
          <li><strong>MLflow, EvalHub &amp; Workbenches (Modules 05 / 06 / 07):</strong> MLflow <code>3.17.0</code> + dedicated <em>Agent observability</em> nav + streaming/workspace-isolated artifacts + Skill Registry (TP); EvalHub LightEval &amp; AISI Inspect AI (GA) + HF Hub/Git data + Python-native TrustyAI (PostgreSQL) + <code>spec.mlflow.tls.caBundle</code> replacing removed <code>MLFLOW_INSECURE_SKIP_VERIFY</code>; minimal multi-arch workbenches (<code>Jupyter CPU universal</code>, <code>Code Server CPU</code>), GitHub Copilot in <code>code-server</code> (GA), Connection Verification (GA), and Workbenches 2.0 (DP).</li>
        </ul>""",
        kind="info",
        hint="RHOAI 3.6 GA summary",
    )

    plugin_snippet = """# 1. Create a new module script using shared/poc_theme.py:
#    scripts/build_<id>_guide.py
#    -> outputs guides/<id>-runbook.html
#
# 2. Register one entry in registry.json:
{
  "id": "finetuning",
  "order": 8,
  "code": "08",
  "title": "Distributed Fine-Tuning (InstructLab / Kubeflow)",
  "shortTitle": "Fine-Tuning",
  "category": "MLOps & Governance",
  "href": "guides/finetuning-runbook.html",
  "icon": "ICO_TRAIN",
  "badgeType": "comp",
  "status": "Docs-Verified (RHOAI 3.5)",
  "statusClass": "d",
  "duration": "45 min",
  "summary": "Multi-node LoRA/QLoRA fine-tuning with Kueue and Model Registry publishing.",
  "capabilities": ["Training Operator", "LoRA / QLoRA", "RWX Checkpoints"],
  "prerequisites": ["GPU Operator", "Kueue", "RWX PVC"],
  "storageKey": "rh_ai_poc_v1_finetuning",
  "totalSteps": 6,
  "preservedOriginal": false,
  "legacySources": []
}

# 3. Rebuild Hub & verify all HTML modules (SVG XML, zero nested details, JS syntax):
python3 scripts/build_hub.py"""

    plugin_drawer = poc_theme.fold_code(
        "Add a module",
        plugin_snippet,
        lang_hint="JSON / CLI",
    )

    base = reg["platformBaseline"]
    hub_js = f"""
(function(){{
  var REG = {json.dumps(reg)};
  var root = document.documentElement;
  var savedTheme = localStorage.getItem('rh_ai_poc_theme');
  if (savedTheme === 'dark') root.setAttribute('data-theme', 'dark');
  var tBtn = document.getElementById('themeBtn');
  function syncThemeBtn(){{
    tBtn.textContent = root.getAttribute('data-theme') === 'dark' ? '☀ Light' : '☾ Dark';
  }}
  syncThemeBtn();
  tBtn.addEventListener('click', function(){{
    var dark = root.getAttribute('data-theme') === 'dark';
    if (dark) {{ root.removeAttribute('data-theme'); localStorage.setItem('rh_ai_poc_theme', 'light'); }}
    else {{ root.setAttribute('data-theme', 'dark'); localStorage.setItem('rh_ai_poc_theme', 'dark'); }}
    syncThemeBtn();
  }});

  // Copy buttons for collapsed drawers
  document.querySelectorAll('.copy-btn').forEach(function(btn){{
    btn.addEventListener('click', function(e){{
      e.preventDefault(); e.stopPropagation();
      var fold = btn.closest('details.fold');
      var codeEl = fold ? fold.querySelector('pre code') : null;
      if (!codeEl) return;
      navigator.clipboard.writeText(codeEl.textContent).then(function(){{
        var orig = btn.textContent;
        btn.textContent = 'Copied ✓';
        btn.classList.add('copied');
        setTimeout(function(){{ btn.textContent = orig; btn.classList.remove('copied'); }}, 1600);
      }});
    }});
  }});

  // Interactive Architecture Inspector + click to scroll/highlight card
  document.querySelectorAll('.arch-card').forEach(function(card){{
    var insp = card.querySelector('.arch-inspector');
    var nodes = card.querySelectorAll('.arch-node');
    if (!insp || !nodes.length) return;
    nodes.forEach(function(n){{
      function show(){{
        nodes.forEach(function(o){{ o.classList.remove('selected'); }});
        n.classList.add('selected');
        var d = insp.querySelector('.ai-d');
        var t = insp.querySelector('.ai-t');
        var s = insp.querySelector('.ai-s');
        var txt = n.getAttribute('data-tip') || '';
        var parts = txt.split(' — ');
        if (t && parts.length > 1) {{
          t.textContent = parts[0];
          if (s) s.textContent = n.getAttribute('data-mod') || '';
          if (d) d.textContent = parts.slice(1).join(' — ');
        }} else if (d) {{
          d.textContent = txt;
        }}
      }}
      n.addEventListener('mouseenter', show);
      n.addEventListener('click', function(){{
        show();
        var mid = n.getAttribute('data-mod');
        if (mid && mid !== 'pluggable') {{
          var target = document.getElementById('card-' + mid);
          if (target) {{
            target.scrollIntoView({{behavior: 'smooth', block: 'center'}});
            target.style.borderColor = '#ee0000';
            setTimeout(function(){{ target.style.borderColor = ''; }}, 1400);
          }}
        }}
      }});
    }});
  }});

  // Aggregate live cross-module checklist progress from localStorage
  function refreshProgress(){{
    var grandDone = 0, grandTotal = 0;
    document.querySelectorAll('.mod-card').forEach(function(card){{
      var id = card.getAttribute('data-id');
      var key = card.getAttribute('data-storage');
      var total = parseInt(card.getAttribute('data-total') || '0', 10);
      var done = 0;
      try {{
        var raw = localStorage.getItem(key);
        if (raw) {{
          var obj = JSON.parse(raw);
          if (Array.isArray(obj)) done = obj.length;
          else if (obj && typeof obj === 'object') {{
            if (obj.done && typeof obj.done === 'object') done = Object.values(obj.done).filter(Boolean).length;
            else done = Object.values(obj).filter(Boolean).length;
          }}
        }}
      }} catch(e) {{}}
      if (done > total) done = total;
      grandDone += done;
      grandTotal += total;
      var pct = total ? Math.round((done / total) * 100) : 0;
      var fill = card.querySelector('[data-fill="' + id + '"]');
      var lbl = card.querySelector('[data-pct="' + id + '"]');
      if (fill) fill.style.width = pct + '%';
      if (lbl) lbl.textContent = done + '/' + total + ' done';
    }});
    var gpct = grandTotal ? Math.round((grandDone / grandTotal) * 100) : 0;
    var kVal = document.getElementById('hubKpiVal');
    if (kVal) kVal.textContent = gpct + '%';
  }}
  refreshProgress();
  window.addEventListener('storage', refreshProgress);

  // Track Selector + Category Filter + Search
  var activeTrack = 'all';
  var activeTrackMods = null;
  var activeCat = 'All';
  var searchEl = document.getElementById('hubSearch');
  var orderBar = document.getElementById('trackOrderBar');

  function applyFilters(){{
    var q = (searchEl.value || '').trim().toLowerCase();
    document.querySelectorAll('.mod-card').forEach(function(card){{
      var id = card.getAttribute('data-id');
      var cat = card.getAttribute('data-cat');
      var blob = card.getAttribute('data-search') || '';
      var matchCat = (activeCat === 'All' || cat === activeCat);
      var matchQ = (!q || blob.indexOf(q) !== -1);
      card.classList.toggle('hidden', !(matchCat && matchQ));
      var inTrack = (!activeTrackMods || activeTrackMods.indexOf(id) !== -1);
      card.classList.toggle('dimmed', !inTrack);
    }});
    if (activeTrack !== 'all' && activeTrackMods) {{
      var byId = {{}};
      REG.modules.forEach(function(m){{ byId[m.id] = m; }});
      var chips = activeTrackMods.map(function(id, i){{
        var m = byId[id];
        if (!m) return '';
        return '<a class="track-step-chip" href="' + m.href + '"><strong>' + (i + 1) + '.</strong> ' + m.shortTitle + '</a>';
      }}).join(' <span>→</span> ');
      orderBar.innerHTML = '<strong style="color:var(--red-deep);font-family:var(--font-display)">Recommended Sequence:</strong> ' + chips;
      orderBar.classList.add('show');
    }} else {{
      orderBar.classList.remove('show');
    }}
  }}

  document.querySelectorAll('.track-btn').forEach(function(btn){{
    btn.addEventListener('click', function(){{
      document.querySelectorAll('.track-btn').forEach(function(b){{ b.classList.remove('active'); }});
      btn.classList.add('active');
      activeTrack = btn.getAttribute('data-track');
      var raw = btn.getAttribute('data-mods') || '';
      activeTrackMods = activeTrack === 'all' ? null : raw.split(',');
      applyFilters();
    }});
  }});

  document.querySelectorAll('.cat-pill').forEach(function(pill){{
    pill.addEventListener('click', function(){{
      document.querySelectorAll('.cat-pill').forEach(function(p){{ p.classList.remove('active'); }});
      pill.classList.add('active');
      activeCat = pill.getAttribute('data-cat');
      applyFilters();
    }});
  }});

  searchEl.addEventListener('input', applyFilters);
}})();
"""

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{hlib.escape(reg["title"])}</title>
<style>
{poc_theme.SHARED_CSS}
{HUB_EXTRA_CSS}
</style>
</head>
<body>
<header class="topbar">
  <div class="tb-left">
    <img class="tb-logo" src="{assets["RH_LOGO_WHITE"]}" alt="Red Hat">
    <span class="tb-sep"></span>
    <span class="tb-title">OpenShift AI tutorials</span>
  </div>
  <div class="tb-right">
    <span class="chip dark">RHOAI {hlib.escape(base["rhoai"])}</span>
    <button class="tb-btn" id="themeBtn" type="button">☾ Dark</button>
  </div>
</header>

<div class="hub-shell">
  <header class="hub-hero">
    <h1>{hlib.escape(reg["title"])}</h1>
    <div class="hub-progress"><span>Your progress</span> <strong id="hubKpiVal">0%</strong></div>
  </header>

  <section id="modules">
    <div class="sec-head">
      <div class="sec-title-box">
        <div class="sec-ico"><img class="rh-ico s24" src="{assets["ICO_STD_CONTROL_PANEL"]}" alt=""></div>
        <div>
          <h2>Choose a track or module</h2>
        </div>
      </div>
    </div>

    <div class="track-bar">{"".join(track_btns)}</div>
    <div class="track-order" id="trackOrderBar"></div>

    <div class="ctrl-row">
      <div class="cat-pills">{"".join(cat_pills)}</div>
      <input class="hub-search" id="hubSearch" type="search" placeholder="Search modules…">
    </div>

    <div class="mod-grid">{"".join(cards_html)}</div>
  </section>

  <section id="architecture">
    <h2>Platform architecture</h2>
    {build_e2e_svg()}
  </section>

  <section id="validation">
    <h2>Quick links &amp; notes</h2>
    <p class="lede">Start MLflow before EvalHub. On RHOAI 3.6, use RHCL 1.5.1+ and DSC v3. <a href="guides/agent-management-runbook.html#playground-mcp">Playground tools</a> · <a href="guides/agent-management-runbook.html#mortgage-3730">Mortgage #3730</a></p>
    {rhoai36_drawer}
    {console_drawer}
    {plugin_drawer}
  </section>
</div>

<footer class="rh-footer">
  <div class="rh-footer-inner">
    <div class="rh-footer-brand">
      <img src="{assets["RH_LOGO_WHITE"]}" alt="Red Hat">
      <span class="rh-footer-copy">Red Hat AI · Enterprise PoC Super Guide (RHOAI {hlib.escape(base["rhoai"])} / OCP {hlib.escape(base["ocp"])})</span>
    </div>
    <p class="rh-footer-legal">Red Hat is the world’s leading provider of enterprise open source solutions, using a community-powered approach to deliver high-performing Linux, cloud, container, and Kubernetes technologies. Trusted by more than 90% of Fortune 500 companies.</p>
  </div>
</footer>
<script>
{hub_js}
</script>
</body>
</html>
"""
    out = ROOT / "index.html"
    out.write_text(html_doc, encoding="utf-8")
    res = poc_theme.verify_html(out)
    print(json.dumps(res, indent=2))
    if res.get("status") != "PASS":
        sys.exit(1)
    return out


if __name__ == "__main__":
    build_hub()
