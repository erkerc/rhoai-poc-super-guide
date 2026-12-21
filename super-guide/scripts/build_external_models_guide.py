#!/usr/bin/env python3
"""Build Module 08: External Models (OpenAI, Anthropic Claude & Cloud LLMs).

Generates:
  deliverables/rhoai-poc-super-guide/super-guide/guides/external-models-runbook.html

Covers RHOAI 3.5 native `inference.opendatahub.io/v1alpha1` ExternalProvider and
ExternalModel CRDs, Multi-Provider API Passthrough (Anthropic `/v1/messages` and
OpenAI `/v1/responses`), automatic cross-format translation (`/v1/chat/completions`),
single-URL body-based routing (Claude Code & OpenAI Codex), enterprise cloud
providers (Azure OpenAI, Vertex AI Claude, AWS Bedrock), weighted routing,
MaaS governance (`MaaSModelRef`, `MaaSSubscription`, `MaaSAuthPolicy`), and
Dashboard UI integration (`AI hub -> Models -> External models`).
"""
from __future__ import annotations

import sys
from pathlib import Path

SUPER_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SUPER_DIR / "shared"))

import poc_theme as pt  # noqa: E402

OUT_PATH = SUPER_DIR / "guides" / "external-models-runbook.html"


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
# SVG Diagram 1: Multi-Provider Routing, Translation & Native Passthrough
# ---------------------------------------------------------------------------
SVG_EXT_ARCH = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 350" role="img" aria-label="External Model Governance, Translation and Native Passthrough Architecture">
  <defs>
    <marker id="ex-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#4d4d4f"/>
    </marker>
    <marker id="ex-arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#ee0000"/>
    </marker>
    <marker id="ex-arr-ok" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#3e8635"/>
    </marker>
  </defs>

  <rect x="4" y="4" width="912" height="342" rx="8" fill="#f8f8f8" stroke="#d5d5d5"/>

  <!-- Column headers -->
  <text x="115" y="24" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#4d4d4f">1 · CLIENTS (MAAS API KEY)</text>
  <text x="415" y="24" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#a60000">2 · MAAS GATEWAY &amp; IPP ENGINE</text>
  <text x="765" y="24" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#2e6b24">3 · ISTIO EGRESS &amp; CLOUD LLMS</text>

  <!-- Gateway Zone Frame -->
  <rect x="242" y="34" width="346" height="296" rx="8" fill="#151515" stroke="#ee0000" stroke-width="1.6"/>
  <text x="415" y="55" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11" font-weight="700" fill="#f56e6e">maas-default-gateway (RHCL / Envoy / IPP)</text>

  <!-- Egress Zone Frame -->
  <rect x="616" y="34" width="286" height="296" rx="8" fill="#ffffff" stroke="#d5d5d5" stroke-dasharray="4 3"/>
  <text x="759" y="55" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#2e6b24">ServiceEntry + DestinationRule (TLS SIMPLE)</text>

  <!-- Connectors: Clients -> Gateway -->
  <line x1="214" y1="86" x2="254" y2="108" stroke="#ee0000" stroke-width="1.8" marker-end="url(#ex-arr-red)"/>
  <line x1="214" y1="180" x2="254" y2="180" stroke="#ee0000" stroke-width="1.8" marker-end="url(#ex-arr-red)"/>
  <line x1="214" y1="274" x2="254" y2="252" stroke="#ee0000" stroke-width="1.8" marker-end="url(#ex-arr-red)"/>

  <!-- Connectors: Inside Gateway -->
  <line x1="415" y1="138" x2="415" y2="158" stroke="#f56e6e" stroke-width="1.5" marker-end="url(#ex-arr-red)"/>
  <line x1="415" y1="226" x2="415" y2="246" stroke="#f56e6e" stroke-width="1.5" marker-end="url(#ex-arr-red)"/>

  <!-- Connectors: Gateway -> Cloud LLMs -->
  <line x1="574" y1="120" x2="628" y2="104" stroke="#3e8635" stroke-width="1.8" marker-end="url(#ex-arr-ok)"/>
  <line x1="574" y1="192" x2="628" y2="192" stroke="#3e8635" stroke-width="1.8" marker-end="url(#ex-arr-ok)"/>
  <line x1="574" y1="264" x2="628" y2="278" stroke="#3e8635" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#ex-arr-ok)"/>

  <!-- Client 1: OpenAI SDK / Playground -->
  <g class="arch-node" data-title="OpenAI SDK &amp; GenAI Playground" data-sub="POST /v1/chat/completions · Authorization: Bearer &lt;maas-key&gt;" data-tip="Standard OpenAI clients send requests with a MaaS API key. Routes to OpenAI directly or auto-translates to Anthropic Claude / Vertex AI while enforcing MaaS subscription token limits and NeMo Guardrails.">
    <rect x="18" y="48" width="196" height="74" rx="6" fill="#ffffff" stroke="#151515" stroke-width="1.5"/>
    <text x="116" y="72" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">OpenAI SDK / Playground</text>
    <text x="116" y="90" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#a60000">/v1/chat/completions</text>
    <text x="116" y="108" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="10" fill="#4d4d4f">Bearer MaaS Key · Translated</text>
  </g>

  <!-- Client 2: Anthropic SDK / Claude Code -->
  <g class="arch-node" data-title="Anthropic SDK &amp; Claude Code" data-sub="POST /v1/messages · x-api-key: &lt;maas-key&gt;" data-tip="Single-URL native passthrough (Tech Preview). Preserves Anthropic prompt caching, extended thinking, beta flags, and incremental streaming when ExternalModel sets apiFormat: messages.">
    <rect x="18" y="143" width="196" height="74" rx="6" fill="#fcebeb" stroke="#ee0000" stroke-width="1.6"/>
    <text x="116" y="167" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Claude Code / Anthropic SDK</text>
    <text x="116" y="185" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#a60000">/v1/messages (Passthrough)</text>
    <text x="116" y="203" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="10" fill="#4d4d4f">x-api-key · Caching · Thinking</text>
  </g>

  <!-- Client 3: OpenAI Responses / Codex -->
  <g class="arch-node" data-title="OpenAI Responses API &amp; Codex" data-sub="POST /v1/responses · Authorization: Bearer &lt;maas-key&gt;" data-tip="Native passthrough (Tech Preview) when ExternalModel sets apiFormat: openai-responses. Single gateway URL supports body-based model switching without URL changes.">
    <rect x="18" y="238" width="196" height="74" rx="6" fill="#e8f2fc" stroke="#0066cc" stroke-width="1.5"/>
    <text x="116" y="262" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">OpenAI Responses / Codex</text>
    <text x="116" y="280" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#0066cc">/v1/responses (Passthrough)</text>
    <text x="116" y="298" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="10" fill="#4d4d4f">Bearer MaaS Key · Single URL</text>
  </g>

  <!-- Gateway Block 1: Tier-1 Auth & Body Routing -->
  <g class="arch-node" data-title="Tier-1 Auth &amp; Body-Based Model Router" data-sub="Authorino + Pre-Auth ext_proc + Limitador" data-tip="Extracts model from X-Gateway-Model-Name or JSON body, authenticates user MaaS API key (Bearer or cluster-wide x-api-key), validates MaaSAuthPolicy + MaaSSubscription, and meters tokens on openai-chat.">
    <rect x="258" y="68" width="314" height="70" rx="6" fill="#262626" stroke="#f0561d" stroke-width="1.4"/>
    <text x="415" y="90" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#ffffff">Tier-1 Auth &amp; Body Model Routing</text>
    <text x="415" y="108" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#f48157">Authorino · X-Gateway-Model-Name</text>
    <text x="415" y="125" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#d5d5d5">MaaSAuthPolicy · Limitador (openai-chat)</text>
  </g>

  <!-- Gateway Block 2: IPP Translation vs Passthrough -->
  <g class="arch-node" data-title="IPP Format Detection &amp; Routing Engine" data-sub="Translation vs. Native Passthrough + Weights" data-tip="Matches client path suffix against ExternalModel apiFormat. Exact match on messages or openai-responses passes through unchanged; openai-chat translates and rewrites paths. Distributes across weighted externalProviderRefs.">
    <rect x="258" y="160" width="314" height="66" rx="6" fill="#262626" stroke="#ee0000" stroke-width="1.5"/>
    <text x="415" y="182" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#ffffff">IPP Format &amp; Weight Engine</text>
    <text x="415" y="200" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#f56e6e">Translate | Passthrough | Weight Split</text>
    <text x="415" y="216" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#d5d5d5">Rewrites targetModel &amp; outgoing :path</text>
  </g>

  <!-- Gateway Block 3: Tier-2 Provider Credential Injection -->
  <g class="arch-node" data-title="Tier-2 Provider Credential Injection" data-sub="Reads Secret (inference.llm-d.ai/ipp-managed=true)" data-tip="Strips user MaaS key and injects upstream provider credentials from namespace Secret: Bearer (OpenAI/Vertex OAuth2), x-api-key (Anthropic), api-key (Azure), or AWS SigV4 signing (Bedrock).">
    <rect x="258" y="248" width="314" height="68" rx="6" fill="#262626" stroke="#63993d" stroke-width="1.5"/>
    <text x="415" y="270" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#ffffff">Tier-2 Provider Auth Injection</text>
    <text x="415" y="288" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#8bc163">Secret (ipp-managed=true) -&gt; Upstream</text>
    <text x="415" y="305" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#d5d5d5">Bearer · x-api-key · api-key · SigV4 · OAuth2</text>
  </g>

  <!-- Provider 1: OpenAI -->
  <g class="arch-node" data-title="OpenAI API (api.openai.com)" data-sub="provider: openai · auth.type: apikey (Bearer)" data-tip="Serves GPT-4o, GPT-5, and o3 reasoning models via /v1/chat/completions (translated) or /v1/responses (native passthrough). Istio originates TLS SIMPLE on port 443.">
    <rect x="630" y="68" width="258" height="72" rx="6" fill="#edf7e9" stroke="#3e8635" stroke-width="1.6"/>
    <text x="759" y="92" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12.5" font-weight="700" fill="#151515">OpenAI (api.openai.com)</text>
    <text x="759" y="110" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#2e6b24">GPT-4o · GPT-5 · o3</text>
    <text x="759" y="128" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#4d4d4f">Authorization: Bearer &lt;provider-key&gt;</text>
  </g>

  <!-- Provider 2: Anthropic Claude -->
  <g class="arch-node" data-title="Anthropic API (api.anthropic.com)" data-sub="provider: anthropic · auth.type: apikey (x-api-key)" data-tip="Serves Claude Sonnet / Opus via /v1/messages. Supports both native Anthropic passthrough (Claude Code, prompt caching, extended thinking) and OpenAI Chat Completions auto-translation.">
    <rect x="630" y="156" width="258" height="72" rx="6" fill="#fef0eb" stroke="#f0561d" stroke-width="1.6"/>
    <text x="759" y="180" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12.5" font-weight="700" fill="#151515">Anthropic (api.anthropic.com)</text>
    <text x="759" y="198" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#b83d10">Claude Sonnet / Opus</text>
    <text x="759" y="216" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#4d4d4f">x-api-key: &lt;provider-key&gt;</text>
  </g>

  <!-- Provider 3: Enterprise Clouds -->
  <g class="arch-node" data-title="Azure OpenAI, Google Vertex AI &amp; AWS Bedrock" data-sub="provider: azure | vertex | bedrock" data-tip="Enterprise cloud endpoints: Azure OpenAI (api-key + templated deployment path), Vertex AI Claude (oauth2 + automatic anthropic_version injection &amp; beta header stripping), AWS Bedrock (SigV4 signing).">
    <rect x="630" y="244" width="258" height="72" rx="6" fill="#e6f6f8" stroke="#0097a7" stroke-width="1.5"/>
    <text x="759" y="268" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Azure · Vertex AI · Bedrock</text>
    <text x="759" y="286" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#006064">api-key · OAuth2 · SigV4</text>
    <text x="759" y="304" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#4d4d4f">Weighted Multi-Provider Routing</text>
  </g>
</svg>"""


# ---------------------------------------------------------------------------
# SVG Diagram 2: RHOAI 3.5 Native CRD Chain (inference.opendatahub.io)
# ---------------------------------------------------------------------------
SVG_EXT_CRDS = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 260" role="img" aria-label="RHOAI 3.5 ExternalModel Native CRD Ownership and Namespace Topology">
  <defs>
    <marker id="crd-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#4d4d4f"/>
    </marker>
    <marker id="crd-arr-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#ee0000"/>
    </marker>
  </defs>

  <rect x="4" y="4" width="912" height="252" rx="8" fill="#f8f8f8" stroke="#d5d5d5"/>

  <!-- Model Namespace Box -->
  <rect x="18" y="18" width="626" height="224" rx="8" fill="#ffffff" stroke="#151515" stroke-width="1.4"/>
  <text x="32" y="38" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#a60000">MODEL NAMESPACE: llm (label: maas.opendatahub.io/gateway-access=true)</text>

  <!-- Tenant Namespace Box -->
  <rect x="664" y="18" width="238" height="224" rx="8" fill="#151515" stroke="#ee0000" stroke-width="1.5"/>
  <text x="783" y="38" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#f56e6e">TENANT: models-as-a-service</text>

  <!-- Arrows -->
  <line x1="164" y1="114" x2="188" y2="114" stroke="#ee0000" stroke-width="1.8" marker-end="url(#crd-arr-red)"/>
  <line x1="336" y1="114" x2="360" y2="114" stroke="#ee0000" stroke-width="1.8" marker-end="url(#crd-arr-red)"/>
  <line x1="504" y1="114" x2="528" y2="114" stroke="#ee0000" stroke-width="1.8" marker-end="url(#crd-arr-red)"/>
  <line x1="632" y1="100" x2="678" y2="96" stroke="#ee0000" stroke-width="1.8" marker-end="url(#crd-arr-red)"/>
  <line x1="632" y1="130" x2="678" y2="184" stroke="#ee0000" stroke-width="1.8" marker-end="url(#crd-arr-red)"/>

  <!-- Node 1: Secret -->
  <g class="arch-node" data-title="Provider Credential Secret" data-sub="v1/Secret · label: inference.llm-d.ai/ipp-managed=true" data-tip="MUST be in the same namespace as ExternalProvider with data key 'api-key' (for apikey auth) AND label inference.llm-d.ai/ipp-managed: 'true'. Missing the label causes HTTP 500 at inference time.">
    <rect x="30" y="64" width="134" height="100" rx="6" fill="#fcebeb" stroke="#ee0000" stroke-width="1.6"/>
    <text x="97" y="88" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Secret</text>
    <text x="97" y="106" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#a60000">key: api-key</text>
    <text x="97" y="124" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="8.5" fill="#4d4d4f">ipp-managed: true</text>
    <text x="97" y="148" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9" fill="#a60000">Required label!</text>
  </g>

  <!-- Node 2: ExternalProvider -->
  <g class="arch-node" data-title="ExternalProvider (inference.opendatahub.io/v1alpha1)" data-sub="Defines endpoint FQDN + provider auth once" data-tip="Shared across multiple models so credentials are rotated in one place. Controller auto-reconciles Istio Service, ServiceEntry, and DestinationRule (TLS SIMPLE).">
    <rect x="190" y="64" width="146" height="100" rx="6" fill="#ffffff" stroke="#151515" stroke-width="1.5"/>
    <text x="263" y="88" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">ExternalProvider</text>
    <text x="263" y="106" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="8.5" fill="#4d4d4f">inference.opendatahub</text>
    <text x="263" y="124" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="8.5" fill="#0066cc">provider · endpoint</text>
    <text x="263" y="148" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9" fill="#2e6b24">Auto: Svc + SE + DR</text>
  </g>

  <!-- Node 3: ExternalModel -->
  <g class="arch-node" data-title="ExternalModel (inference.opendatahub.io/v1alpha1)" data-sub="Client model name -&gt; provider refs + apiFormat" data-tip="Maps client-facing model name (spec.modelName or metadata.name) to 1..64 externalProviderRefs with targetModel, apiFormat (openai-chat | messages | openai-responses), path, and weight. Auto-creates HTTPRoute.">
    <rect x="362" y="64" width="142" height="100" rx="6" fill="#edf7e9" stroke="#3e8635" stroke-width="1.6"/>
    <text x="433" y="88" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">ExternalModel</text>
    <text x="433" y="106" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="8.5" fill="#2e6b24">apiFormat · path</text>
    <text x="433" y="124" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="8.5" fill="#2e6b24">targetModel · weight</text>
    <text x="433" y="148" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9" fill="#4d4d4f">Auto: HTTPRoute</text>
  </g>

  <!-- Node 4: MaaSModelRef -->
  <g class="arch-node" data-title="MaaSModelRef (maas.opendatahub.io/v1alpha1)" data-sub="kind: ExternalModel (same namespace)" data-tip="Publishes the ExternalModel into the MaaS catalog and Dashboard governance views. Remains Pending (NoPairingFound) until referenced by BOTH a MaaSSubscription and a MaaSAuthPolicy.">
    <rect x="530" y="64" width="102" height="100" rx="6" fill="#e8f2fc" stroke="#0066cc" stroke-width="1.5"/>
    <text x="581" y="92" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11" font-weight="700" fill="#151515">MaaSModelRef</text>
    <text x="581" y="114" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="8.5" fill="#0066cc">kind:</text>
    <text x="581" y="128" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="8.5" fill="#0066cc">ExternalModel</text>
    <text x="581" y="148" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9" fill="#4d4d4f">Same NS</text>
  </g>

  <!-- Auto-created note strip -->
  <rect x="30" y="182" width="602" height="44" rx="5" fill="#f2f2f2" stroke="#d5d5d5"/>
  <text x="331" y="201" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#151515">RHOAI 3.5 Native API vs. Legacy API</text>
  <text x="331" y="217" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">Use inference.opendatahub.io/v1alpha1 (ExternalProvider + ExternalModel) · Avoid deprecated maas.opendatahub.io/v1alpha1 ExternalModel</text>

  <!-- Tenant Node 1: MaaSSubscription -->
  <g class="arch-node" data-title="MaaSSubscription (models-as-a-service)" data-sub="Per-user token quotas &amp; cost-center metadata" data-tip="Assigns external models to user groups with per-user tokenRateLimits (enforced on openai-chat). Remember: provider API key quota is shared across all users.">
    <rect x="680" y="58" width="206" height="72" rx="6" fill="#262626" stroke="#ee0000" stroke-width="1.5"/>
    <text x="783" y="82" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#ffffff">MaaSSubscription</text>
    <text x="783" y="100" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#f56e6e">tokenRateLimits · priority</text>
    <text x="783" y="116" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#d5d5d5">Owner groups + billing tags</text>
  </g>

  <!-- Tenant Node 2: MaaSAuthPolicy -->
  <g class="arch-node" data-title="MaaSAuthPolicy (models-as-a-service)" data-sub="Required pairing for MaaSModelRef Ready" data-tip="Authorizes groups/users to call the external model through the MaaS gateway. Both MaaSSubscription AND MaaSAuthPolicy are required to clear NoPairingFound.">
    <rect x="680" y="150" width="206" height="72" rx="6" fill="#262626" stroke="#f0561d" stroke-width="1.5"/>
    <text x="783" y="174" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#ffffff">MaaSAuthPolicy</text>
    <text x="783" y="192" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#f48157">subjects.groups -&gt; modelRefs</text>
    <text x="783" y="208" text-anchor="middle" font-family="Red Hat Text, sans-serif" font-size="9.5" fill="#d5d5d5">Unblocks Ready state</text>
  </g>
</svg>"""


# ---------------------------------------------------------------------------
# Code & YAML Blocks (Verified against live RHOAI 3.5.4 CRDs)
# ---------------------------------------------------------------------------

CMD_PREFLIGHT = """# 1. Verify native RHOAI 3.5 ExternalProvider & ExternalModel CRDs are established
oc get crd \\
  externalproviders.inference.opendatahub.io \\
  externalmodels.inference.opendatahub.io \\
  maasmodelrefs.maas.opendatahub.io

# 2. Verify MaaS Gateway is Programmed and default tenant is Active
oc get gateway maas-default-gateway -n openshift-ingress
oc get maastenantconfig -n models-as-a-service

# 3. Ensure model namespace exists and allows MaaS gateway access
oc get ns llm >/dev/null 2>&1 || oc new-project llm
oc label ns llm maas.opendatahub.io/gateway-access=true --overwrite

# 4. Enable GenAI Studio external custom endpoints in Dashboard UI
# Note: On upgraded 3.5->3.6 clusters, `externalModels: true` shows AI hub -> Models -> External models;
# on fresh 3.6 installs, omit `externalModels` if CEL rejects it and use `genAiStudioConfig.aiAssetCustomEndpoints`.
oc patch odhdashboardconfig odh-dashboard-config -n redhat-ods-applications \\
  --type=merge -p '{
    "spec": {
      "dashboardConfig": {
        "aiAssetCustomEndpoints": true,
        "modelAsService": true
      },
      "genAiStudioConfig": {
        "aiAssetCustomEndpoints": {
          "externalProviders": true
        }
      }
    }
  }'"""


YAML_OPENAI_SECRET_AND_PROVIDER = """# Option A — Import via OpenShift Console (+ Import YAML) or `oc apply -f`
# Replace REPLACE_OPENAI_API_KEY before applying (never commit real API keys!)
apiVersion: v1
kind: Secret
metadata:
  name: openai-api-key
  namespace: llm
  labels:
    # CRITICAL: Without this label, MaaS returns HTTP 500 "credentials not found"
    inference.llm-d.ai/ipp-managed: "true"
type: Opaque
stringData:
  api-key: REPLACE_OPENAI_API_KEY
---
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalProvider
metadata:
  name: openai-provider
  namespace: llm
spec:
  provider: openai
  endpoint: api.openai.com
  auth:
    type: apikey
    secretRef:
      name: openai-api-key"""


YAML_OPENAI_MODELS = """# 1) Standard OpenAI Chat Completions (translated — supports MaaS token quotas & NeMo Guardrails)
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalModel
metadata:
  name: gpt-4o
  namespace: llm
spec:
  externalProviderRefs:
    - ref:
        name: openai-provider
      targetModel: gpt-4o
      apiFormat: openai-chat
      path: /v1/chat/completions
      weight: 100
---
# 2) OpenAI Responses API Native Passthrough (Tech Preview — OpenAI Codex & Responses SDK)
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalModel
metadata:
  name: gpt-4o-responses
  namespace: llm
spec:
  modelName: gpt-4o-responses
  externalProviderRefs:
    - ref:
        name: openai-provider
      targetModel: gpt-4o
      apiFormat: openai-responses
      path: /v1/responses
      weight: 100"""


CMD_OPENAI_CLI = """# Create labeled OpenAI Secret (no secrets written to disk)
export OPENAI_UPSTREAM_KEY="sk-proj-REPLACE_ME"
oc create secret generic openai-api-key \\
  --from-literal=api-key="${OPENAI_UPSTREAM_KEY}" \\
  -n llm --dry-run=client -o yaml | oc apply -f -
oc label secret openai-api-key inference.llm-d.ai/ipp-managed=true -n llm --overwrite
unset OPENAI_UPSTREAM_KEY

# Apply ExternalProvider + both ExternalModels (Chat & Responses)
cat <<'EOF' | oc apply -f -
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalProvider
metadata:
  name: openai-provider
  namespace: llm
spec:
  provider: openai
  endpoint: api.openai.com
  auth:
    type: apikey
    secretRef:
      name: openai-api-key
---
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalModel
metadata:
  name: gpt-4o
  namespace: llm
spec:
  externalProviderRefs:
    - ref:
        name: openai-provider
      targetModel: gpt-4o
      apiFormat: openai-chat
      path: /v1/chat/completions
      weight: 100
---
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalModel
metadata:
  name: gpt-4o-responses
  namespace: llm
spec:
  externalProviderRefs:
    - ref:
        name: openai-provider
      targetModel: gpt-4o
      apiFormat: openai-responses
      path: /v1/responses
      weight: 100
EOF

oc get externalprovider,externalmodel -n llm"""


YAML_ANTHROPIC_ALL = """# Replace REPLACE_ANTHROPIC_API_KEY before applying (never commit real API keys!)
apiVersion: v1
kind: Secret
metadata:
  name: anthropic-api-key
  namespace: llm
  labels:
    # CRITICAL: Required for IPP credential lookup
    inference.llm-d.ai/ipp-managed: "true"
type: Opaque
stringData:
  api-key: REPLACE_ANTHROPIC_API_KEY
---
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalProvider
metadata:
  name: anthropic-provider
  namespace: llm
spec:
  provider: anthropic
  endpoint: api.anthropic.com
  auth:
    type: apikey
    secretRef:
      name: anthropic-api-key
---
# Single ExternalModel supports BOTH:
#   - POST /v1/messages          -> Native Passthrough (Claude Code, prompt caching, extended thinking)
#   - POST /v1/chat/completions  -> Auto-Translated (OpenAI SDK, GenAI Playground)
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalModel
metadata:
  name: claude-sonnet
  namespace: llm
spec:
  modelName: claude-sonnet
  externalProviderRefs:
    - ref:
        name: anthropic-provider
      targetModel: claude-sonnet-4-20250514
      apiFormat: messages
      path: /v1/messages
      weight: 100"""


CMD_ANTHROPIC_CLI = """# Create labeled Anthropic Secret
export ANTHROPIC_UPSTREAM_KEY="sk-ant-REPLACE_ME"
oc create secret generic anthropic-api-key \\
  --from-literal=api-key="${ANTHROPIC_UPSTREAM_KEY}" \\
  -n llm --dry-run=client -o yaml | oc apply -f -
oc label secret anthropic-api-key inference.llm-d.ai/ipp-managed=true -n llm --overwrite
unset ANTHROPIC_UPSTREAM_KEY

# Apply ExternalProvider + ExternalModel (enables cluster-wide x-api-key auth on gateway)
cat <<'EOF' | oc apply -f -
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalProvider
metadata:
  name: anthropic-provider
  namespace: llm
spec:
  provider: anthropic
  endpoint: api.anthropic.com
  auth:
    type: apikey
    secretRef:
      name: anthropic-api-key
---
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalModel
metadata:
  name: claude-sonnet
  namespace: llm
spec:
  externalProviderRefs:
    - ref:
        name: anthropic-provider
      targetModel: claude-sonnet-4-20250514
      apiFormat: messages
      path: /v1/messages
      weight: 100
EOF

oc get externalprovider anthropic-provider -n llm
oc get externalmodel claude-sonnet -n llm"""


YAML_GEMINI_AI_STUDIO = """# Option A (Recommended for PoC / Static Key) — Google Gemini Developer API (AI Studio)
# Uses Google's OpenAI-compatible Chat Completions endpoint at generativelanguage.googleapis.com
# with a static AI Studio API key (AIza...) — no hourly OAuth2 token rotation required.
apiVersion: v1
kind: Secret
metadata:
  name: gemini-api-key
  namespace: llm
  labels:
    # CRITICAL: Required for Praxis/IPP to inject the upstream API key
    inference.llm-d.ai/ipp-managed: "true"
type: Opaque
stringData:
  api-key: REPLACE_GEMINI_API_KEY
---
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalProvider
metadata:
  name: google-gemini-provider
  namespace: llm
spec:
  provider: openai
  endpoint: generativelanguage.googleapis.com
  auth:
    type: apikey
    secretRef:
      name: gemini-api-key
---
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalModel
metadata:
  name: gemini-2-5-flash
  namespace: llm
spec:
  modelName: gemini-2-5-flash
  externalProviderRefs:
    - ref:
        name: google-gemini-provider
      targetModel: gemini-2.5-flash
      apiFormat: openai-chat
      path: /v1beta/openai/chat/completions
      weight: 100
---
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalModel
metadata:
  name: gemini-2-5-pro
  namespace: llm
spec:
  modelName: gemini-2-5-pro
  externalProviderRefs:
    - ref:
        name: google-gemini-provider
      targetModel: gemini-2.5-pro
      apiFormat: openai-chat
      path: /v1beta/openai/chat/completions
      weight: 100"""


YAML_GEMINI_VERTEX = """# Option B (Enterprise GCP) — Google Vertex AI Gemini (`provider: vertex-openai`)
# Official RHOAI 3.6 Vertex AI OpenAI-compatible endpoint:
#   - targetModel MUST use publisher/model format: `google/gemini-2.5-flash` (NOT `gemini-2.5-flash`)
#   - In RHOAI 3.6.0, ai-gateway-controller accepts `auth.type: apikey` (sends Authorization: Bearer).
#     Generate the OAuth2 access token with `gcloud auth print-access-token` and refresh hourly via CronJob.
apiVersion: v1
kind: Secret
metadata:
  name: vertex-access-token
  namespace: llm
  labels:
    inference.llm-d.ai/ipp-managed: "true"
type: Opaque
stringData:
  api-key: REPLACE_GCLOUD_OAUTH2_ACCESS_TOKEN
---
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalProvider
metadata:
  name: vertex-gemini-provider
  namespace: llm
spec:
  provider: vertex-openai
  endpoint: us-central1-aiplatform.googleapis.com
  auth:
    type: apikey
    secretRef:
      name: vertex-access-token
  config:
    project: REPLACE_GCP_PROJECT_ID
    location: us-central1
---
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalModel
metadata:
  name: vertex-gemini-2-5-flash
  namespace: llm
spec:
  modelName: vertex-gemini-2-5-flash
  externalProviderRefs:
    - ref:
        name: vertex-gemini-provider
      targetModel: google/gemini-2.5-flash
      apiFormat: openai-chat
      path: /v1/projects/{project}/locations/{location}/endpoints/openapi/chat/completions
      weight: 100"""


CMD_GEMINI_CLI = """# 1. Create labeled Gemini API Key Secret (from Google AI Studio: https://aistudio.google.com/apikey)
export GEMINI_UPSTREAM_KEY="AIza-REPLACE_ME"
oc create secret generic gemini-api-key \\
  --from-literal=api-key="${GEMINI_UPSTREAM_KEY}" \\
  -n llm --dry-run=client -o yaml | oc apply -f -
oc label secret gemini-api-key inference.llm-d.ai/ipp-managed=true -n llm --overwrite
unset GEMINI_UPSTREAM_KEY

# 2. Apply Google Gemini ExternalProvider, ExternalModels & MaaSModelRefs
oc apply -f gitops/submodules/08-external-models/google-gemini.yaml

# 3. Verify Ready status
oc get externalprovider google-gemini-provider -n llm
oc get externalmodel gemini-2-5-flash gemini-2-5-pro -n llm
oc get maasmodelref gemini-2-5-flash gemini-2-5-pro -n llm

# (For Option B — Vertex AI token refresh every 45 min:)
# oc create secret generic vertex-access-token --from-literal=api-key="$(gcloud auth print-access-token)" \\
#   -n llm --dry-run=client -o yaml | oc apply -f -
# oc label secret vertex-access-token inference.llm-d.ai/ipp-managed=true -n llm --overwrite"""


YAML_ENTERPRISE_MULTI = """# Optional Pattern A — Azure OpenAI (api-key header + templated deployment path)
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalProvider
metadata:
  name: azure-openai-provider
  namespace: llm
spec:
  provider: azure
  endpoint: my-resource.openai.azure.com
  auth:
    type: apikey
    secretRef:
      name: azure-openai-api-key
  config:
    deployment: gpt-4o-prod
    apiVersion: "2024-10-21"
---
# Optional Pattern B — Google Vertex AI Claude (OAuth2 service account JSON + native messages)
# Gateway injects anthropic_version and strips unsupported Anthropic beta headers/fields
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalProvider
metadata:
  name: vertex-claude-provider
  namespace: llm
spec:
  provider: vertex
  endpoint: us-central1-aiplatform.googleapis.com
  auth:
    type: oauth2
    secretRef:
      name: gcp-vertex-sa-json
  config:
    project: my-gcp-project-id
    location: us-central1
    anthropicVersion: vertex-2023-10-16
---
# Optional Pattern C — AWS Bedrock (SigV4 signing)
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalProvider
metadata:
  name: bedrock-provider
  namespace: llm
spec:
  provider: bedrock
  endpoint: bedrock-runtime.us-east-1.amazonaws.com
  auth:
    type: sigv4
    secretRef:
      name: aws-bedrock-creds
---
# Optional Pattern D — Weighted Multi-Provider Routing (80% Anthropic direct / 20% Vertex AI)
# Set weight: 0 to drain a provider cleanly without deleting the ExternalProvider
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalModel
metadata:
  name: claude-sonnet-ha
  namespace: llm
spec:
  externalProviderRefs:
    - ref:
        name: anthropic-provider
      targetModel: claude-sonnet-4-20250514
      apiFormat: messages
      path: /v1/messages
      weight: 80
    - ref:
        name: vertex-claude-provider
      targetModel: claude-sonnet-4@20250514
      apiFormat: messages
      path: /v1/projects/{project}/locations/{location}/publishers/anthropic/models/claude-sonnet-4@20250514:rawPredict
      weight: 20"""


YAML_INTERNAL_HTTP = """# Optional Pattern E — Internal / Self-Hosted Endpoint without TLS (trusted network only!)
apiVersion: inference.opendatahub.io/v1alpha1
kind: ExternalModel
metadata:
  name: internal-vllm
  namespace: llm
  annotations:
    maas.opendatahub.io/tls: "false"
    maas.opendatahub.io/port: "8000"
spec:
  externalProviderRefs:
    - ref:
        name: internal-vllm-provider
      targetModel: my-internal-model
      apiFormat: openai-chat
      path: /v1/chat/completions
      weight: 100"""


YAML_GOVERNANCE = """# 1) Publish ExternalModels into MaaS (MUST be in same namespace as ExternalModel: llm)
apiVersion: maas.opendatahub.io/v1alpha1
kind: MaaSModelRef
metadata:
  name: gpt-4o
  namespace: llm
  annotations:
    openshift.io/display-name: OpenAI GPT-4o (External)
    opendatahub.io/genai-use-case: chat
spec:
  modelRef:
    kind: ExternalModel
    name: gpt-4o
---
apiVersion: maas.opendatahub.io/v1alpha1
kind: MaaSModelRef
metadata:
  name: gpt-4o-responses
  namespace: llm
  annotations:
    openshift.io/display-name: OpenAI GPT-4o Responses (Passthrough)
    opendatahub.io/genai-use-case: agents
spec:
  modelRef:
    kind: ExternalModel
    name: gpt-4o-responses
---
apiVersion: maas.opendatahub.io/v1alpha1
kind: MaaSModelRef
metadata:
  name: claude-sonnet
  namespace: llm
  annotations:
    openshift.io/display-name: Anthropic Claude Sonnet (External)
    opendatahub.io/genai-use-case: chat,coding
spec:
  modelRef:
    kind: ExternalModel
    name: claude-sonnet
---
# 2) MaaSSubscription (tenant namespace: models-as-a-service)
# Token rate limits apply per-user on openai-chat; provider key quota applies across all users
apiVersion: maas.opendatahub.io/v1alpha1
kind: MaaSSubscription
metadata:
  name: external-models-tier
  namespace: models-as-a-service
  annotations:
    openshift.io/display-name: External Models PoC Tier (OpenAI & Claude)
spec:
  owner:
    groups:
      - name: system:authenticated
  priority: 20
  tokenMetadata:
    organizationId: poc-demo
    costCenter: cc-external-llms
  modelRefs:
    - name: gpt-4o
      namespace: llm
      tokenRateLimits:
        - limit: 20000
          window: 1h
    - name: gpt-4o-responses
      namespace: llm
      tokenRateLimits:
        - limit: 20000
          window: 1h
    - name: claude-sonnet
      namespace: llm
      tokenRateLimits:
        - limit: 20000
          window: 1h
    - name: gemini-2-5-flash
      namespace: llm
      tokenRateLimits:
        - limit: 20000
          window: 1h
    - name: gemini-2-5-pro
      namespace: llm
      tokenRateLimits:
        - limit: 20000
          window: 1h
---
# 3) MaaSAuthPolicy (REQUIRED pairing with MaaSSubscription so MaaSModelRef reaches Ready)
apiVersion: maas.opendatahub.io/v1alpha1
kind: MaaSAuthPolicy
metadata:
  name: external-models-access
  namespace: models-as-a-service
  annotations:
    openshift.io/display-name: External Models Access Policy
spec:
  meteringMetadata:
    organizationId: poc-demo
    costCenter: cc-external-llms
  subjects:
    groups:
      - name: system:authenticated
  modelRefs:
    - name: gpt-4o
      namespace: llm
    - name: gpt-4o-responses
      namespace: llm
    - name: claude-sonnet
      namespace: llm
    - name: gemini-2-5-flash
      namespace: llm
    - name: gemini-2-5-pro
      namespace: llm"""


CMD_VERIFY_OBJECTS = """# Verify providers, models, MaaSModelRefs, and auto-created Istio egress resources
oc get externalprovider,externalmodel,maasmodelref -n llm
oc get service,httproute,serviceentry,destinationrule -n llm
oc get maassubscription external-models-tier -n models-as-a-service
oc get maasauthpolicy external-models-access -n models-as-a-service"""


CMD_VERIFY_CURL = """# Resolve MaaS Gateway URL and set your MaaS API key (created in Dashboard -> Gen AI studio -> AI asset endpoints)
export MAAS_HOST=$(oc get gateway maas-default-gateway -n openshift-ingress -o jsonpath='{.spec.listeners[0].hostname}')
export MAAS_API_KEY="sk-maas-REPLACE_WITH_YOUR_MAAS_KEY"

# 1. OpenAI Chat Completions (translated + MaaS token rate-limited)
curl -fsS -X POST "https://${MAAS_HOST}/llm/gpt-4o/v1/chat/completions" \\
  -H "Authorization: Bearer ${MAAS_API_KEY}" \\
  -H "Content-Type: application/json" \\
  -d '{
    "model": "gpt-4o",
    "max_tokens": 64,
    "messages": [{"role": "user", "content": "Say hello from OpenAI via RHOAI MaaS."}]
  }' | jq '{model, content: .choices[0].message.content, usage}'

# 2. OpenAI Responses API (Native Passthrough — single-URL body-based routing)
curl -fsS -X POST "https://${MAAS_HOST}/v1/responses" \\
  -H "Authorization: Bearer ${MAAS_API_KEY}" \\
  -H "Content-Type: application/json" \\
  -d '{
    "model": "gpt-4o-responses",
    "input": "Respond in 5 words via OpenAI Responses passthrough."
  }' | jq '{id, model, status}'

# 3. Anthropic Claude — Native Messages Passthrough (x-api-key, preserves prompt caching & extended thinking)
curl -fsS -X POST "https://${MAAS_HOST}/v1/messages" \\
  -H "x-api-key: ${MAAS_API_KEY}" \\
  -H "anthropic-version: 2023-06-01" \\
  -H "Content-Type: application/json" \\
  -d '{
    "model": "claude-sonnet",
    "max_tokens": 100,
    "messages": [{"role": "user", "content": "Say hello from Claude via native passthrough."}]
  }' | jq '{id, model, text: .content[0].text, usage}'

# 4. Anthropic Claude — Auto-Translated from OpenAI Chat format (OpenAI SDK -> Claude)
curl -fsS -X POST "https://${MAAS_HOST}/llm/claude-sonnet/v1/chat/completions" \\
  -H "Authorization: Bearer ${MAAS_API_KEY}" \\
  -H "Content-Type: application/json" \\
  -d '{
    "model": "claude-sonnet",
    "max_tokens": 100,
    "messages": [{"role": "user", "content": "Say hello from Claude via OpenAI translation."}]
  }' | jq '{model, content: .choices[0].message.content}'

# 5. Google Gemini 2.5 Flash — Unified MaaS OpenAI Chat Completions (AI Studio or Vertex AI)
curl -fsS -X POST "https://${MAAS_HOST}/v1/chat/completions" \\
  -H "Authorization: Bearer ${MAAS_API_KEY}" \\
  -H "Content-Type: application/json" \\
  -d '{
    "model": "gemini-2-5-flash",
    "max_tokens": 100,
    "messages": [{"role": "user", "content": "Say hello from Google Gemini via RHOAI 3.6 MaaS."}]
  }' | jq '{model, content: .choices[0].message.content, usage}'

# 6. Negative check: missing MaaS API key MUST return HTTP 401 Unauthorized
curl -s -o /dev/null -w "Unauthenticated HTTP status: %{http_code}\\n" \\
  -X POST "https://${MAAS_HOST}/v1/messages" \\
  -H "Content-Type: application/json" \\
  -d '{"model":"claude-sonnet","max_tokens":10,"messages":[{"role":"user","content":"hi"}]}'"""


CMD_CODING_TOOLS = """# --- A. Claude Code (Single-URL Anthropic Messages Passthrough) ---
export ANTHROPIC_BASE_URL="https://${MAAS_HOST}"
export ANTHROPIC_API_KEY="${MAAS_API_KEY}"
export ANTHROPIC_MODEL="claude-sonnet"
# Launch Claude Code; switching model names routes automatically via JSON body `model`
# claude

# --- B. OpenAI Codex / OpenAI Python SDK (Single-URL Routing) ---
export OPENAI_BASE_URL="https://${MAAS_HOST}/v1"
export OPENAI_API_KEY="${MAAS_API_KEY}"

python3 - <<'PY'
import os
from openai import OpenAI

client = OpenAI(base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"])

# OpenAI Chat Completions (works for both gpt-4o and auto-translated claude-sonnet)
for model_name in ("gpt-4o", "claude-sonnet"):
    r = client.chat.completions.create(
        model=model_name,
        max_tokens=40,
        messages=[{"role": "user", "content": "Name your model family in 4 words."}],
    )
    print(model_name, "->", r.choices[0].message.content)
PY"""


CMD_CLEANUP = """# Optional rollback: remove external models, providers, governance, and Secrets
oc delete maasauthpolicy external-models-access -n models-as-a-service --ignore-not-found
oc delete maassubscription external-models-tier -n models-as-a-service --ignore-not-found
oc delete maasmodelref gpt-4o gpt-4o-responses claude-sonnet gemini-2-5-flash gemini-2-5-pro -n llm --ignore-not-found
oc delete externalmodel gpt-4o gpt-4o-responses claude-sonnet gemini-2-5-flash gemini-2-5-pro -n llm --ignore-not-found
oc delete externalprovider openai-provider anthropic-provider google-gemini-provider -n llm --ignore-not-found
oc delete secret openai-api-key anthropic-api-key gemini-api-key -n llm --ignore-not-found"""


# ---------------------------------------------------------------------------
# Reference Tables (auto-folded into collapsed drawers by poc_theme)
# ---------------------------------------------------------------------------
FORMAT_MATRIX_HTML = """<h3>Supported API Formats, Passthrough &amp; Auth Headers (RHOAI 3.5)</h3>
<div class="tw">
<table>
  <thead>
    <tr>
      <th>Client Request Path</th>
      <th>ExternalModel <code>apiFormat</code></th>
      <th>Gateway Mode</th>
      <th>Client Auth Header</th>
      <th>Upstream Provider Header</th>
      <th>MaaS Token Quota &amp; Notes</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>/v1/chat/completions</code></td>
      <td><code>openai-chat</code></td>
      <td>Translation (path + body)</td>
      <td><code>Authorization: Bearer</code></td>
      <td>OpenAI: <code>Bearer</code> · Azure: <code>api-key</code></td>
      <td><strong>Metered</strong> (<code>usage.total_tokens</code>) · Supports NeMo Guardrails &amp; Playground</td>
    </tr>
    <tr>
      <td><code>/v1/chat/completions</code></td>
      <td><code>messages</code></td>
      <td>Translation (OpenAI → Claude)</td>
      <td><code>Authorization: Bearer</code></td>
      <td>Anthropic: <code>x-api-key</code></td>
      <td>Streaming buffered during cross-format translation; works with OpenAI SDK</td>
    </tr>
    <tr>
      <td><code>/v1/messages</code></td>
      <td><code>messages</code></td>
      <td><strong>Native Passthrough (TP)</strong></td>
      <td><code>x-api-key</code></td>
      <td>Anthropic: <code>x-api-key</code></td>
      <td>Preserves prompt caching, extended thinking, beta flags &amp; streaming · Provider-level quota only</td>
    </tr>
    <tr>
      <td><code>/v1/responses</code></td>
      <td><code>openai-responses</code></td>
      <td><strong>Native Passthrough (TP)</strong></td>
      <td><code>Authorization: Bearer</code></td>
      <td>OpenAI: <code>Bearer</code></td>
      <td>Preserves Responses API payloads &amp; streaming · Provider-level quota only</td>
    </tr>
    <tr>
      <td><code>/v1/chat/completions</code></td>
      <td><code>openai-chat</code> (Gemini)</td>
      <td>Direct OpenAI-compat / Vertex rewrite</td>
      <td><code>Authorization: Bearer</code></td>
      <td>AI Studio: <code>Bearer</code> (API key) · Vertex: <code>Bearer</code> (OAuth2)</td>
      <td><strong>Metered</strong> · AI Studio path <code>/v1beta/openai/chat/completions</code>; Vertex <code>targetModel</code> must be <code>google/gemini-*</code></td>
    </tr>
    <tr>
      <td><code>/v1/messages</code></td>
      <td><code>messages</code> (Vertex) / <code>vertex-messages</code></td>
      <td>Minimal Translation (Vertex)</td>
      <td><code>x-api-key</code></td>
      <td>Vertex: <code>Bearer</code> (OAuth2)</td>
      <td>Injects <code>anthropic_version</code>; strips <code>anthropic-beta</code> &amp; unsupported fields</td>
    </tr>
  </tbody>
</table>
</div>"""


TROUBLESHOOT_HTML = """<div class="tbar">
  <input id="tSearch" type="search" placeholder="Filter issues (e.g. 500, ipp-managed, 401, x-api-key, NoPairingFound, max_tokens, proxy)...">
  <button class="tpill on" data-tcat="all">All (8)</button>
  <button class="tpill" data-tcat="auth">Auth &amp; Secrets</button>
  <button class="tpill" data-tcat="routing">Routing &amp; API</button>
  <button class="tpill" data-tcat="gov">Governance &amp; Quotas</button>
</div>
<div class="tw">
<table id="tTable">
  <thead>
    <tr><th>Symptom / Error</th><th>Root Cause</th><th>Verified Fix</th></tr>
  </thead>
  <tbody>
    <tr data-cat="auth">
      <td><code>HTTP 500 Internal — authType 'apikey' credentials not found</code></td>
      <td>Credential <code>Secret</code> is missing the required label <code>inference.llm-d.ai/ipp-managed: "true"</code> or wrong data key (must be <code>api-key</code>).</td>
      <td>Run <code>oc label secret &lt;name&gt; inference.llm-d.ai/ipp-managed=true -n llm --overwrite</code> and verify key <code>api-key</code> exists in the same namespace as <code>ExternalProvider</code>.</td>
    </tr>
    <tr data-cat="routing">
      <td>CRD validation error or missing <code>externalProviderRefs</code> field</td>
      <td>Manifest used deprecated <code>maas.opendatahub.io/v1alpha1</code> instead of native RHOAI 3.5 <code>inference.opendatahub.io/v1alpha1</code>.</td>
      <td>Switch <code>apiVersion</code> to <code>inference.opendatahub.io/v1alpha1</code> for both <code>ExternalProvider</code> and <code>ExternalModel</code>.</td>
    </tr>
    <tr data-cat="gov">
      <td><code>MaaSModelRef</code> stuck in <code>Pending</code> (<code>NoPairingFound</code>)</td>
      <td><code>MaaSModelRef</code> requires <strong>both</strong> a matching <code>MaaSSubscription</code> and a <code>MaaSAuthPolicy</code> in <code>models-as-a-service</code>.</td>
      <td>Apply both <code>MaaSSubscription</code> and <code>MaaSAuthPolicy</code> referencing <code>{name, namespace: llm}</code>, then re-check <code>oc get maasmodelref -n llm</code>.</td>
    </tr>
    <tr data-cat="auth">
      <td>Anthropic SDK / Claude Code receives <code>401 Unauthorized</code> on <code>x-api-key</code></td>
      <td>Gateway enables <code>x-api-key</code> auth cluster-wide only while at least one <code>ExternalModel</code> with <code>apiFormat: messages</code> exists.</td>
      <td>Ensure at least one <code>ExternalModel</code> with <code>apiFormat: messages</code> is <code>Ready</code>, and verify user sends their <strong>MaaS API key</strong> (not the upstream Anthropic key).</td>
    </tr>
    <tr data-cat="routing">
      <td>OpenAI <code>o1</code> / <code>o3</code> / <code>gpt-5</code> returns <code>400 unsupported_parameter: max_tokens</code></td>
      <td>Newer OpenAI reasoning models reject <code>max_tokens</code> and require <code>max_completion_tokens</code>; unknown request path suffixes also return <code>400</code>.</td>
      <td>Replace <code>max_tokens</code> with <code>max_completion_tokens</code> in client requests and use <code>/v1/chat/completions</code>, <code>/v1/responses</code>, or <code>/v1/messages</code>.</td>
    </tr>
    <tr data-cat="gov">
      <td>MaaS subscription token rate limits not triggering on Claude <code>/v1/messages</code> or <code>/v1/responses</code></td>
      <td>RHOAI 3.5 token metering reads OpenAI Chat <code>usage.total_tokens</code>; passthrough formats (<code>messages</code>, <code>openai-responses</code>) are not metered at the MaaS subscription tier.</td>
      <td>Enforce provider-side spend/RPM/TPM caps on the upstream API key, or route clients via <code>apiFormat: openai-chat</code> when per-user MaaS token quotas are mandatory.</td>
    </tr>
    <tr data-cat="routing">
      <td>Streaming appears buffered or NeMo Guardrails skips response checks</td>
      <td>Cross-format translation (OpenAI → Anthropic) buffers responses; NeMo Guardrails inspects OpenAI <code>choices[]</code> only (absent in Anthropic/Responses formats).</td>
      <td>Use native passthrough (<code>/v1/messages</code>) for incremental streaming; use <code>openai-chat</code> when NeMo Guardrails response inspection is required.</td>
    </tr>
    <tr data-cat="routing">
      <td>Timeouts behind corporate proxy, payloads &gt;16 KB truncated, or non-default tenant routing</td>
      <td><code>ExternalProvider</code> has no native <code>HTTPS_PROXY</code> field; &gt;16 KB truncation requires Service Mesh 3.3.1+. On <strong>RHOAI 3.5</strong>, external models are default-tenant only; on <strong>RHOAI 3.6 (TP)</strong>, non-default tenants require <code>ExternalModel.spec.gatewayRefs</code> + <code>MaaSModelRef.spec.tenantRef</code>.</td>
      <td>Allow direct TLS egress (or Istio egress gateway) to provider FQDNs, confirm OpenShift Service Mesh ≥ 3.3.1, and set <code>gatewayRefs</code> + <code>tenantRef</code> on 3.6 non-default tenants.</td>
    </tr>
    <tr data-cat="auth">
      <td><strong>RHOAI 3.6.0:</strong> <code>ExternalProvider</code> with GCP <code>oauth2</code> or AWS <code>sigv4</code> fails reconciliation</td>
      <td>In RHOAI 3.6.0, <code>ai-gateway-controller</code> accepts only <code>apikey</code> and <code>bearer_token</code> credential types even though the CRD schema allows <code>oauth2</code>/<code>sigv4</code>.</td>
      <td>Use AWS Bedrock Mantle (<code>bedrock-openai</code>) with <code>auth.type: apikey</code>, or remain on RHOAI 3.5 if GCP <code>oauth2</code> / AWS <code>sigv4</code> is required.</td>
    </tr>
    <tr data-cat="gov">
      <td><strong>RHOAI 3.6.0:</strong> All <code>ExternalModel</code> requests fail with <code>401</code> (OpenAI) or <code>403</code> (Anthropic) when <code>AIGuardrail</code> is attached</td>
      <td>Known 3.6.0 issue: attaching any <code>AIGuardrail</code> to <code>AITenant</code>, <code>MaaSTenantConfig</code>, or <code>MaaSSubscription</code> breaks <code>ExternalModel</code> auth/translation (internal <code>LLMInferenceService</code> unaffected).</td>
      <td>Do <strong>not</strong> attach <code>AIGuardrail</code> to a MaaS tenant that also serves <code>ExternalModel</code> resources on 3.6.0. Also ensure RHCL ≥ <code>1.5.1</code> to avoid 45–50s stream cutoffs.</td>
    </tr>
  </tbody>
</table>
</div>"""


def build_sections() -> str:
    parts: list[str] = []

    # Architecture
    parts.append(
        '<section id="arch">'
        + sec_head("__ICO_STD_ORCHESTRATION__", "Architecture", "Multi-Provider Governance, Translation &amp; Native Passthrough")
        + '<p class="lede">Expose OpenAI, Anthropic Claude, and enterprise cloud LLMs through the same MaaS Gateway (<strong>GA in RHOAI 3.6</strong>) using native <code>ExternalProvider</code> and <code>ExternalModel</code> CRDs.</p>'
        + pt.arch_diagram(
            "Diagram 01 · External Model Two-Tier Auth, Translation vs. Native Passthrough",
            SVG_EXT_ARCH,
            "Click or hover any component",
            "Two-Tier Auth · Format Detection · Istio TLS Egress",
            "Users send a MaaS API key; the gateway enforces subscriptions, translates or passes through native payloads, and injects upstream provider credentials from labeled Secrets.",
        )
        + pt.arch_diagram(
            "Diagram 02 · Native RHOAI 3.5 CRD Chain (inference.opendatahub.io/v1alpha1)",
            SVG_EXT_CRDS,
            "Co-location & Governance Pairing",
            "Secret (ipp-managed=true) -> ExternalProvider -> ExternalModel -> MaaSModelRef",
            "Keep Secret, ExternalProvider, ExternalModel, and MaaSModelRef in the same model namespace (llm); pair with MaaSSubscription + MaaSAuthPolicy in models-as-a-service.",
        )
        + FORMAT_MATRIX_HTML
        + pt.fold_note(
            "What's New in RHOAI 3.6 GA for External Models &amp; MaaS",
            (
                "<ul>"
                "<li><strong>External Model Egress is GA in RHOAI 3.6:</strong> Unified governance, subscription quotas, and Loki showback across OpenAI, Anthropic, and cloud providers — powered automatically by <strong>Praxis ExtProc</strong> (replacing legacy IPP in 3.6).</li>"
                "<li><strong>Dashboard CRUD Management (TP in 3.6):</strong> Create, edit, and delete <code>ExternalProvider</code> and <code>ExternalModel</code> registrations directly in the OpenShift AI Dashboard without CLI YAML.</li>"
                "<li><strong>Non-Default Tenant External Models (TP in 3.6):</strong> Set <code>ExternalModel.spec.gatewayRefs</code> and <code>MaaSModelRef.spec.tenantRef</code> to serve external models on isolated tenants (on RHOAI 3.5, default tenant only).</li>"
                "<li><strong>New MaaS 3.6 Capabilities:</strong> <strong>Loki-based showback (GA)</strong> replaces Prometheus metrics dashboard; <strong>MaaS Guardrails (GA)</strong> via <code>AIGuardrail</code> (see Module 04); <strong>MaaS Portal (TP)</strong> standalone SSO UI (<code>dashboard.maasPortal</code>); <strong>Embedding models (TP)</strong> via <code>MaaSModelRef.spec.modelRef.endpointType</code>; <strong>Inference Priority (TP)</strong> via <code>MaaSSubscription.spec.inferencePriority</code>; <strong>Bulk API Key Revocation</strong>; and <strong>Multi-Cluster Model Access (TP)</strong>.</li>"
                "<li><strong>RHOAI 3.6.0 Important Caveats:</strong> Upgrade RHCL to <strong><code>1.5.1+</code></strong> (fixes 45–50s drain cutoff); do not attach <code>AIGuardrail</code> on tenants serving <code>ExternalModel</code> in 3.6.0; GCP <code>oauth2</code> &amp; AWS <code>sigv4</code> ExternalProviders fail reconciliation in 3.6.0 (use <code>apikey</code> / Bedrock Mantle <code>bedrock-openai</code>).</li>"
                "</ul>"
            ),
            kind="info",
            hint="RHOAI 3.6 GA & MaaS updates",
        )
        + '</section>'
    )

    # Phase 1: Foundation & OpenAI
    parts.append(phase_band("Phase 1 · Pre-Flight &amp; OpenAI", "Verify CRDs, Enable Dashboard Tab &amp; Expose OpenAI", "~10 min"))

    parts.append(
        '<section id="step1" data-step="s1">'
        + sec_head("__ICO_STD_CHECKLIST__", "Step 01 · Pre-Flight &amp; UI", "Verify Native CRDs &amp; Enable Dashboard External Models Tab", "s1")
        + '<p class="lede">Confirm <code>inference.opendatahub.io/v1alpha1</code> CRDs, label namespace <code>llm</code>, and enable <code>externalModels: true</code> in <code>OdhDashboardConfig</code>.</p>'
        + pt.fold_code("Pre-flight checks &amp; Dashboard UI enablement (oc CLI)", CMD_PREFLIGHT, "Bash / oc")
        + '</section>'
    )

    parts.append(
        '<section id="step2" data-step="s2">'
        + sec_head("__ICO_RH_AI__", "Step 02 · OpenAI", "Expose OpenAI (GPT-4o Chat &amp; OpenAI Responses Passthrough)", "s2")
        + '<p class="lede">Create the <code>ipp-managed</code> Secret, shared <code>openai-provider</code>, and <code>ExternalModel</code> CRs for both translated Chat Completions and native Responses passthrough.</p>'
        + pt.fold_code("OpenAI Secret &amp; ExternalProvider YAML (+ Import YAML)", YAML_OPENAI_SECRET_AND_PROVIDER, "YAML")
        + pt.fold_code("OpenAI ExternalModel YAML (gpt-4o Chat + gpt-4o-responses Passthrough)", YAML_OPENAI_MODELS, "YAML")
        + pt.fold_code("Apply OpenAI Secret, Provider &amp; Models via oc CLI", CMD_OPENAI_CLI, "Bash / oc")
        + pt.fold_note(
            "OpenAI Reasoning Models (o1 / o3 / gpt-5)",
            (
                "<p>To expose <code>o3</code> or <code>gpt-5</code>, duplicate the <code>ExternalModel</code> with the desired <code>targetModel</code>. "
                "Clients calling reasoning models must pass <code>max_completion_tokens</code> instead of <code>max_tokens</code> (which returns <code>400 unsupported_parameter</code>). "
                "<code>usage.total_tokens</code> includes reasoning tokens for MaaS quota accounting.</p>"
            ),
            kind="warn",
            hint="Reasoning model note",
        )
        + '</section>'
    )

    # Phase 2: Anthropic Claude & Enterprise Clouds
    parts.append(phase_band("Phase 2 · Anthropic Claude &amp; Multi-Cloud", "Native Passthrough, Auto-Translation &amp; Weighted Routing", "~10 min"))

    parts.append(
        '<section id="step3" data-step="s3">'
        + sec_head("__ICO_RH_CONNECTIVITY_LINK__", "Step 03 · Anthropic Claude", "Expose Claude Sonnet (Native Passthrough + OpenAI Translation)", "s3")
        + '<p class="lede">Create <code>anthropic-provider</code> and <code>ExternalModel/claude-sonnet</code> with <code>apiFormat: messages</code> to serve both Claude Code (<code>/v1/messages</code>) and OpenAI SDKs (<code>/v1/chat/completions</code>).</p>'
        + pt.fold_code("Anthropic Secret, ExternalProvider &amp; ExternalModel YAML (+ Import YAML)", YAML_ANTHROPIC_ALL, "YAML")
        + pt.fold_code("Apply Anthropic Claude Secret, Provider &amp; Model via oc CLI", CMD_ANTHROPIC_CLI, "Bash / oc")
        + pt.fold_note(
            "Cluster-Wide x-api-key Activation &amp; Dual-Mode Behavior",
            (
                "<ul>"
                "<li><strong>Dual-Mode on One CR:</strong> Clients calling <code>/v1/messages</code> with <code>x-api-key</code> get <strong>native passthrough</strong> (prompt caching, extended thinking, beta flags, incremental streaming). Clients calling <code>/v1/chat/completions</code> with <code>Bearer</code> get automatic OpenAI → Anthropic translation.</li>"
                "<li><strong>Cluster-Wide Header Switch:</strong> Creating any <code>ExternalModel</code> with <code>apiFormat: messages</code> enables <code>x-api-key</code> auth on the MaaS gateway cluster-wide; deleting the last one disables it again.</li>"
                "</ul>"
            ),
            kind="info",
            hint="Passthrough behavior",
        )
        + '</section>'
    )

    parts.append(
        '<section id="step3b" data-step="s3b">'
        + sec_head("__ICO_RH_AI__", "Step 03B · Google Gemini", "Expose Google Gemini (AI Studio API Key or Vertex AI)", "s3b")
        + '<p class="lede">Expose <strong>Gemini 2.5 Flash / Pro</strong> through the MaaS Gateway using either Google AI Studio&apos;s OpenAI-compatible endpoint (static API key, recommended for PoCs) or enterprise <strong>Google Vertex AI</strong> (<code>provider: vertex-openai</code>).</p>'
        + pt.fold_note(
            "AI Studio vs. Google Vertex AI in RHOAI 3.6.0 (Choose Your Pattern)",
            (
                "<div class=\"tw\"><table>"
                "<thead><tr><th>Field</th><th>Option A: Gemini Developer API (AI Studio)</th><th>Option B: Google Vertex AI (Enterprise GCP)</th></tr></thead>"
                "<tbody>"
                "<tr><td><code>spec.provider</code></td><td><code>openai</code></td><td><code>vertex-openai</code></td></tr>"
                "<tr><td><code>spec.endpoint</code></td><td><code>generativelanguage.googleapis.com</code></td><td><code>&lt;region&gt;-aiplatform.googleapis.com</code></td></tr>"
                "<tr><td><code>path</code></td><td><code>/v1beta/openai/chat/completions</code></td><td><code>/v1/projects/{project}/locations/{location}/endpoints/openapi/chat/completions</code></td></tr>"
                "<tr><td><code>targetModel</code></td><td><code>gemini-2.5-flash</code>, <code>gemini-2.5-pro</code></td><td><strong><code>google/gemini-2.5-flash</code></strong> (<code>publisher/model</code> required!)</td></tr>"
                "<tr><td><code>spec.auth</code></td><td><code>apikey</code> — static AI Studio key (<code>AIza...</code>), never expires hourly</td><td><code>apikey</code> — OAuth2 token from <code>gcloud auth print-access-token</code> (refresh hourly via CronJob in 3.6.0)</td></tr>"
                "</tbody></table></div>"
            ),
            kind="info",
            hint="Gemini AI Studio vs. Vertex AI",
        )
        + pt.fold_code("Option A · Google Gemini AI Studio YAML (Secret + ExternalProvider + ExternalModel)", YAML_GEMINI_AI_STUDIO, "YAML")
        + pt.fold_code("Option B · Google Vertex AI Gemini YAML (vertex-openai + publisher/model)", YAML_GEMINI_VERTEX, "YAML")
        + pt.fold_code("Apply Google Gemini Secret, Provider &amp; Models via oc CLI", CMD_GEMINI_CLI, "Bash / oc")
        + '</section>'
    )

    parts.append(
        '<section id="step4" data-step="s4">'
        + sec_head("__ICO_STD_CLUSTER__", "Step 04 · Enterprise Clouds (Optional)", "Azure OpenAI, Vertex AI Claude, AWS Bedrock &amp; Weighted Routing", "s4")
        + '<p class="lede">Optionally connect enterprise cloud endpoints (<code>azure</code>, <code>vertex</code> OAuth2, <code>bedrock</code> SigV4) or split traffic across providers using <code>weight</code>.</p>'
        + pt.fold_code("Enterprise Providers (Azure, Vertex AI, Bedrock) &amp; Weighted Multi-Provider YAML", YAML_ENTERPRISE_MULTI, "YAML")
        + pt.fold_code("Internal Unencrypted Endpoint Example (maas.opendatahub.io/tls: false)", YAML_INTERNAL_HTTP, "YAML")
        + '</section>'
    )

    # Phase 3: Governance & Verification
    parts.append(phase_band("Phase 3 · Governance &amp; End-to-End Verification", "Attach MaaS Policies, Inspect UI &amp; Run Live Calls", "~10 min"))

    parts.append(
        '<section id="step5" data-step="s5">'
        + sec_head("__ICO_STD_CONTROL_PANEL__", "Step 05 · MaaS Governance", "Publish via MaaSModelRef, Subscription &amp; AuthPolicy", "s5")
        + '<p class="lede">Bind all external models to <code>MaaSModelRef</code> (in <code>llm</code>) and pair with both <code>MaaSSubscription</code> and <code>MaaSAuthPolicy</code> (in <code>models-as-a-service</code>).</p>'
        + pt.fold_code("MaaSModelRef, MaaSSubscription &amp; MaaSAuthPolicy YAML (+ Import YAML)", YAML_GOVERNANCE, "YAML")
        + pt.fold_code("Verify Ready status &amp; auto-created Istio egress objects (oc CLI)", CMD_VERIFY_OBJECTS, "Bash / oc")
        + '</section>'
    )

    parts.append(
        '<section id="step6" data-step="s6">'
        + sec_head("__ICO_STD_CLI__", "Step 06 · Verify &amp; Developer Tools", "Test in Dashboard UI, curl, Python SDK &amp; Claude Code / Codex", "s6")
        + '<p class="lede">Inspect endpoints in <strong>AI hub → Models → External models</strong>, generate a MaaS API key in <strong>Gen AI studio</strong>, and validate translated + native passthrough calls.</p>'
        + pt.fold_note(
            "OpenShift AI Dashboard Verification Checklist",
            (
                "<ol>"
                "<li>Open <strong>AI hub → Models → External models</strong> tab (select project <code>llm</code>) — confirm <code>gpt-4o</code>, <code>gpt-4o-responses</code>, and <code>claude-sonnet</code> show <code>Ready</code>. Expand a row to verify Provider URL, Path, Auth, Secret, API format, Target model ID, and Weight.</li>"
                "<li>Open <strong>Settings → MaaS governance → Subscriptions</strong> — confirm <code>external-models-tier</code> lists all external models.</li>"
                "<li>Open <strong>Gen AI studio → AI asset endpoints</strong> — click <strong>Create API key</strong> to obtain your user <code>MAAS_API_KEY</code> (or test directly in <strong>Gen AI studio → Playground</strong>).</li>"
                "</ol>"
            ),
            kind="ok",
            hint="Dashboard UI checks",
        )
        + pt.fold_code("Live curl verification (OpenAI Chat, Responses, Claude Native, Claude Translated, 401)", CMD_VERIFY_CURL, "Bash / curl")
        + pt.fold_code("Single-URL Passthrough with Claude Code &amp; OpenAI Python SDK / Codex", CMD_CODING_TOOLS, "Bash / Python")
        + pt.fold_code("Optional Rollback / Cleanup (oc CLI)", CMD_CLEANUP, "Bash / oc")
        + '</section>'
    )

    # Troubleshooting
    parts.append(
        '<section id="troubleshooting">'
        + sec_head("__ICO_STD_ALERT__", "Troubleshooting", "External Models Diagnostic Matrix")
        + '<p class="lede">Search common RHOAI 3.5 external model errors, credential label traps, and passthrough caveats.</p>'
        + TROUBLESHOOT_HTML
        + '</section>'
    )

    return "\n".join(parts)


def main() -> None:
    rail_items = [
        ("arch", "AR", "Architecture"),
        ("step1", "01", "Pre-Flight & UI"),
        ("step2", "02", "OpenAI Models"),
        ("step3", "03", "Anthropic Claude"),
        ("step3b", "3B", "Google Gemini"),
        ("step4", "04", "Cloud & Weights"),
        ("step5", "05", "MaaS Governance"),
        ("step6", "06", "Verify & Tools"),
        ("troubleshooting", "TR", "Troubleshooting"),
    ]

    badges_html = (
        '<span class="chip v">External Egress GA (RHOAI 3.6.0)</span>'
        '<span class="chip tp">Passthrough · Praxis · Dashboard CRUD</span>'
        '<span class="chip d">OpenAI · Claude · Gemini · Cloud</span>'
        '<span class="chip dark">Module 08 · Serving</span>'
    )

    verified_html = pt.fold_note(
        "RHOAI 3.6.0 GA &amp; 3.5.4 CRD Verification",
        (
            "<ul>"
            "<li><strong>Live 3.6.0 CRD Schemas Verified:</strong> <code>externalproviders.inference.opendatahub.io/v1alpha1</code>, <code>externalmodels.inference.opendatahub.io/v1alpha1</code> (with 3.6 <code>spec.gatewayRefs</code>), <code>MaaSModelRef</code> (<code>tenantRef</code>, <code>guardrails</code>), and <code>MaaSSubscription</code> (<code>inferencePriority</code>) verified on live RHOAI <code>3.6.0</code> + RHCL <code>1.5.1</code>.</li>"
            "<li><strong>Latest 3.6 Features Included:</strong> External model egress GA, Praxis ExtProc, Dashboard CRUD (TP), non-default tenant routing (TP), Multi-Provider API Passthrough (<code>messages</code> &amp; <code>openai-responses</code>), Claude Code / Codex single-URL routing, plus 3.6.0 known-issue safeguards.</li>"
            "<li><strong>GitOps Counterpart:</strong> Ready-to-apply Kustomize package at <code>gitops/submodules/08-external-models/</code>.</li>"
            "</ul>"
        ),
        kind="ok",
        hint="Verification notes",
    )

    pt.render_subguide(
        module_id="external-models",
        page_title="External Models (OpenAI, Claude, Gemini & Cloud LLMs) — Red Hat AI PoC",
        eyebrow="Red Hat OpenShift AI 3.6 · Module 08 · External Models, Praxis & Multi-Provider Passthrough",
        h1="External Models (OpenAI, Claude, Gemini &amp; Cloud LLMs)",
        subtitle="Govern OpenAI, Anthropic Claude, Google Gemini (AI Studio & Vertex AI), and cloud LLMs through MaaS (GA in 3.6) with Praxis ExtProc, native API passthrough, and single-URL routing.",
        badges_html=badges_html,
        skus=[
            ("ICO_RH_AI", "OpenShift AI 3.6.0"),
            ("ICO_RH_CONNECTIVITY_LINK", "Connectivity Link 1.5.1"),
        ],
        comps=[
            ("ICO_STD_ORCHESTRATION", "ExternalProvider / Model"),
            ("ICO_STD_CONTROL_PANEL", "MaaS Governance"),
            ("ICO_COMP_PLUGIN", "API Passthrough (TP)"),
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
