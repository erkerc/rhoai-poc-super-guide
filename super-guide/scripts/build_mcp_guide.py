#!/usr/bin/env python3
"""Build the Red Hat AI PoC Super Guide — Module 03: MCP Management Runbook.

Generates:
  deliverables/rhoai-poc-super-guide/guides/mcp-management-runbook.html

Verified strictly against:
  - raw/rhoai/3.5/working-with-the-mcp-catalog.md
  - wiki/pages/mcp-in-rhoai-overview.md, mcp-gateway.md, mcp-lifecycle-operator.md
  - wiki/pages/enabling-the-mcp-lifecycle-operator.md, deploying-mcp-servers-from-the-catalog.md
  - wiki/pages/installing-the-mcp-gateway.md, mcpgatewayextension.md
  - wiki/pages/registering-mcp-servers-with-the-gateway.md, registering-external-mcp-servers.md
  - wiki/pages/mcpserverregistration.md, mcpvirtualserver.md, creating-virtual-mcp-servers.md
  - wiki/pages/configuring-mcp-gateway-authentication.md, configuring-mcp-gateway-authorization.md
  - wiki/pages/revoking-mcp-tool-access.md, mcp-gateway-audit-trail.md
  - wiki/pages/troubleshooting-mcp-gateway-registration.md, troubleshooting-mcp-gateway-connectivity.md
  - wiki/pages/demo-mcp-tools-end-to-end.md
"""
from __future__ import annotations

import html as hlib
import json
import sys
from pathlib import Path

SUPER_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SUPER_DIR / "shared"))

import poc_theme as pt  # noqa: E402

OUT_HTML = SUPER_DIR / "guides/mcp-management-runbook.html"


def step_section(
    *,
    sid: str,
    step_num: str,
    kicker: str,
    title: str,
    lede: str,
    icon_placeholder: str,
    body_html: str,
    track_step: bool = True,
) -> str:
    data_attr = f' data-step="{sid}"' if track_step else ""
    check_html = (
        '<label class="check-pill"><input type="checkbox"><span>Done</span></label>'
        if track_step
        else ""
    )
    return f"""
<section id="{sid}"{data_attr}>
  <div class="sec-head">
    <div class="sec-title-box">
      <div class="sec-ico"><img class="rh-ico s24" src="{icon_placeholder}" alt=""></div>
      <div>
        <div class="sec-kicker">{hlib.escape(kicker)}</div>
        <h2>{hlib.escape(step_num + ' · ' + title if step_num else title)}</h2>
      </div>
    </div>
    {check_html}
  </div>
  <p class="lede">{lede}</p>
  {body_html}
</section>
"""


def phase_band(kicker: str, title: str, duration: str) -> str:
    return (
        f'<div class="phase-band">'
        f'<div><div class="pk">{hlib.escape(kicker)}</div>'
        f'<div class="pt">{hlib.escape(title)}</div></div>'
        f'<span class="pd">{hlib.escape(duration)}</span>'
        f'</div>'
    )


def build_diagram_1_architecture() -> str:
    """Diagram 1: End-to-End MCP Architecture (viewBox 0 0 920 350)."""
    svg = """<svg viewBox="0 0 920 350" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="End-to-End RHOAI 3.5 MCP Architecture">
  <defs>
    <marker id="arr1" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#4d4d4f"/>
    </marker>
    <marker id="arr1-red" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#ee0000"/>
    </marker>
    <marker id="arr1-blue" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0066cc"/>
    </marker>
  </defs>

  <!-- Zone backgrounds -->
  <rect x="10" y="12" width="166" height="326" rx="8" fill="#f7f7f7" stroke="#d5d5d5" stroke-width="1"/>
  <text x="22" y="31" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#4d4d4f">1. CLIENTS &amp; AGENTS</text>

  <rect x="196" y="12" width="256" height="326" rx="8" fill="#fff5f5" stroke="#ee0000" stroke-width="1.3" stroke-dasharray="5 3"/>
  <text x="208" y="31" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#a60000">2. MCP GATEWAY (RHCL 1.4.1+)</text>

  <rect x="472" y="12" width="204" height="326" rx="8" fill="#f2f7fc" stroke="#0066cc" stroke-width="1.2"/>
  <text x="484" y="31" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#0066cc">3. FEDERATION LAYER</text>

  <rect x="696" y="12" width="214" height="326" rx="8" fill="#f4f9f3" stroke="#3e8635" stroke-width="1.2"/>
  <text x="708" y="31" font-family="Red Hat Display, sans-serif" font-size="10" font-weight="700" fill="#2e6b24">4. RHOAI 3.5 CATALOG &amp; RUNTIME</text>

  <!-- Column 1 Nodes -->
  <g class="arch-node" data-title="Gen AI Playground &amp; Agents" data-sub="RHOAI 3.5 · Agentic Starter Kits" data-tip="Calls the single /mcp gateway URL with OAuth 2.0 Bearer tokens. Requires a tool-calling ServingRuntime (--enable-auto-tool-choice, --tool-call-parser).">
    <rect x="22" y="46" width="142" height="72" rx="6" fill="#ffffff" stroke="#4d4d4f" stroke-width="1.3"/>
    <text x="93" y="74" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">AI Agents &amp;</text>
    <text x="93" y="90" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Gen AI Playground</text>
    <text x="93" y="108" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">Single /mcp URL</text>
  </g>

  <g class="arch-node" data-title="MCP Inspector &amp; curl" data-sub="Protocol Verification" data-tip="Tests OAuth discovery (/.well-known/oauth-protected-resource), MCP initialize handshakes, session IDs, virtual server headers, and tool-level denials.">
    <rect x="22" y="138" width="142" height="72" rx="6" fill="#ffffff" stroke="#4d4d4f" stroke-width="1.3"/>
    <text x="93" y="166" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">MCP Inspector</text>
    <text x="93" y="182" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">&amp; curl Clients</text>
    <text x="93" y="200" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">JSON-RPC 2.0 / SSE</text>
  </g>

  <g class="arch-node" data-title="NeMo Guardrails Integration" data-sub="TrustyAI Operator · mcpGateway" data-tip="When a NemoGuardrails CR sets spec.mcpGateway, TrustyAI discovers MCPGatewayExtension and auto-provisions an mcp-sse-strip EnvoyFilter for SSE-to-JSON conversion.">
    <rect x="22" y="232" width="142" height="86" rx="6" fill="#ffffff" stroke="#8a8d90" stroke-width="1.2" stroke-dasharray="4 3"/>
    <text x="93" y="260" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">NeMo Guardrails</text>
    <text x="93" y="276" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">&amp; Starter Kits</text>
    <text x="93" y="294" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">mcp-sse-strip filter</text>
  </g>

  <!-- Column 2 Nodes (MCP Gateway) -->
  <g class="arch-node" data-title="Public Listener: mcp (AuthPolicy)" data-sub="Gateway: mcp-gateway · port 8001/443" data-tip="Handles public client traffic. Carries the authentication-only AuthPolicy (Keycloak JWT + /.well-known bypass) and optional Authorino OPA wristband signing x-mcp-authorized.">
    <rect x="210" y="46" width="228" height="62" rx="6" fill="#151515" stroke="#ee0000" stroke-width="1.5"/>
    <text x="324" y="70" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#ffffff">Public Listener (mcp) + AuthN</text>
    <text x="324" y="88" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#f56e6e">JWT AuthPolicy · /.well-known · Wristband</text>
  </g>

  <g class="arch-node" data-title="MCP Gateway Broker &amp; ext_proc Router" data-sub="MCPGatewayExtension · ns: mcp-system" data-tip="Router (Envoy ext_proc) parses JSON-RPC and sets x-mcp-method, x-mcp-servername, x-mcp-toolname, mcp-session-id. Broker serves /mcp, federates tools, and runs discovery controller.">
    <rect x="210" y="124" width="228" height="68" rx="6" fill="#ffffff" stroke="#ee0000" stroke-width="1.5"/>
    <text x="324" y="150" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Router (ext_proc) + Broker</text>
    <text x="324" y="167" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">MCPGatewayExtension · Discovery Ctrl</text>
    <text x="324" y="182" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#a60000">Injects x-mcp-* headers</text>
  </g>

  <g class="arch-node" data-title="Internal Listener: mcps (Tool AuthZ)" data-sub="Gateway: mcp-gateway · port 8080" data-tip="Internal routing listener for tools/call. Enforces CEL/OPA tool-level AuthPolicy matching x-mcp-toolname against Keycloak resource_access[namespace/name].roles.">
    <rect x="210" y="208" width="228" height="54" rx="6" fill="#ffffff" stroke="#a60000" stroke-width="1.4"/>
    <text x="324" y="231" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">Internal Listener (mcps) + AuthZ</text>
    <text x="324" y="248" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#a60000">CEL / OPA Tool &amp; Prompt Access Control</text>
  </g>

  <g class="arch-node" data-title="Audit Trail &amp; OpenTelemetry" data-sub="Istio Telemetry CR · OTLP Exporter" data-tip="AuthPolicies inject x-auth-identity; Istio MeshConfig envoyFileAccessLog logs JSON audit events; mcp-gateway exports OTel mcp-router.* traces to OpenTelemetryCollector.">
    <rect x="210" y="276" width="228" height="48" rx="6" fill="#262626" stroke="#4d4d4f" stroke-width="1.2"/>
    <text x="324" y="297" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#ffffff">Audit Trail &amp; OTel Traces</text>
    <text x="324" y="313" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#c7c7c7">x-auth-identity · Istio JSON · OTLP</text>
  </g>

  <!-- Column 3 Nodes (Federation & Virtual) -->
  <g class="arch-node" data-title="MCPVirtualServer" data-sub="mcp.kuadrant.io/v1" data-tip="Curates prefixed tool and prompt subsets selected via X-Mcp-Virtualserver: ns/name. Filters discovery (tools/list) only — composes with x-mcp-authorized, never replaces AuthPolicy.">
    <rect x="486" y="48" width="176" height="72" rx="6" fill="#ffffff" stroke="#0066cc" stroke-width="1.4"/>
    <text x="574" y="75" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">MCPVirtualServer</text>
    <text x="574" y="92" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#0066cc">X-Mcp-Virtualserver</text>
    <text x="574" y="108" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">Discovery Filter Only</text>
  </g>

  <g class="arch-node" data-title="MCPServerRegistration + HTTPRoute" data-sub="mcp.kuadrant.io/v1 · short: mcpsr" data-tip="Binds a backend HTTPRoute with an immutable tool prefix (lowercase/digits/underscore) and optional credentialRef Secret labeled mcp.kuadrant.io/secret: true.">
    <rect x="486" y="138" width="176" height="82" rx="6" fill="#ffffff" stroke="#0066cc" stroke-width="1.4"/>
    <text x="574" y="165" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">MCPServerRegistration</text>
    <text x="574" y="182" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#0066cc">+ HTTPRoute + Secret</text>
    <text x="574" y="199" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">Immutable Prefix · Tools</text>
  </g>

  <g class="arch-node" data-title="External SaaS MCP Egress" data-sub="ServiceEntry + DestinationRule" data-tip="External servers (e.g., GitHub Copilot MCP) add Istio ServiceEntry, TLS DestinationRule, and a URLRewrite HTTPRoute targeting kind: Hostname (networking.istio.io).">
    <rect x="486" y="240" width="176" height="78" rx="6" fill="#ffffff" stroke="#0097a7" stroke-width="1.3" stroke-dasharray="4 3"/>
    <text x="574" y="266" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">External MCP Egress</text>
    <text x="574" y="283" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#0097a7">ServiceEntry + TLS DR</text>
    <text x="574" y="299" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">URLRewrite · Hostname</text>
  </g>

  <!-- Column 4 Nodes (RHOAI 3.5 Catalog & Runtime) -->
  <g class="arch-node" data-title="AI Hub MCP Catalog" data-sub="OdhDashboardConfig · mcpCatalog: true" data-tip="Federated RHOAI dashboard plugin backed by model-metadata-collection. Lists Red Hat, Partner, and Community servers; Deploy button requires MCP Lifecycle Operator.">
    <rect x="710" y="48" width="186" height="72" rx="6" fill="#ffffff" stroke="#3e8635" stroke-width="1.4"/>
    <text x="803" y="75" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">AI Hub MCP Catalog</text>
    <text x="803" y="92" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#2e6b24">mcpCatalog: true</text>
    <text x="803" y="108" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">model-metadata-collection</text>
  </g>

  <g class="arch-node" data-title="MCP Lifecycle Operator (MCPLO)" data-sub="DSC: mcplifecycleoperator · OCP 4.22+" data-tip="RHOAI 3.5 cluster controller (defaults to Removed). Reconciles MCPServer CRs into Deployments, Services (SessionAffinity: ClientIP default), and NetworkPolicies. Zero built-in authz.">
    <rect x="710" y="138" width="186" height="82" rx="6" fill="#ffffff" stroke="#3e8635" stroke-width="1.4"/>
    <text x="803" y="164" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11.5" font-weight="700" fill="#151515">MCP Lifecycle Operator</text>
    <text x="803" y="181" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#2e6b24">mcplifecycleoperator</text>
    <text x="803" y="198" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">Reconciles MCPServer CR</text>
  </g>

  <g class="arch-node" data-title="MCPServer Workloads" data-sub="MCPServer v1alpha1 · User Namespaces" data-tip="Native OpenShift Deployment + Service + NetworkPolicy. Set spec.mcp.stateless: true only for stateless servers before scaling replicas; register via HTTPRoute for governance.">
    <rect x="710" y="240" width="186" height="78" rx="6" fill="#ffffff" stroke="#2e6b24" stroke-width="1.4"/>
    <text x="803" y="266" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">MCPServer Workloads</text>
    <text x="803" y="283" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#2e6b24">Deployment · Service</text>
    <text x="803" y="299" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">Cluster-Internal /mcp</text>
  </g>

  <!-- Edges -->
  <path d="M 164 80 L 208 77" stroke="#ee0000" stroke-width="1.8" fill="none" marker-end="url(#arr1-red)"/>
  <path d="M 164 174 L 186 174 L 186 88 L 208 88" stroke="#4d4d4f" stroke-width="1.4" fill="none" marker-end="url(#arr1)"/>
  <path d="M 164 275 L 188 275 L 188 164 L 208 164" stroke="#4d4d4f" stroke-width="1.3" stroke-dasharray="4 3" fill="none" marker-end="url(#arr1)"/>

  <!-- Internal Gateway flow -->
  <path d="M 324 108 L 324 122" stroke="#ee0000" stroke-width="1.6" fill="none" marker-end="url(#arr1-red)"/>
  <path d="M 324 192 L 324 206" stroke="#ee0000" stroke-width="1.6" fill="none" marker-end="url(#arr1-red)"/>
  <path d="M 324 262 L 324 274" stroke="#4d4d4f" stroke-width="1.4" stroke-dasharray="3 2" fill="none" marker-end="url(#arr1)"/>

  <!-- Gateway to Federation -->
  <path d="M 438 148 L 460 148 L 460 84 L 484 84" stroke="#0066cc" stroke-width="1.5" fill="none" marker-end="url(#arr1-blue)"/>
  <path d="M 438 232 L 462 232 L 462 179 L 484 179" stroke="#0066cc" stroke-width="1.6" fill="none" marker-end="url(#arr1-blue)"/>
  <path d="M 574 220 L 574 238" stroke="#0097a7" stroke-width="1.4" stroke-dasharray="4 3" fill="none" marker-end="url(#arr1)"/>

  <!-- Federation to Workloads (optional governance link) -->
  <path d="M 662 184 L 682 184 L 682 279 L 708 279" stroke="#2e6b24" stroke-width="1.6" fill="none" marker-end="url(#arr1)"/>

  <!-- Catalog -> Operator -> Workloads -->
  <path d="M 803 120 L 803 136" stroke="#3e8635" stroke-width="1.6" fill="none" marker-end="url(#arr1)"/>
  <path d="M 803 220 L 803 238" stroke="#3e8635" stroke-width="1.6" fill="none" marker-end="url(#arr1)"/>
</svg>"""
    return pt.arch_diagram(
        "Diagram 1 · End-to-End MCP Architecture (RHOAI 3.5 + RHCL 1.4.1+)",
        svg,
        "End-to-End MCP Architecture",
        "Two Independent Tracks",
        "RHOAI's MCP Lifecycle Operator deploys workloads while RHCL's MCP Gateway governs access. Hover or click any component to inspect CRDs, namespaces, and traps.",
    )


def build_diagram_2_governance_flow() -> str:
    """Diagram 2: Request & Governance Flow (viewBox 0 0 920 330)."""
    svg = """<svg viewBox="0 0 920 330" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="MCP Gateway Request, Governance, Prefix Routing, and Audit Flow">
  <defs>
    <marker id="arr2" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#4d4d4f"/>
    </marker>
    <marker id="arr2-red" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#ee0000"/>
    </marker>
    <marker id="arr2-ok" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#3e8635"/>
    </marker>
  </defs>

  <!-- Lane titles -->
  <text x="16" y="24" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#a60000">SYNCHRONOUS TOOLS/CALL GOVERNANCE PIPELINE</text>
  <line x1="16" y1="32" x2="904" y2="32" stroke="#d5d5d5" stroke-width="1"/>

  <!-- Top Row: 5 stages, evenly spaced across 920px -->
  <!-- Box 1: x=16, w=148 -->
  <g class="arch-node" data-title="1. JWT Authentication (mcp Listener)" data-sub="kuadrant.io/v1 AuthPolicy · sectionName: mcp" data-tip="Authorino validates the Keycloak Bearer JWT against issuerUrl. Excludes /.well-known so OAuth discovery succeeds without a token; returns 401 + WWW-Authenticate on missing/invalid tokens. Injects verified x-auth-identity.">
    <rect x="16" y="48" width="152" height="90" rx="6" fill="#151515" stroke="#ee0000" stroke-width="1.6"/>
    <text x="92" y="72" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" font-weight="700" fill="#f56e6e">STEP 1 · AUTHN</text>
    <text x="92" y="92" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#ffffff">JWT Verify</text>
    <text x="92" y="109" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11" fill="#d5d5d5">mcp Listener</text>
    <text x="92" y="126" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#f56e6e">/.well-known bypass</text>
  </g>

  <!-- Box 2: x=198, w=156 -->
  <g class="arch-node" data-title="2. ext_proc Router Header Extraction" data-sub="Envoy ext_proc · JSON-RPC Parser" data-tip="Parses JSON-RPC body, validates session, matches tool prefix (e.g. serverone_add -> add), and sets x-mcp-method, x-mcp-servername (ns/name), x-mcp-toolname (post-strip), and mcp-session-id.">
    <rect x="198" y="48" width="156" height="90" rx="6" fill="#ffffff" stroke="#ee0000" stroke-width="1.5"/>
    <text x="276" y="72" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" font-weight="700" fill="#a60000">STEP 2 · PARSE</text>
    <text x="276" y="92" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">ext_proc Router</text>
    <text x="276" y="109" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">x-mcp-servername</text>
    <text x="276" y="125" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">x-mcp-toolname</text>
  </g>

  <!-- Box 3: x=384, w=156 -->
  <g class="arch-node" data-title="3. Tool-Level Authorization (mcps Listener)" data-sub="kuadrant.io/v1 AuthPolicy · sectionName: mcps" data-tip="Runs ONLY on the internal mcps listener! Evaluates CEL or OPA rules matching ('tool:' + x-mcp-toolname) against auth.identity.resource_access[x-mcp-servername].roles. Denies unauthorized calls with 403.">
    <rect x="384" y="48" width="156" height="90" rx="6" fill="#fff5f5" stroke="#ee0000" stroke-width="1.6"/>
    <text x="462" y="72" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" font-weight="700" fill="#ee0000">STEP 3 · AUTHZ</text>
    <text x="462" y="92" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">CEL / OPA Policy</text>
    <text x="462" y="109" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11" fill="#4d4d4f">mcps Listener</text>
    <text x="462" y="126" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#a60000">resource_access roles</text>
  </g>

  <!-- Box 4: x=570, w=152 -->
  <g class="arch-node" data-title="4. Prefix Strip &amp; Backend Routing" data-sub="HTTPRoute · credentialRef Secret" data-tip="Strips the registration prefix, resolves target backend via HTTPRoute (or ServiceEntry/DestinationRule for SaaS), and attaches upstream credentials from Secret labeled mcp.kuadrant.io/secret: true.">
    <rect x="570" y="48" width="152" height="90" rx="6" fill="#f2f7fc" stroke="#0066cc" stroke-width="1.5"/>
    <text x="646" y="72" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" font-weight="700" fill="#0066cc">STEP 4 · ROUTE</text>
    <text x="646" y="92" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Prefix Routing</text>
    <text x="646" y="109" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#4d4d4f">Strip prefix_</text>
    <text x="646" y="125" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#0066cc">HTTPRoute + Secret</text>
  </g>

  <!-- Box 5: x=752, w=152 -->
  <g class="arch-node" data-title="5. Backend MCP Tool Execution" data-sub="MCPServer Pod or External SaaS" data-tip="Executes the native unprefixed tool inside the MCPServer workload (or external SaaS endpoint). Returns JSON-RPC result or SSE stream back through Envoy; 404 triggers router session cache invalidation.">
    <rect x="752" y="48" width="152" height="90" rx="6" fill="#edf7e9" stroke="#3e8635" stroke-width="1.5"/>
    <text x="828" y="72" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9.5" font-weight="700" fill="#2e6b24">STEP 5 · EXEC</text>
    <text x="828" y="92" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Backend MCP</text>
    <text x="828" y="109" text-anchor="middle" font-family="Red Hat Display, sans-serif" font-size="11" fill="#4d4d4f">Tool Execution</text>
    <text x="828" y="126" text-anchor="middle" font-family="Red Hat Mono, monospace" font-size="9" fill="#2e6b24">200 JSON-RPC / SSE</text>
  </g>

  <!-- Top Row Arrows -->
  <path d="M 168 93 L 196 93" stroke="#ee0000" stroke-width="1.8" fill="none" marker-end="url(#arr2-red)"/>
  <path d="M 354 93 L 382 93" stroke="#ee0000" stroke-width="1.8" fill="none" marker-end="url(#arr2-red)"/>
  <path d="M 540 93 L 568 93" stroke="#4d4d4f" stroke-width="1.7" fill="none" marker-end="url(#arr2)"/>
  <path d="M 722 93 L 750 93" stroke="#3e8635" stroke-width="1.8" fill="none" marker-end="url(#arr2-ok)"/>

  <!-- Bottom Lane Divider -->
  <text x="16" y="184" font-family="Red Hat Display, sans-serif" font-size="10.5" font-weight="700" fill="#4d4d4f">DISCOVERY FILTERING, WRISTBAND REVOCATION &amp; COMPLIANCE AUDIT</text>
  <line x1="16" y1="192" x2="904" y2="192" stroke="#d5d5d5" stroke-width="1"/>

  <!-- Bottom Box A: Discovery & Wristband Filtering -->
  <g class="arch-node" data-title="Broker Discovery Intersection (tools/list)" data-sub="x-mcp-authorized ∩ X-Mcp-Virtualserver" data-tip="For initialize and tools/list, the router passes through to the Broker. The Broker verifies the ES256 wristband JWT (x-mcp-authorized) to hide revoked tools, then intersects with X-Mcp-Virtualserver.">
    <rect x="16" y="208" width="276" height="102" rx="6" fill="#ffffff" stroke="#0066cc" stroke-width="1.4"/>
    <text x="30" y="232" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Discovery Filtering (tools/list)</text>
    <text x="30" y="252" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#0066cc">1. Wristband JWT (x-mcp-authorized)</text>
    <text x="30" y="270" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#0066cc">2. Header (X-Mcp-Virtualserver)</text>
    <text x="30" y="292" font-family="Red Hat Text, sans-serif" font-size="10.5" fill="#4d4d4f">Broker returns intersection of both lists</text>
  </g>

  <!-- Bottom Box B: Session & Cache Store -->
  <g class="arch-node" data-title="Session Cache &amp; Upstream Ping" data-sub="In-Memory Default · Optional Redis sessionStore" data-tip="Tracks mcp-session-id mapping per backend. Default in-memory storage drops sessions on broker restart; configure spec.sessionStore.secretName (CACHE_CONNECTION_STRING + secret label) for persistence.">
    <rect x="322" y="208" width="268" height="102" rx="6" fill="#ffffff" stroke="#4d4d4f" stroke-width="1.3"/>
    <text x="336" y="232" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#151515">Session Store &amp; Health Ping</text>
    <text x="336" y="252" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">mcp-session-id · session-cache</text>
    <text x="336" y="270" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#4d4d4f">backendPingIntervalSeconds: 60</text>
    <text x="336" y="292" font-family="Red Hat Text, sans-serif" font-size="10.5" fill="#4d4d4f">Optional Redis Secret for HA continuity</text>
  </g>

  <!-- Bottom Box C: Audit Log & OTel -->
  <g class="arch-node" data-title="Compliance Audit Log &amp; OTel Spans" data-sub="Istio Telemetry CR · OpenTelemetryCollector" data-tip="Emits structured JSON logs with mcp_user_id (x-auth-identity), mcp_server_name, mcp_tool_name, mcp_session_id, duration_ms, and OTel spans (mcp-router.tool-call, error.type).">
    <rect x="620" y="208" width="284" height="102" rx="6" fill="#151515" stroke="#ee0000" stroke-width="1.4"/>
    <text x="634" y="232" font-family="Red Hat Display, sans-serif" font-size="12" font-weight="700" fill="#ffffff">Audit Log &amp; OTel Telemetry</text>
    <text x="634" y="252" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#f56e6e">mcp_user_id · mcp_tool_name</text>
    <text x="634" y="270" font-family="Red Hat Mono, monospace" font-size="9.5" fill="#c7c7c7">mcp_server_name · mcp_session_id</text>
    <text x="634" y="292" font-family="Red Hat Text, sans-serif" font-size="10.5" fill="#c7c7c7">Istio JSON Access Log + OTLP :4318</text>
  </g>

  <!-- Vertical connectors between Top and Bottom -->
  <path d="M 92 138 L 92 206" stroke="#0066cc" stroke-width="1.3" stroke-dasharray="4 3" fill="none" marker-end="url(#arr2)"/>
  <path d="M 276 138 L 276 164 L 456 164 L 456 206" stroke="#4d4d4f" stroke-width="1.3" stroke-dasharray="4 3" fill="none" marker-end="url(#arr2)"/>
  <path d="M 462 138 L 462 156 L 762 156 L 762 206" stroke="#ee0000" stroke-width="1.4" stroke-dasharray="4 3" fill="none" marker-end="url(#arr2-red)"/>
</svg>"""
    return pt.arch_diagram(
        "Diagram 2 · Request Governance, Prefix Routing & Audit Pipeline",
        svg,
        "Governed Request Lifecycle",
        "Dual-Listener Enforcement",
        "Public mcp handles JWT auth & discovery wristbands; internal mcps enforces per-tool CEL/OPA authorization before prefix stripping and Istio/OTel auditing.",
    )


def build_sections() -> str:
    parts: list[str] = []

    # ── OVERVIEW & ARCHITECTURE ───────────────────────────────────────────────
    quick_map = """
<div class="map-grid">
  <a class="map-tile" href="#s1"><span class="mn">01</span><span>Enable Catalog &amp; MCPLO</span></a>
  <a class="map-tile" href="#s2"><span class="mn">02</span><span>Deploy MCPServer Workloads</span></a>
  <a class="map-tile" href="#s3"><span class="mn">03</span><span>Install MCP Gateway</span></a>
  <a class="map-tile" href="#s4"><span class="mn">04</span><span>Register In-Cluster / SaaS</span></a>
  <a class="map-tile" href="#s5"><span class="mn">05</span><span>Virtual MCP Servers</span></a>
  <a class="map-tile" href="#s6"><span class="mn">06</span><span>OAuth / JWT AuthN</span></a>
  <a class="map-tile" href="#s7"><span class="mn">07</span><span>CEL/OPA AuthZ &amp; Revoke</span></a>
  <a class="map-tile" href="#s8"><span class="mn">08</span><span>Audit Trail &amp; OTel</span></a>
  <a class="map-tile" href="#s9"><span class="mn">09</span><span>End-to-End Validation</span></a>
  <a class="map-tile" href="#troubleshoot"><span class="mn">TS</span><span>Troubleshooting Matrix</span></a>
</div>
"""

    components_table = """
<div class="tw">
<table>
  <thead>
    <tr><th>Component</th><th>Ships In</th><th>Primary Role</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>MCP Lifecycle Operator (MCPLO)</strong></td><td>RHOAI 3.5 · DSC key <code>mcplifecycleoperator</code></td><td>Reconciles <code>MCPServer</code> CRs (<code>v1alpha1</code>) into Deployments, Services, and NetworkPolicies. Defaults to <code>Removed</code>.</td></tr>
    <tr><td><strong>AI Hub MCP Catalog</strong></td><td>RHOAI 3.5 Dashboard · flag <code>mcpCatalog</code></td><td>Discovery and one-click deploy UI backed by <code>model-metadata-collection</code>.</td></tr>
    <tr><td><strong>MCP Gateway</strong></td><td>Red Hat Connectivity Link 1.4.1+ (separate OLM install)</td><td>Envoy <code>ext_proc</code> router + broker + discovery controller delivering single-URL federation, OAuth/JWT, tool-level authz, and audit trails.</td></tr>
    <tr><td><code>rhoai-mcp</code></td><td>Standalone MCP server (not infrastructure)</td><td>Lets coding agents (Claude Code, Codex) interact with RHOAI itself (model recommendations, manifests).</td></tr>
  </tbody>
</table>
</div>
<div class="tw">
<table>
  <thead>
    <tr><th>Cluster Gateway</th><th>Carries</th><th>Primary CRDs / Resources</th><th>Managed By</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>MCP Gateway</strong></td><td>MCP protocol traffic (agents → tool servers)</td><td><code>MCPGatewayExtension</code>, <code>MCPServerRegistration</code>, <code>MCPVirtualServer</code> (<code>mcp.kuadrant.io/v1</code>)</td><td>Cluster admin (RHCL 1.4.1+)</td></tr>
    <tr><td><code>data-science-gateway</code></td><td>HTTP/gRPC inference to KServe model endpoints</td><td>Gateway API <code>Gateway</code></td><td>RHOAI Operator</td></tr>
    <tr><td><code>maas-default-gateway</code></td><td>Token-governed inference through Models as a Service</td><td>Gateway API <code>Gateway</code> + <code>maas.opendatahub.io/v1alpha1</code></td><td>RHOAI Operator</td></tr>
  </tbody>
</table>
</div>
<div class="mini-note stop">
  <h5>When Do You Actually Need the MCP Gateway?</h5>
  Deploying a server from the catalog does <strong>not</strong> install or require the gateway, but MCPLO provides <strong>zero</strong> rate limiting, access control, or policy enforcement. You <strong>must</strong> install the MCP Gateway if you need: (1) multi-server aggregation behind one endpoint, (2) per-user/per-tool access control, (3) <code>NemoGuardrails</code> with <code>spec.mcpGateway</code> (TrustyAI auto-provisions an <code>mcp-sse-strip</code> EnvoyFilter), or (4) Agentic Starter Kits routed through the gateway.
</div>
"""

    prereqs_body = """
<div class="tw">
<table>
  <thead>
    <tr><th>Component</th><th>Required Floor</th><th>Critical Caution</th></tr>
  </thead>
  <tbody>
    <tr><td><strong>MCP Lifecycle Operator</strong></td><td>OCP <strong>4.22+</strong> · RHOAI 3.5</td><td>Tighter OpenShift floor than the gateway; governs full-stack clusters.</td></tr>
    <tr><td><strong>MCP Gateway Operator</strong></td><td>OCP 4.19–4.22 · RHCL <strong>1.4.1+</strong></td><td><strong>RHCL 1.4.0 is deprecated</strong> — causes 401 auth failures, API key errors, gateway instability, and pod memory pressure.</td></tr>
    <tr><td><strong>Identity Provider</strong></td><td>Keycloak / OAuth 2.0–2.1 OIDC</td><td>Required for Steps 06–08. Client IDs must match <code>&lt;namespace&gt;/&lt;name&gt;</code> of each <code>MCPServerRegistration</code>.</td></tr>
    <tr><td><strong>Tool-Calling LLM (Playground)</strong></td><td>vLLM ServingRuntime</td><td>Must include <code>--enable-auto-tool-choice</code>, model-matched <code>--tool-call-parser</code>, and absolute <code>--chat-template /opt/app-root/template/...</code>.</td></tr>
  </tbody>
</table>
</div>
<div class="mini-note warn">
  <h5>Technology Preview Scope (State Upfront to Customers)</h5>
  MCP Lifecycle Operator, AI Hub MCP Catalog, and MCP Gateway Operator are all <strong>Technology Preview</strong> in RHOAI 3.5 / RHCL 1.4 (no production SLA, <code>v1alpha1</code> CRDs without backwards-compatibility guarantee). Saved Gen AI Playground agents are <strong>Developer Preview</strong>.
</div>
"""

    preflight_cmd = """# Confirm cluster version, RHOAI DSC name, and Gateway API / RHCL status
oc version
oc get datasciencecluster
oc get gatewayclass
oc get csv -A | grep -E 'rhods|kuadrant|mcp-gateway' || true

# Optional: verify serving runtime tool-calling flags before Playground demos
oc get servingruntime -A -o jsonpath='{range .items[*]}{.metadata.namespace}/{.metadata.name}: {.spec.containers[0].args}{"\\n"}{end}'"""

    arch_body = (
        quick_map
        + build_diagram_1_architecture()
        + build_diagram_2_governance_flow()
        + pt.fold_note(
            "Orientation: Four MCP Pieces, Three Gateways &amp; When You Need the Gateway",
            components_table,
            kind="info",
            hint="Architecture reference",
        )
        + pt.fold_note(
            "Prerequisites, Version Floors &amp; Technology Preview Scope",
            prereqs_body,
            kind="warn",
            hint="OCP 4.22+ · RHCL 1.4.1+",
        )
        + pt.fold_code("Preflight Check Commands", preflight_cmd, "Bash · Preflight")
    )

    parts.append(
        step_section(
            sid="arch",
            step_num="",
            kicker="Architecture & Orientation",
            title="How the Three MCP Pillars Fit Together",
            lede="Select a component to see how a tool request reaches its server.",
            icon_placeholder="__ICO_STD_ARCHITECT__",
            body_html=arch_body,
            track_step=False,
        )
    )

    # ── PHASE 1: PILLAR 1 & 2 (CATALOG & LIFECYCLE OPERATOR) ──────────────────
    parts.append(phase_band("Phase 1 · Pillars 1 & 2", "AI Hub MCP Catalog & MCP Lifecycle Operator (RHOAI 3.5)", "~10 min"))

    # STEP 01
    s1_code = """# 1. Confirm your DataScienceCluster name (default-dsc is common, verify first)
oc get datasciencecluster

# 2. Enable the MCP Lifecycle Operator component (defaults to Removed in 3.5)
oc patch datasciencecluster default-dsc --type=merge \\
  -p '{"spec":{"components":{"mcplifecycleoperator":{"managementState":"Managed"}}}}'

# 3. Enable the AI Hub MCP Catalog UI feature flag
oc patch odhdashboardconfig odh-dashboard-config -n redhat-ods-applications \\
  --type=merge -p '{"spec":{"dashboardConfig":{"mcpCatalog":true}}}'

# 4. Verify operator pod, DSC installedComponents, and MCPServer CRD
oc get pods -n redhat-ods-applications -l app.kubernetes.io/name=mcp-lifecycle-operator
oc get datasciencecluster default-dsc \\
  -o jsonpath='{.status.installedComponents.mcplifecycleoperator}{"\\n"}'
oc get crd | grep -i mcpserver"""

    s1_notes = """
<ul>
  <li><strong>Both switches are required:</strong> Enabling only <code>mcplifecycleoperator</code> hides the catalog UI; enabling only <code>mcpCatalog: true</code> lets users browse but leaves the <strong>Deploy MCP server</strong> button disabled.</li>
  <li><strong>Catalog Sources &amp; Support Tiers:</strong> Metadata is supplied by the <code>model-metadata-collection</code> container. Each catalog card declares its support tier: <strong>Red Hat</strong> (fully supported), <strong>Partner</strong> (partner-maintained), or <strong>Community</strong> (best-effort open source).</li>
  <li><strong>RBAC:</strong> Enabling the operator requires cluster-admin; deploying servers from the catalog requires at least the <em>standard user</em> role on an RHOAI project plus any pre-created <code>ServiceAccount</code> required by the chosen server.</li>
  <li><strong>Disconnected Clusters:</strong> The MCP Lifecycle Operator image ships in RHOAI's OLM <code>relatedImages</code> and mirrors automatically, but <strong>individual catalog MCP server images require separate mirroring</strong>—check each server's metadata first.</li>
  <li><strong>Patch Safety:</strong> <code>--type=merge</code> is safe here for single booleans on <code>OdhDashboardConfig</code>, but avoid merge-patching nested lists if other features (such as MaaS) manage dashboard config fields.</li>
</ul>
"""

    parts.append(
        step_section(
            sid="s1",
            step_num="01",
            kicker="Pillar 1 · MCP Catalog & Operator",
            title="Enable MCP Lifecycle Operator & AI Hub MCP Catalog",
            lede="Enable the MCP Lifecycle Operator in the DataScienceCluster and the catalog in the dashboard.",
            icon_placeholder="__ICO_STD_CONTROL_PANEL__",
            body_html=(
                pt.fold_code("Enable MCPLO + MCP Catalog Flag & Verify", s1_code, "Bash · RHOAI 3.5")
                + pt.fold_note("Catalog Sources, Support Tiers, RBAC &amp; Disconnected Mirroring", s1_notes, kind="info", hint="Catalog details")
            ),
        )
    )

    # STEP 02
    s2_ui = """
<ol>
  <li>In the RHOAI Dashboard, open <strong>AI hub → MCP servers</strong> and filter by deployment mode, transport protocol, or support tier (Red Hat / Partner / Community).</li>
  <li>Open a server card to inspect its tools, capabilities, and whether it requires a namespace <code>ServiceAccount</code> (create the SA beforehand; the dialog references it but does not create it).</li>
  <li>Click <strong>Deploy MCP server</strong>. In the YAML dialog, attach a ServiceAccount under <code>spec.runtime.security</code> if needed, then click <strong>Deploy</strong>.</li>
  <li>Confirm the workload shows <code>READY: True</code> and <code>ACCEPTED: True</code> via CLI and appears under <strong>AI hub → MCP servers → Deployments</strong>.</li>
</ol>
"""

    s2_code = """# Optional: YAML snippet for ServiceAccount wiring in the Catalog deploy dialog
# spec:
#   runtime:
#     security:
#       serviceAccountName: <service_account_name>

# 1. Verify deployed MCPServer CRs (READY and ACCEPTED should both be True)
oc get mcpservers -n <namespace>
oc describe mcpserver <mcp_server_name> -n <namespace>

# 2. Inspect full installed v1alpha1 schema (for custom container images / runtime fields)
oc explain mcpserver.spec
oc explain mcpserver.spec.runtime

# 3. Scale replicas (set 0 to scale to zero)
oc patch mcpserver <mcp_server_name> -n <namespace> \\
  --type=merge -p '{"spec":{"runtime":{"replicas":2}}}'

# 4. ONLY if the server declares itself stateless: switch Service to SessionAffinity: None
oc patch mcpserver <mcp_server_name> -n <namespace> --type=merge \\
  -p '{"spec":{"mcp":{"stateless":true},"runtime":{"replicas":2}}}'

# 5. Verify replica count and readiness
oc get mcpservers <mcp_server_name> -n <namespace> -o jsonpath='{.spec.runtime.replicas}{"\\n"}'
oc get mcpservers <mcp_server_name> -n <namespace>

# 6. Delete a deployed server (operator cleans up Deployment, Service, NetworkPolicy)
oc delete mcpserver <mcp_server_name> -n <namespace>"""

    s2_notes = """
<div class="mini-note warn">
  <h5>Stateful by Default (SessionAffinity: ClientIP)</h5>
  MCPLO assumes MCP servers hold per-client session state and configures <code>SessionAffinity: ClientIP</code> on the generated Service. Scaling replicas alone will <strong>not</strong> spread existing client connections across pods. Set <code>spec.mcp.stateless: true</code> only when the server explicitly supports stateless execution; setting it on a stateful server causes intermittent tool errors.
</div>
<div class="mini-note stop">
  <h5>No Governance at the Operator Layer</h5>
  A catalog-deployed <code>MCPServer</code> runs with <strong>no rate limiting, no OAuth/JWT enforcement, and no per-tool RBAC</strong>. Proceed to Phase 2 to place it behind the RHCL MCP Gateway. Also note: <code>ACCEPTED: True</code> with <code>READY: False</code> typically indicates an image pull error (check disconnected mirroring).
</div>
<p><strong>Custom Images &amp; <code>rhoai-mcp</code>:</strong> Because <code>MCPServer</code> is <code>v1alpha1</code>, always run <code>oc explain mcpserver.spec</code> on your cluster before authoring a custom-image CR. For deploying <code>rhoai-mcp</code> (the coding-agent server for driving RHOAI), remember it is a standalone MCP server with its own OpenShift OIDC overlay, not part of MCPLO.</p>
"""

    parts.append(
        step_section(
            sid="s2",
            step_num="02",
            kicker="Pillar 2 · MCP Lifecycle Operator",
            title="Deploy & Manage MCPServer Workloads",
            lede="Deploy a catalog server or edit its MCPServer resource.",
            icon_placeholder="__ICO_STD_OPERATOR__",
            body_html=(
                pt.fold_note("Dashboard Catalog Deployment Steps &amp; ServiceAccount Wiring", s2_ui, kind="info", hint="4 UI steps")
                + pt.fold_code("Inspect Schema, Scale, Stateless Mode & Lifecycle CLI", s2_code, "Bash · MCPServer")
                + pt.fold_note("Stateful Scaling Trap, Custom Images &amp; Governance Boundary", s2_notes, kind="warn", hint="Important limits")
            ),
        )
    )

    # ── PHASE 2: PILLAR 3A (MCP GATEWAY & FEDERATION) ─────────────────────────
    parts.append(phase_band("Phase 2 · Pillar 3A", "MCP Gateway Installation, Server Registration & Virtualization (RHCL 1.4.1+)", "~35 min"))

    # STEP 03
    s3_sub = """# RHCL 1.5.0 carries this controller in the existing installation.
oc get deploy mcp-gateway-controller -n openshift-operators
oc get crd mcpgatewayextensions.mcp.kuadrant.io -o jsonpath='{.spec.versions[?(@.served==true)].name}'
# If the deployment exists, reuse it. Inspect restarts and readiness before proceeding.
oc -n openshift-operators get pods -l app.kubernetes.io/name=mcp-gateway-controller
# For a fresh cluster use the RHCL installation procedure for that release."""
    
    s3_gw = """oc apply -f manifests/00-projects.yaml
oc apply -f manifests/08-mcp-gateway.yaml -f manifests/07-mcp-server.yaml
# On this cluster Authorino requires TLS for gRPC. The PoC gateway uses the service CA.
oc apply -f manifests/09-mcp-authorino-tls.yaml
oc -n mcp-system wait --for=condition=Ready mcpgatewayextension/mcp-gateway-one --timeout=5m
oc -n mcp-test wait --for=condition=Ready mcpserverregistration/poc-status --timeout=10m"""

    s3_verify = """# In terminal 1, forward the internal Gateway service.
oc -n gateway-system port-forward svc/mcp-gateway-openshift-default 18993:8001
# In terminal 2, run from rhoai-poc-super-guide.
export POC_MCP_TOKEN=$(oc -n my-agent-project create token poc-client --audience=poc-mcp-gateway --duration=10m)
python3 scripts/check_mcp.py
unset POC_MCP_TOKEN"""

    s3_notes = """<p>The client and backend have distinct hostnames on port 8001. When the backend listener used another port, the registration reported <code>no matching mcpgatewayextensions for attached listener</code>. The gateway returned HTTP 500 until its connection to Authorino used TLS. The working setup returned 401 to an anonymous client and 200 for a scoped client calling <code>poc_status</code>. Use the optional identity-provider examples on a separate gateway with its own policy.</p>"""

    parts.append(
        step_section(
            sid="s3",
            step_num="03",
            kicker="Pillar 3 · MCP Gateway Install",
            title="Reuse the RHCL controller and deploy the PoC gateway",
            lede="Reuse the RHCL controller, bind the gateway extension and open an MCP session.",
            icon_placeholder="__ICO_STD_ORCHESTRATION__",
            body_html=(
                pt.fold_code("1. Verify the installed RHCL gateway controller", s3_sub, "YAML + Bash · OLM")
                + pt.fold_code("2. Dual-Listener Gateway, ReferenceGrant & MCPGatewayExtension", s3_gw, "YAML + Bash · Gateway API")
                + pt.fold_code("3. Verify Broker Initialize Response", s3_verify, "Bash · curl")
                + pt.fold_note("Listener binding and authorization service TLS", s3_notes, kind="warn", hint="Critical gateway rules")
            ),
        )
    )

    # STEP 04
    s4_incluster = """oc create ns mcp-test

# 1. HTTPRoute pointing to the in-cluster MCP server Service (created FIRST)
cat <<'EOF' | oc apply -f -
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: mcp-server-one-route
  namespace: mcp-test
  labels:
    mcp-server: 'true'
spec:
  parentRefs:
    - name: mcp-gateway
      namespace: gateway-system
  hostnames:
    - 'server-one.mcp.local'
  rules:
    - matches:
        - path:
            type: PathPrefix
            value: /
      backendRefs:
        - name: mcp-api-key-server
          port: 9090
EOF

# 2. Optional upstream credential Secret (MANDATORY label: mcp.kuadrant.io/secret: "true")
cat <<'EOF' | oc apply -f -
apiVersion: v1
kind: Secret
metadata:
  name: mcp-server-one-secret
  namespace: mcp-test
  labels:
    mcp.kuadrant.io/secret: "true"
type: Opaque
stringData:
  api-key: "<upstream-credential>"
EOF

# 3. MCPServerRegistration (prefix is IMMUTABLE: lowercase, digits, underscores only)
cat <<'EOF' | oc apply -f -
apiVersion: mcp.kuadrant.io/v1
kind: MCPServerRegistration
metadata:
  name: mcp-server-one
  namespace: mcp-test
spec:
  prefix: serverone_
  path: /mcp
  targetRef:
    group: gateway.networking.k8s.io
    kind: HTTPRoute
    name: mcp-server-one-route
    namespace: mcp-test
  credentialRef:
    name: mcp-server-one-secret
    key: api-key
EOF

# 4. Verify READY=True AND non-zero TOOLS count (+ CREDENTIALS populated)
oc get mcpsr -A
oc get mcpsr mcp-server-one -n mcp-test -o yaml"""

    s4_external = """# Registering an external SaaS MCP server requires Istio egress objects first:
# Order: ServiceEntry -> DestinationRule -> HTTPRoute (Hostname) -> Secret -> (AuthPolicy) -> MCPServerRegistration
cat <<'EOF' | oc apply -f -
apiVersion: networking.istio.io/v1beta1
kind: ServiceEntry
metadata:
  name: mcp-external-server
  namespace: mcp-test
spec:
  hosts:
    - api.githubcopilot.com
  ports:
    - number: 443
      name: https
      protocol: HTTPS
  location: MESH_EXTERNAL
  resolution: DNS
---
apiVersion: networking.istio.io/v1beta1
kind: DestinationRule
metadata:
  name: mcp-external-server
  namespace: mcp-test
spec:
  host: api.githubcopilot.com
  trafficPolicy:
    tls:
      mode: SIMPLE
      sni: api.githubcopilot.com
---
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: mcp-external-server
  namespace: mcp-test
spec:
  parentRefs:
    - group: gateway.networking.k8s.io
      kind: Gateway
      name: mcp-gateway
      namespace: gateway-system
  hostnames:
    - external.mcp.local
  rules:
    - matches:
        - path:
            type: PathPrefix
            value: /mcp
      filters:
        - type: URLRewrite
          urlRewrite:
            hostname: api.githubcopilot.com
      backendRefs:
        - name: api.githubcopilot.com
          kind: Hostname
          group: networking.istio.io
          port: 443
---
apiVersion: v1
kind: Secret
metadata:
  name: mcp-backend-auth
  namespace: mcp-test
  labels:
    mcp.kuadrant.io/secret: "true"
type: Opaque
stringData:
  api-key: "<external-api-key>"
---
apiVersion: mcp.kuadrant.io/v1
kind: MCPServerRegistration
metadata:
  name: external-mcp-server
  namespace: mcp-test
spec:
  prefix: extserver_
  targetRef:
    group: gateway.networking.k8s.io
    kind: HTTPRoute
    name: mcp-external-server
    namespace: mcp-test
  credentialRef:
    name: mcp-backend-auth
    key: api-key
EOF

# Note: If the external server uses caller OAuth instead of a static API key,
# omit credentialRef and add a route-level AuthPolicy forwarding request.headers["authorization"]."""

    s4_notes = """
<ul>
  <li><strong>Immutable Prefix Rules:</strong> <code>spec.prefix</code> accepts only lowercase letters, digits, and underscores (starting with a letter/digit) and cannot be edited later—delete and recreate if you need to change it.</li>
  <li><strong>Name = IdP Client ID:</strong> Choose <code>metadata.namespace</code> and <code>metadata.name</code> carefully. When tool-level authorization is enabled in Step 07, the router places <code>&lt;namespace&gt;/&lt;name&gt;</code> in <code>x-mcp-servername</code>, which must match the Keycloak client ID verbatim.</li>
  <li><strong>Mandatory Secret Label:</strong> Without <code>mcp.kuadrant.io/secret: "true"</code>, the discovery controller silently ignores the Secret—leaving the <code>CREDENTIALS</code> column empty with no error event.</li>
  <li><strong><code>READY: True</code> with <code>TOOLS: 0</code> is a Failure:</strong> It means the broker reached the backend but rejected its protocol version/capabilities or hit the wrong <code>spec.path</code> (defaults to <code>/mcp</code>).</li>
</ul>
"""

    parts.append(
        step_section(
            sid="s4",
            step_num="04",
            kicker="Pillar 3 · Server Federation",
            title="Register In-Cluster & External MCP Servers",
            lede="Route each backend and register it with an immutable tool prefix.",
            icon_placeholder="__ICO_STD_CLUSTER__",
            body_html=(
                pt.fold_code("In-Cluster Registration (HTTPRoute + Secret + MCPServerRegistration)", s4_incluster, "YAML + Bash · In-Cluster")
                + pt.fold_code("External SaaS MCP Registration (ServiceEntry + DR + URLRewrite)", s4_external, "YAML · External Egress")
                + pt.fold_note("Prefix Immutability, Secret Label Trap &amp; IdP Naming Convention", s4_notes, kind="warn", hint="4 common traps")
            ),
        )
    )

    # STEP 05
    s5_code = """# Define focused tool & prompt subsets using PREFIXED names from tools/list
cat <<'EOF' | oc apply -f -
apiVersion: mcp.kuadrant.io/v1
kind: MCPVirtualServer
metadata:
  name: dev-tools
  namespace: mcp-system
spec:
  description: "Development and debugging tools"
  tools:
    - serverone_devtool1
    - serverone_headers
---
apiVersion: mcp.kuadrant.io/v1
kind: MCPVirtualServer
metadata:
  name: data-tools
  namespace: mcp-system
spec:
  description: "Data analysis and reporting tools"
  tools:
    - serverone_get_stats
  prompts:
    - serverone_data_summary
EOF

oc get mcpvirtualserver -A

# Compare filtered vs. unfiltered discovery in the same MCP session
curl -s -D /tmp/mcp_hdr -X POST http://mcp.example.com:8001/mcp \\
  -H "Content-Type: application/json" \\
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"verify","version":"1.0.0"}}}' >/dev/null
SID=$(grep -i "^mcp-session-id:" /tmp/mcp_hdr | awk '{print $2}' | tr -d '\\r')

# Filtered: returns only dev-tools entries
curl -s -X POST http://mcp.example.com:8001/mcp \\
  -H "Content-Type: application/json" \\
  -H "mcp-session-id: $SID" \\
  -H "X-Mcp-Virtualserver: mcp-system/dev-tools" \\
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | jq '.result.tools[].name'

# Unfiltered: returns full authorized catalog
curl -s -X POST http://mcp.example.com:8001/mcp \\
  -H "Content-Type: application/json" \\
  -H "mcp-session-id: $SID" \\
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/list"}' | jq '.result.tools[].name'
rm -f /tmp/mcp_hdr"""

    s5_notes = """
<div class="mini-note stop">
  <h5>Discovery Ergonomics Only — Never Access Control</h5>
  <code>MCPVirtualServer</code> changes what <code>tools/list</code> and <code>prompts/list</code> return so LLMs choose cleanly from 5–10 relevant tools instead of 100+. It does <strong>not</strong> block a client from calling an unlisted tool directly—always enforce security via Step 07's <code>AuthPolicy</code> on <code>mcps</code>.
</div>
<p><strong>Intersection Behavior:</strong> When trusted-header filtering (Step 07) is active, the broker applies identity filtering (<code>x-mcp-authorized</code>) first and virtual server filtering (<code>X-Mcp-Virtualserver</code>) second—users see only the <em>overlap</em>. If a tool is missing from a virtual list, check both the CR and the user's Keycloak roles.</p>
"""

    parts.append(
        step_section(
            sid="s5",
            step_num="05",
            kicker="Pillar 3 · Tool Curation",
            title="Create Virtual MCP Servers (MCPVirtualServer)",
            lede="Group tools in an MCPVirtualServer. Select it with the X-Mcp-Virtualserver header.",
            icon_placeholder="__ICO_STD_HIERARCHY__",
            body_html=(
                pt.fold_code("Apply MCPVirtualServer CRs & Test Filtered tools/list", s5_code, "YAML + Bash · Virtual MCP")
                + pt.fold_note("Discovery vs. Authorization &amp; Intersection Semantics", s5_notes, kind="info", hint="Security boundary")
            ),
        )
    )

    # ── PHASE 3: PILLAR 3B (GOVERNANCE, AUTH, AUTHZ & AUDIT) ──────────────────
    parts.append(phase_band("Phase 3 · Pillar 3B", "Authentication, Per-Tool Authorization, Revocation & Audit Trail", "~40 min"))

    # STEP 06
    s6_code = """# 1. Optional: add a listener if Keycloak is exposed through the same Gateway
# oc patch gateway mcp-gateway -n gateway-system --type json -p '[
#   {"op":"add","path":"/spec/listeners/-","value":{
#     "name":"keycloak","hostname":"keycloak.example.com","port":8002,
#     "protocol":"HTTP","allowedRoutes":{"namespaces":{"from":"Selector",
#       "selector":{"matchLabels":{"kubernetes.io/metadata.name":"keycloak"}}}}}}]'

# 2. Configure broker OAuth Protected Resource Metadata (/.well-known/oauth-protected-resource)
oc set env deployment/mcp-gateway -n mcp-system \\
  OAUTH_RESOURCE_NAME="MCP Server" \\
  OAUTH_RESOURCE="http://mcp.example.com:8001/mcp" \\
  OAUTH_AUTHORIZATION_SERVERS="http://keycloak.example.com:8002/realms/mcp" \\
  OAUTH_BEARER_METHODS_SUPPORTED="header" \\
  OAUTH_SCOPES_SUPPORTED="basic,groups,roles,profile"

# 3. Apply JWT AuthPolicy targeting the PUBLIC 'mcp' listener (lives in gateway-system)
cat <<'EOF' | oc apply -f -
apiVersion: kuadrant.io/v1
kind: AuthPolicy
metadata:
  name: mcp-jwt-auth-policy
  namespace: gateway-system
spec:
  targetRef:
    group: gateway.networking.k8s.io
    kind: Gateway
    name: mcp-gateway
    sectionName: mcp
  defaults:
    when:
      - predicate: "!request.path.contains('/.well-known')"
    rules:
      authentication:
        'keycloak':
          jwt:
            issuerUrl: http://keycloak.example.com:8002/realms/mcp
      response:
        unauthenticated:
          code: 401
          headers:
            'WWW-Authenticate':
              value: Bearer resource_metadata=http://mcp.example.com:8001/.well-known/oauth-protected-resource
          body:
            value: |
              {
                "error": "Unauthorized",
                "message": "Authentication required."
              }
EOF"""

    s6_verify = """# 1. Confirm AuthPolicy status is Enforced=True
oc get authpolicy mcp-jwt-auth-policy -n gateway-system \\
  -o jsonpath='{.status.conditions[?(@.type=="Enforced")].status}{"\\n"}'

# 2. Discovery MUST succeed unauthenticated (HTTP 200)
curl -i http://mcp.example.com:8001/.well-known/oauth-protected-resource

# 3. Protected /mcp MUST return HTTP 401 with WWW-Authenticate header
curl -i -X POST http://mcp.example.com:8001/mcp \\
  -H "Content-Type: application/json" \\
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'"""

    s6_notes = """
<ul>
  <li><strong><code>/.well-known</code> Exclusion is Mandatory:</strong> Removing <code>!request.path.contains('/.well-known')</code> blocks unauthenticated OAuth metadata discovery and traps MCP clients in an authentication loop.</li>
  <li><strong><code>OAUTH_RESOURCE</code> Audience Check:</strong> Must match the exact canonical URI clients call (e.g., <code>http://mcp.example.com:8001/mcp</code>) for JWT audience validation.</li>
  <li><strong>Replacing Policies Safely:</strong> Whenever you later replace an <code>AuthPolicy</code> (such as enabling wristbands in Step 07), review the full desired policy with <code>oc diff</code> and update the existing named policy in place.</li>
</ul>
"""

    parts.append(
        step_section(
            sid="s6",
            step_num="06",
            kicker="Pillar 3 · Authentication",
            title="Configure OAuth 2.0 / JWT Authentication on the mcp Listener",
            lede="Require a JWT on the public listener. Keep OAuth discovery open.",
            icon_placeholder="__ICO_STD_GEAR__",
            body_html=(
                pt.fold_code("Configure Broker OAuth Env Vars & Public mcp AuthPolicy", s6_code, "YAML + Bash · AuthN")
                + pt.fold_code("Verify 200 Discovery & 401 Unauthenticated Challenge", s6_verify, "Bash · Verification")
                + pt.fold_note("Auth-Loop Guard, Audience Validation &amp; Policy Replacement Rule", s6_notes, kind="warn", hint="AuthN gotchas")
            ),
        )
    )

    # STEP 07
    s7_cel = """# Expected Keycloak JWT resource_access claim shape (client ID = <namespace>/<name> of MCPSR):
# {
#   "resource_access": {
#     "mcp-test/mcp-server-one": {
#       "roles": ["tool:add", "tool:sum", "prompt:math_tutor"]
#     }
#   }
# }

# Tool & prompt authorization AuthPolicy — MUST target sectionName: mcps (internal listener!)
cat <<'EOF' | oc apply -f -
apiVersion: kuadrant.io/v1
kind: AuthPolicy
metadata:
  name: mcp-tool-auth-policy
  namespace: gateway-system
spec:
  targetRef:
    group: gateway.networking.k8s.io
    kind: Gateway
    name: mcp-gateway
    sectionName: mcps
  rules:
    authentication:
      'sso-server':
        jwt:
          issuerUrl: http://keycloak.example.com:8002/realms/mcp
    authorization:
      'tool-access-check':
        when:
          - predicate: "request.headers.exists(h, h == 'x-mcp-toolname')"
        patternMatching:
          patterns:
            - predicate: |
                ('tool:' + request.headers['x-mcp-toolname']) in
                (has(auth.identity.resource_access) &&
                 auth.identity.resource_access.exists(p, p == request.headers['x-mcp-servername'])
                 ? auth.identity.resource_access[request.headers['x-mcp-servername']].roles : [])
      'prompt-access-check':
        when:
          - predicate: "request.headers.exists(h, h == 'x-mcp-promptname')"
        patternMatching:
          patterns:
            - predicate: |
                ('prompt:' + request.headers['x-mcp-promptname']) in
                (has(auth.identity.resource_access) &&
                 auth.identity.resource_access.exists(p, p == request.headers['x-mcp-servername'])
                 ? auth.identity.resource_access[request.headers['x-mcp-servername']].roles : [])
    response:
      unauthenticated:
        headers:
          'WWW-Authenticate':
            value: Bearer resource_metadata=http://mcp.example.com:8001/.well-known/oauth-protected-resource
        body:
          value: '{"error":"Unauthorized","message":"MCP Access denied: Authentication required."}'
      unauthorized:
        body:
          value: '{"error":"Forbidden","message":"MCP Access denied: Insufficient permissions."}'
EOF

oc get authpolicy mcp-tool-auth-policy -n gateway-system \\
  -o jsonpath='{.status.conditions[?(@.type=="Enforced")].status}{"\\n"}'"""

    s7_wristband = """# Optional Part 2: Hide revoked tools from tools/list using ES256 signed x-mcp-authorized wristband

# 1. Mint ECDSA P-256 keypair (note different Secret keys: key.pem in kuadrant-system vs key in mcp-system!)
openssl ecparam -name prime256v1 -genkey -noout -out private-key.pem
openssl ec -in private-key.pem -pubout -out public-key.pem

oc create secret generic trusted-headers-private-key \\
  --from-file=key.pem=private-key.pem -n kuadrant-system \\
  --dry-run=client -o yaml | oc apply -f -

oc create secret generic trusted-headers-public-key \\
  --from-file=key=public-key.pem -n mcp-system \\
  --dry-run=client -o yaml | oc apply -f -

# 2. Update the optional Keycloak gateway policy in place.
cat <<'EOF' | oc apply -f -
apiVersion: kuadrant.io/v1
kind: AuthPolicy
metadata:
  name: mcp-jwt-auth-policy
  namespace: gateway-system
spec:
  targetRef:
    group: gateway.networking.k8s.io
    kind: Gateway
    name: mcp-gateway
    sectionName: mcp
  when:
    - predicate: "!request.path.contains('/.well-known')"
  rules:
    authentication:
      'keycloak':
        jwt:
          issuerUrl: http://keycloak.example.com:8002/realms/mcp
    authorization:
      'allow-mcp-method':
        patternMatching:
          patterns:
            - predicate: |
                !request.headers.exists(h, h == 'x-mcp-method') ||
                (request.headers['x-mcp-method'] in
                 ["tools/list","prompts/list","initialize","notifications/initialized"])
      'authorized-capabilities':
        opa:
          rego: |
            allow = true
            capabilities = {
              "tools": { server: tools |
                server := object.keys(input.auth.identity.resource_access)[_]
                tools := [substring(r, count("tool:"), -1) |
                  r := input.auth.identity.resource_access[server].roles[_]
                  startswith(r, "tool:") ] },
              "prompts": { server: prompts |
                server := object.keys(input.auth.identity.resource_access)[_]
                prompts := [substring(r, count("prompt:"), -1) |
                  r := input.auth.identity.resource_access[server].roles[_]
                  startswith(r, "prompt:") ] }
            }
          allValues: true
    response:
      success:
        headers:
          x-mcp-authorized:
            wristband:
              issuer: 'authorino'
              customClaims:
                'allowed-capabilities':
                  selector: auth.authorization.authorized-capabilities.capabilities.@tostr
              tokenDuration: 300
              signingKeyRefs:
                - name: trusted-headers-private-key
                  algorithm: ES256
EOF

# 3. Point MCPGatewayExtension at the public key Secret and wait for rollout
oc patch mcpgatewayextension mcp-gateway-one -n mcp-system --type=merge \\
  -p '{"spec":{"trustedHeadersKey":{"secretName":"trusted-headers-public-key"}}}'
oc rollout status deployment/mcp-gateway -n mcp-system --timeout=60s"""

    s7_notes = """
<div class="mini-note stop">
  <h5>Two Silent Traps: Listener Target &amp; Client ID</h5>
  (1) Attaching tool authorization to <code>mcp</code> instead of <code>mcps</code> shows <code>Accepted: True</code> while silently enforcing nothing. (2) Keycloak's client ID must match <code>&lt;namespace&gt;/&lt;name&gt;</code> of the <code>MCPServerRegistration</code> verbatim (what the router puts in <code>x-mcp-servername</code>).
</div>
<ul>
  <li><strong>Revocation Semantics:</strong> Tool revocation happens by removing the role in Keycloak—there is no revoke API on the gateway. Existing JWTs remain valid until expiry; shorten Keycloak's <em>Access Token Lifespan</em> to tighten the revocation window.</li>
  <li><strong>Misleading Denial Message:</strong> Calling a revoked tool currently surfaces <code>transport error: server returned 4xx for initialize POST, likely a legacy SSE server</code>. That is an Authorino CEL authorization denial, not an SSE transport bug.</li>
  <li><strong>Why Wristbands Matter:</strong> Without the ES256 <code>x-mcp-authorized</code> wristband, denied tools still show up in <code>tools/list</code> (and fail when invoked). With wristbands enabled, revoked tools disappear from discovery automatically.</li>
</ul>
"""

    parts.append(
        step_section(
            sid="s7",
            step_num="07",
            kicker="Pillar 3 · Authorization & Revocation",
            title="Enforce Per-Tool CEL/OPA Authorization & Wristband Filtering",
            lede="Apply tool policies to the internal listener. Use signed wristbands to filter tool discovery.",
            icon_placeholder="__ICO_STD_SCALES__",
            body_html=(
                pt.fold_code("1. Internal mcps Listener CEL AuthPolicy (Tool & Prompt AuthZ)", s7_cel, "YAML · CEL AuthZ")
                + pt.fold_code("2. Trusted-Header ES256 Wristband Filtering (Hide Revoked Tools)", s7_wristband, "YAML + Bash · OPA Wristband")
                + pt.fold_note("Silent Listener Trap, Revocation Timing &amp; SSE Denial Message", s7_notes, kind="stop", hint="Critical authz rules")
            ),
        )
    )

    # STEP 08
    s8_otel = """# 1. Enable OpenTelemetry tracing & log export on the MCP Gateway deployment
oc set env deployment/mcp-gateway -n mcp-system \\
  OTEL_EXPORTER_OTLP_ENDPOINT="http://otel-collector.mcp-system.svc.cluster.local:4318" \\
  OTEL_EXPORTER_OTLP_INSECURE="true" \\
  OTEL_SERVICE_NAME="mcp-gateway"

# 2. Inject trustworthy user identity on BOTH 'mcp' AND 'mcps' AuthPolicies
# (Authorino strips any client-supplied x-auth-identity header before injecting)
# Add under spec.rules.response (or spec.defaults.rules.response):
#   success:
#     headers:
#       x-auth-identity:
#         plain:
#           selector: auth.identity.preferred_username
# (Use auth.identity.sub for generic OIDC or auth.identity.email if preferred)"""

    s8_audit = """# 1. Add JSON access-log provider to Istio CR (OpenShift Service Mesh required!)
# WARNING: extensionProviders merge REPLACES the array — preserve any existing providers.
cat <<'EOF'
spec:
  meshConfig:
    extensionProviders:
      - name: mcp-json-access-log
        envoyFileAccessLog:
          path: /dev/stdout
          logFormat:
            labels:
              timestamp: "%START_TIME%"
              method: "%REQ(:METHOD)%"
              path: "%REQ(X-ENVOY-ORIGINAL-PATH?:PATH)%"
              response_code: "%RESPONSE_CODE%"
              request_id: "%REQ(X-REQUEST-ID)%"
              traceparent: "%REQ(TRACEPARENT)%"
              mcp_method: "%REQ(X-MCP-METHOD)%"
              mcp_tool_name: "%REQ(X-MCP-TOOLNAME)%"
              mcp_server_name: "%REQ(X-MCP-SERVERNAME)%"
              mcp_session_id: "%REQ(MCP-SESSION-ID)%"
              mcp_user_id: "%REQ(X-AUTH-IDENTITY)%"
              duration_ms: "%DURATION%"
              upstream_host: "%UPSTREAM_HOST%"
              bytes_sent: "%BYTES_SENT%"
              bytes_received: "%BYTES_RECEIVED%"
EOF

# 2. Scope JSON audit logging strictly to the mcp-gateway pods via Istio Telemetry CR
cat <<'EOF' | oc apply -f -
apiVersion: telemetry.istio.io/v1
kind: Telemetry
metadata:
  name: mcp-audit-logging
  namespace: gateway-system
spec:
  selector:
    matchLabels:
      gateway.networking.k8s.io/gateway-name: mcp-gateway
  accessLogging:
    - providers:
        - name: mcp-json-access-log
EOF

# 3. Inspect structured JSON audit entries from Gateway Envoy pods
oc logs -n gateway-system -l gateway.networking.k8s.io/gateway-name=mcp-gateway --tail=20 | grep mcp_method"""

    s8_notes = """
<div class="mini-note warn">
  <h5>OpenShift Service Mesh Prerequisite for Custom Access Logs</h5>
  Editing <code>MeshConfig.extensionProviders</code> works <strong>only</strong> with OpenShift Service Mesh—if you run the default Ingress Operator Gateway controller, <code>MeshConfig</code> changes are reconciled away. Also preserve any existing OTel providers when patching the array.
</div>
<ul>
  <li><strong>Sample Audit JSON Fields:</strong> Captures <code>mcp_method</code>, <code>mcp_tool_name</code> (post prefix-stripping), <code>mcp_server_name</code>, <code>mcp_session_id</code>, <code>mcp_user_id</code> (or <code>-</code> if unauthenticated), <code>duration_ms</code>, and <code>upstream_host</code>.</li>
  <li><strong>OpenTelemetry Router Spans:</strong> Root span <code>mcp-router.process</code> → <code>mcp-router.route-decision</code> → either <code>mcp-router.broker-passthrough</code> (discovery; broker itself is not instrumented) or <code>mcp-router.tool-call</code> → <code>broker.get-server-info</code> → <code>session-cache.get</code> / <code>session-init</code>. Filter OCP <strong>Observe → Traces</strong> by <code>service.name="mcp-gateway"</code>.</li>
  <li><strong>Missing Traces?</strong> The #1 documented cause is a <code>NetworkPolicy</code> blocking <code>mcp-gateway</code> → collector port <code>4318</code> traffic.</li>
</ul>
"""

    parts.append(
        step_section(
            sid="s8",
            step_num="08",
            kicker="Pillar 3 · Observability & Compliance",
            title="Enable MCP Gateway Audit Trail & OpenTelemetry Tracing",
            lede="Record the caller in gateway access logs and export router traces.",
            icon_placeholder="__ICO_COMP_OBSERVABILITY__",
            body_html=(
                pt.fold_code("1. OTel Exporter Env Vars & x-auth-identity Injection", s8_otel, "Bash + YAML · OTel & Identity")
                + pt.fold_code("2. Istio MeshConfig JSON Provider & Gateway Telemetry CR", s8_audit, "YAML + Bash · Audit Trail")
                + pt.fold_note("Service Mesh Requirement, Router Span Tree &amp; Missing-Trace Fix", s8_notes, kind="info", hint="Audit &amp; OTel reference")
            ),
        )
    )

    # ── PHASE 4: VALIDATION, TEARDOWN & TROUBLESHOOTING ───────────────────────
    parts.append(phase_band("Phase 4 · Validation & Operations", "End-to-End Tool Execution, Troubleshooting & Teardown", "~15 min"))

    # STEP 09
    s9_curl = """# Export a valid Keycloak Bearer JWT for your test user
export MCP_URL="http://mcp.example.com:8001/mcp"
export JWT="<keycloak-access-token>"

# 1. Initialize session (capture mcp-session-id response header)
curl -s -D /tmp/e2e_hdr -X POST "$MCP_URL" \\
  -H "Authorization: Bearer $JWT" \\
  -H "Content-Type: application/json" \\
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"poc-validator","version":"1.0.0"}}}' | jq .

export SID=$(grep -i "^mcp-session-id:" /tmp/e2e_hdr | awk '{print $2}' | tr -d '\\r')
echo "Session ID: $SID"

# 2. List federated tools (optionally filtered by MCPVirtualServer)
curl -s -X POST "$MCP_URL" \\
  -H "Authorization: Bearer $JWT" \\
  -H "Content-Type: application/json" \\
  -H "mcp-session-id: $SID" \\
  -H "X-Mcp-Virtualserver: mcp-system/dev-tools" \\
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}' | jq '.result.tools[].name'

# 3. Execute a prefixed tool call (authorized tool -> 200; revoked tool -> 403/denial)
curl -s -X POST "$MCP_URL" \\
  -H "Authorization: Bearer $JWT" \\
  -H "Content-Type: application/json" \\
  -H "mcp-session-id: $SID" \\
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"serverone_add","arguments":{"a":2,"b":3}}}' | jq .

rm -f /tmp/e2e_hdr"""

    s9_clients = """
<ul>
  <li><strong>MCP Inspector:</strong> Point Streamable HTTP transport at <code>http://mcp.example.com:8001/mcp</code>. Click Connect to trigger automatic OAuth 2.0 discovery via <code>/.well-known/oauth-protected-resource</code>, sign in as a Keycloak user, inspect <strong>Tools → List Tools</strong>, and test both allowed and revoked tool invocations (log out and back in after role changes to obtain a fresh JWT).</li>
  <li><strong>RHOAI 3.5 Gen AI Playground:</strong> Ensure <code>genAiStudio: true</code>, OGX Operator <code>Managed</code>, and a model deployed with <strong>Add as AI asset endpoint</strong> checked plus vLLM tool-calling flags (<code>--enable-auto-tool-choice</code>, <code>--tool-call-parser</code>, absolute <code>--chat-template</code>). Open <strong>Gen AI studio → Playground</strong>, authorize MCP servers under the <strong>MCP</strong> tab, prompt the model to invoke a tool, and inspect <strong>View trace</strong> in MLflow.</li>
</ul>
<div class="mini-note warn">
  <h5>Use the configured servers in the llm Playground</h5>
  Under <strong>Settings → MCP</strong>, select llm-mortgage for automatic gateway authentication or llm-openshift for pod listing. Use your own OpenShift credential for llm-openshift-user. The llm-status entry uses the PoC gateway credential. The tested catalog is
  <code>redhat-ods-applications/gen-ai-aa-mcp-servers</code>. <a href="agent-management-runbook.html#playground-mcp">Open the connection steps, catalog YAML and sample prompts.</a>
</div>
"""

    s9_teardown = """# Reverse-order teardown (clean up governance, gateway, workloads, and DSC flags)
oc delete telemetry mcp-audit-logging -n gateway-system --ignore-not-found
oc delete authpolicy mcp-tool-auth-policy mcp-auth-policy mcp-jwt-auth-policy -n gateway-system --ignore-not-found
oc delete mcpvirtualserver --all -n mcp-system --ignore-not-found
oc delete mcpserverregistration --all -n mcp-test --ignore-not-found
oc delete mcpgatewayextension mcp-gateway-one -n mcp-system --ignore-not-found
oc delete mcpserver --all -n <namespace> --ignore-not-found

# Optional: disable MCP Lifecycle Operator and hide Catalog UI
oc patch datasciencecluster default-dsc --type=merge \\
  -p '{"spec":{"components":{"mcplifecycleoperator":{"managementState":"Removed"}}}}'
oc patch odhdashboardconfig odh-dashboard-config -n redhat-ods-applications \\
  --type=merge -p '{"spec":{"dashboardConfig":{"mcpCatalog":false}}}'

# Confirm all three teardown checks (especially leftover MCPServer CRs)
oc get pods -n redhat-ods-applications -l app.kubernetes.io/name=mcp-lifecycle-operator
oc get datasciencecluster default-dsc -o jsonpath='{.status.installedComponents.mcplifecycleoperator}{"\\n"}'
oc get mcpservers --all-namespaces"""

    parts.append(
        step_section(
            sid="s9",
            step_num="09",
            kicker="Validation & Teardown",
            title="End-to-End Tool Call Validation (curl, Inspector & Playground)",
            lede="Open an authenticated session and call a tool from a client or the Playground.",
            icon_placeholder="__ICO_STD_CHECKLIST__",
            body_html=(
                pt.fold_code("End-to-End Authenticated Protocol Test (curl + jq)", s9_curl, "Bash · E2E Validation")
                + pt.fold_note("MCP Inspector &amp; Gen AI Playground Validation", s9_clients, kind="ok", hint="UI validation &amp; caveats")
                + pt.fold_code("Safe Reverse-Order Teardown & Verification", s9_teardown, "Bash · Cleanup")
            ),
        )
    )

    # ── TROUBLESHOOTING MATRIX ────────────────────────────────────────────────
    ts_rows = [
        ("catalog", "Deploy MCP server button disabled in Catalog UI", "<code>mcplifecycleoperator</code> is still <code>Removed</code> in <code>DataScienceCluster</code>.", "Patch DSC <code>mcplifecycleoperator.managementState=Managed</code>; verify pod in <code>redhat-ods-applications</code>."),
        ("catalog", "<code>MCPServer</code> shows <code>ACCEPTED: True</code>, <code>READY: False</code>", "Workload pod failed to start—often image pull failure on disconnected clusters.", "<code>oc describe mcpserver</code> &amp; pod events; mirror the specific catalog server image (not covered by operator <code>relatedImages</code>)."),
        ("catalog", "Scaling <code>MCPServer</code> replicas does not distribute traffic", "Default Service uses <code>SessionAffinity: ClientIP</code> for stateful sessions.", "Only if server is stateless, patch <code>spec.mcp.stateless: true</code> to switch to <code>SessionAffinity: None</code>."),
        ("gateway", "<code>MCPGatewayExtension</code> timeout / never goes <code>Ready</code>", "Condition reason names the exact issue: <code>ReferenceGrantRequired</code>, <code>SecretNotFound</code>, <code>SecretInvalid</code>, <code>DeploymentNotReady</code>, or <code>InvalidMCPGatewayExtension</code>.", "<code>oc get mcpgatewayextension -n mcp-system -o jsonpath='{.status.conditions[?(@.type==\"Ready\")].reason}'</code>; fix that exact cause."),
        ("gateway", "Second <code>MCPGatewayExtension</code> ignored / conflicted", "One-to-one rule: oldest extension targeting a <code>Gateway</code> wins.", "<code>oc get mcpgatewayextension -A</code>; delete the stale CR or target a separate <code>Gateway</code>."),
        ("gateway", "Unexplained 401s, API key errors, gateway pod memory pressure", "Running deprecated <strong>RHCL 1.4.0</strong>.", "Upgrade Red Hat Connectivity Link to <strong>1.4.1 or later</strong> immediately."),
        ("gateway", "Traffic returns 503 or bypasses MCP router completely", "<code>EnvoyFilter</code> absent or <code>workloadSelector</code> does not match Gateway pods.", "Check <code>oc get envoyfilter -n gateway-system -l app.kubernetes.io/managed-by=mcp-gateway-controller</code> &amp; Gateway pod labels; restart Gateway deployment (never hand-edit EnvoyFilter)."),
        ("registration", "<code>mcpsr</code> shows <code>READY: True</code> but <code>TOOLS: 0</code>", "Broker reached backend but rejected protocol version/capabilities or hit wrong <code>spec.path</code>.", "<code>oc get mcpsr -o yaml</code> and <code>oc logs -n mcp-system -l app.kubernetes.io/name=mcp-gateway</code>; verify <code>spec.path</code> (default <code>/mcp</code>)."),
        ("registration", "<code>CREDENTIALS</code> column empty on <code>oc get mcpsr -A</code>", "Backend Secret is missing mandatory label <code>mcp.kuadrant.io/secret: \"true\"</code>.", "<code>oc label secret &lt;name&gt; -n &lt;ns&gt; mcp.kuadrant.io/secret=true</code>; confirm <code>credentialRef.key</code> matches Secret data key."),
        ("registration", "<code>tools/list</code> returns unprefixed tool names", "Client is hitting the backend MCP server directly instead of the Gateway broker.", "Verify URL/port matches the <code>mcp</code> listener and <code>initialize</code> returns <code>serverInfo.name: \"Kuadrant MCP Gateway\"</code>."),
        ("registration", "502 Bad Gateway / 403 on external SaaS MCP server", "Missing/mismatched Istio <code>ServiceEntry</code>, TLS <code>DestinationRule</code>, or <code>URLRewrite</code> <code>HTTPRoute</code>.", "Verify <code>ServiceEntry</code> &amp; <code>DestinationRule</code> hostnames match exactly and <code>HTTPRoute</code> uses <code>kind: Hostname</code> (<code>networking.istio.io</code>)."),
        ("auth", "OAuth authentication loop; clients never find IdP", "<code>AuthPolicy</code> blocks <code>/.well-known/oauth-protected-resource</code> (returns 401 instead of 200).", "Restore <code>when: [{predicate: \"!request.path.contains('/.well-known')\"}]</code> and confirm <code>200</code> via curl."),
        ("auth", "Authorization configured but every user can call every tool", "Authorization <code>AuthPolicy</code> targets <code>sectionName: mcp</code> instead of <code>mcps</code>, or Keycloak client ID ≠ <code>&lt;ns&gt;/&lt;name&gt;</code>.", "Move tool-level policy to <code>sectionName: mcps</code>; verify <code>Enforced=True</code> and exact client ID match."),
        ("auth", "Revoked tool call returns <code>likely a legacy SSE server</code>", "Misleading error text for an Authorino CEL 4xx authorization denial on <code>tools/call</code>.", "Expected denial—grant role in Keycloak and re-authenticate for a fresh JWT, or configure ES256 wristbands to hide the tool from <code>tools/list</code>."),
        ("auth", "Old AuthPolicy rules remain active after edit / changes ignored", "<code>oc apply</code> merged old and new rules, or <code>kuadrant-operator-controller-manager</code> pod is down.", "Compare the desired policy with the live rules and update the same named policy in place; verify all pods in <code>kuadrant-system</code> (including <code>authorino</code>) are Running."),
        ("observability", "No OTel traces or missing JSON audit log fields", "<code>NetworkPolicy</code> blocks OTLP port <code>4318</code>, or default Ingress controller reconciled away <code>MeshConfig</code>.", "Allow <code>mcp-gateway</code> → collector egress on <code>4318</code>; use OpenShift Service Mesh for <code>envoyFileAccessLog</code> and inject <code>x-auth-identity</code> on both listeners."),
        ("gateway", "<strong>RHOAI 3.6:</strong> MCP gateway tool calls return <code>HTTP 504</code> while registration &amp; discovery succeed", "Lifecycle Operator auto-creates a restrictive ingress <code>NetworkPolicy</code> allowing only the <code>MCPGatewayExtension</code> broker namespace, blocking Gateway data-plane pods in another namespace.", "Set explicit <code>spec.network.ingressFrom</code> peers on the <code>MCPServer</code> CR including the Lifecycle Operator, broker, Gateway data-plane namespace (e.g. <code>gateway-system</code>), and direct clients."),
        ("catalog", "<strong>RHOAI 3.6:</strong> Dashboard blocks <strong>Deploy</strong> on OpenShift MCP server", "RHOAI 3.6 requires an MCP Gateway with guardrails configured before deploying the OpenShift MCP server from the Dashboard UI (CLI deploys are unaffected).", "Configure MCP Gateway guardrails using RHCL 1.5 <code>MCPGateway</code> CRs (note: <code>NemoGuardrails.spec.MCPGatewayConfig</code> is removed in 3.6)."),
        ("gateway", "<strong>RHOAI 3.6 / RHCL 1.5:</strong> <code>mcp-gateway-controller</code> OOM-restarts delay reconciliation", "Known issue on RHOAI 3.6 with RHCL 1.5: controller can run out of memory temporarily during bursts.", "Wait for controller recovery (operations complete after restart); upgrade to RHCL 1.5.1+ and monitor <code>mcp-gateway-controller</code> memory."),
    ]

    ts_trs = "\n".join(
        f'<tr data-cat="{cat}"><td><strong>{sym}</strong></td><td>{cause}</td><td>{fix}</td></tr>'
        for cat, sym, cause, fix in ts_rows
    )

    ts_html = f"""
<div class="filter-bar">
  <input id="tSearch" class="filter-input" type="search" placeholder="Filter symptoms, errors, CRDs, headers (e.g. mcps, 401, TOOLS: 0, EnvoyFilter)...">
  <button type="button" class="fpill active" data-cat="all">All ({len(ts_rows)})</button>
  <button type="button" class="fpill" data-cat="catalog">Catalog &amp; MCPLO</button>
  <button type="button" class="fpill" data-cat="gateway">Gateway</button>
  <button type="button" class="fpill" data-cat="registration">Registration</button>
  <button type="button" class="fpill" data-cat="auth">Auth &amp; AuthZ</button>
  <button type="button" class="fpill" data-cat="observability">Audit &amp; OTel</button>
</div>
<div class="tw">
  <table id="tTable">
    <thead>
      <tr><th style="width:28%">Symptom</th><th style="width:34%">Root Cause</th><th style="width:38%">Diagnostic &amp; Fix</th></tr>
    </thead>
    <tbody>
      {ts_trs}
    </tbody>
  </table>
</div>
"""

    parts.append(
        step_section(
            sid="troubleshoot",
            step_num="",
            kicker="Diagnostics",
            title="Filterable MCP Troubleshooting Matrix",
            lede="Filter by component or search for an error from the gateway.",
            icon_placeholder="__ICO_STD_ALERT__",
            body_html=ts_html,
            track_step=False,
        )
    )

    rhoai36_mcp_notes = """<ul>
  <li><strong>MCP Lifecycle Operator is GA (RHOAI 3.6):</strong> Uses <code>mcp.x-k8s.io/v1beta1</code> with native <code>spec.gateway</code> (<code>provider: kuadrant</code>, <code>configRef</code>) and <code>spec.network.ingressFrom</code>. Auto-creates Deployment, Service, least-privilege NetworkPolicy, and runs MCP handshake verification (<code>Verified=True</code>).</li>
  <li><strong>OpenShift MCP + OpenShift AI MCP (Zero-Token Playground Mode):</strong> Deploy both signed Red Hat servers (<code>openshift-mcp-server-rhel9</code> and <code>odh-rhoai-mcp-rhel9</code>) in read-only ServiceAccount mode (<code>RHOAI_MCP_OIDC_ENABLED=false</code>) and register them in <code>ConfigMap/gen-ai-aa-mcp-servers</code> (<code>redhat-ods-applications</code>) so Gen AI Studio Playground users can invoke cluster &amp; RHOAI tools without entering a bearer token.</li>
  <li><strong>RHCL 1.5.2 MCP Gateway Listener Pattern:</strong> Use a single hostname-less HTTPS listener on <code>Gateway/mcp-gateway</code> paired with <code>MCPGatewayExtension.spec.publicHost</code>, a passthrough <code>Route</code>, and <code>section-name: https</code> + <code>route-hostname</code> in each server's gateway ConfigMap (prevents <code>no matching mcpgatewayextensions for attached listener</code>).</li>
  <li><strong>Feast MCP Server (GA) &amp; Guardrails Migration:</strong> Feast MCP is GA; <code>NemoGuardrails.spec.MCPGatewayConfig</code> is removed in 3.6 (use RHCL 1.5 <code>MCPGateway</code> CRs).</li>
</ul>"""

    rhoai36_mcp_servers = """# 1. Create namespace & RHCL 1.5 Federated MCP Gateway (hostname-less HTTPS listener + passthrough Route)
CLUSTER_DOMAIN=$(oc get ingresses.config/cluster -o jsonpath='{.spec.domain}')
oc new-project mcp-poc || oc project mcp-poc

cat <<EOF | oc apply -f -
apiVersion: cert-manager.io/v1
kind: Issuer
metadata: { name: mcp-selfsigned-issuer, namespace: mcp-poc }
spec: { selfSigned: {} }
---
apiVersion: cert-manager.io/v1
kind: Certificate
metadata: { name: mcp-gateway-tls, namespace: mcp-poc }
spec:
  secretName: mcp-gateway-tls
  dnsNames: ["mcp.${CLUSTER_DOMAIN}", "openshift-mcp.${CLUSTER_DOMAIN}", "rhoai-mcp.${CLUSTER_DOMAIN}"]
  issuerRef: { name: mcp-selfsigned-issuer, kind: Issuer }
---
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata: { name: mcp-gateway, namespace: mcp-poc }
spec:
  gatewayClassName: openshift-default
  listeners:
    - name: https
      protocol: HTTPS
      port: 443
      tls: { mode: Terminate, certificateRefs: [{ name: mcp-gateway-tls }] }
      allowedRoutes: { namespaces: { from: All } }
---
apiVersion: mcp.kuadrant.io/v1alpha1
kind: MCPGatewayExtension
metadata: { name: mcp-poc-gateway, namespace: mcp-poc }
spec:
  publicHost: "mcp.${CLUSTER_DOMAIN}"
  targetRef: { group: gateway.networking.k8s.io, kind: Gateway, name: mcp-gateway, namespace: mcp-poc, sectionName: https }
---
apiVersion: route.openshift.io/v1
kind: Route
metadata: { name: mcp-gateway, namespace: mcp-poc }
spec:
  host: "mcp.${CLUSTER_DOMAIN}"
  to: { kind: Service, name: mcp-gateway-openshift-default }
  port: { targetPort: https }
  tls: { termination: passthrough, insecureEdgeTerminationPolicy: Redirect }
EOF

# 2. Deploy OpenShift MCP Server (v1beta1, read-only, zero-token, prefix: ocp_)
cat <<EOF | oc apply -f -
apiVersion: v1
kind: ServiceAccount
metadata: { name: openshift-mcp-server, namespace: mcp-poc }
---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata: { name: openshift-mcp-server-view }
roleRef: { apiGroup: rbac.authorization.k8s.io, kind: ClusterRole, name: view }
subjects: [{ kind: ServiceAccount, name: openshift-mcp-server, namespace: mcp-poc }]
---
apiVersion: v1
kind: ConfigMap
metadata: { name: openshift-mcp-server-config, namespace: mcp-poc }
data:
  config.toml: |
    log_level = 2
    port = "8080"
    read_only = true
    toolsets = ["core", "config"]
    cluster_auth_mode = "kubeconfig"
---
apiVersion: v1
kind: ConfigMap
metadata: { name: mcp-gateway-config, namespace: mcp-poc }
data:
  extension-name: mcp-poc-gateway
  extension-namespace: mcp-poc
  prefix: ocp_
  route-hostname: "openshift-mcp.${CLUSTER_DOMAIN}"
  section-name: https
---
apiVersion: mcp.x-k8s.io/v1beta1
kind: MCPServer
metadata: { name: openshift-mcp-server, namespace: mcp-poc }
spec:
  source:
    type: ContainerImage
    containerImage:
      ref: registry.redhat.io/openshift-mcp/openshift-mcp-server-rhel9@sha256:a551fd58f7b2a7505a76ba2109ae5a8f031606605490c9c68d60f91f502f6fe5
  config:
    port: 8080
    path: /mcp
    arguments: ["--config", "/etc/openshift-mcp/config.toml"]
    storage:
      - path: /etc/openshift-mcp
        permissions: ReadOnly
        source: { type: ConfigMap, configMap: { name: openshift-mcp-server-config } }
  gateway: { provider: kuadrant, configRef: mcp-gateway-config }
  network:
    ingressFrom:
      - namespaceSelector: { matchLabels: { kubernetes.io/metadata.name: redhat-ods-applications } }
      - namespaceSelector: { matchLabels: { kubernetes.io/metadata.name: mcp-poc } }
      - namespaceSelector: { matchLabels: { kubernetes.io/metadata.name: openshift-ingress } }
      - namespaceSelector: { matchLabels: { kubernetes.io/metadata.name: llm } }
      - namespaceSelector: { matchLabels: { opendatahub.io/dashboard: "true" } }
  runtime:
    replicas: 1
    security: { serviceAccountName: openshift-mcp-server }
    health: { readinessProbe: { tcpSocket: { port: 8080 } } }
EOF

# 3. Deploy Red Hat OpenShift AI MCP Server (v1beta1, read-only, zero-token, prefix: rhoai_)
# Tip: For multi-user OIDC token passthrough instead of zero-token Playground, set RHOAI_MCP_OIDC_ENABLED="true".
cat <<EOF | oc apply -f -
apiVersion: v1
kind: ServiceAccount
metadata: { name: rhoai-mcp-server, namespace: mcp-poc }
---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRole
metadata: { name: rhoai-mcp-server-readonly }
rules:
  - apiGroups: [""]
    resources: ["namespaces","nodes","pods","pods/log","services","events","configmaps","persistentvolumeclaims","serviceaccounts"]
    verbs: ["get","list","watch"]
  - apiGroups: ["apps","project.openshift.io","route.openshift.io","serving.kserve.io","kubeflow.org","trainer.kubeflow.org","datasciencepipelinesapplications.opendatahub.io","modelregistry.opendatahub.io","infrastructure.opendatahub.io","opendatahub.io","datasciencecluster.opendatahub.io","trustyai.opendatahub.io","evalhub.trustyai.opendatahub.io","maas.opendatahub.io","mlflow.opendatahub.io","mcp.x-k8s.io"]
    resources: ["*"]
    verbs: ["get","list","watch"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata: { name: rhoai-mcp-server-readonly }
roleRef: { apiGroup: rbac.authorization.k8s.io, kind: ClusterRole, name: rhoai-mcp-server-readonly }
subjects: [{ kind: ServiceAccount, name: rhoai-mcp-server, namespace: mcp-poc }]
---
apiVersion: v1
kind: ConfigMap
metadata:
  name: rhoai-mcp-service-ca
  namespace: mcp-poc
  annotations: { service.beta.openshift.io/inject-cabundle: "true" }
---
apiVersion: v1
kind: ConfigMap
metadata: { name: rhoai-mcp-gateway-config, namespace: mcp-poc }
data:
  extension-name: mcp-poc-gateway
  extension-namespace: mcp-poc
  prefix: rhoai_
  route-hostname: "rhoai-mcp.${CLUSTER_DOMAIN}"
  section-name: https
---
apiVersion: mcp.x-k8s.io/v1beta1
kind: MCPServer
metadata: { name: rhoai-mcp-server, namespace: mcp-poc }
spec:
  source:
    type: ContainerImage
    containerImage:
      ref: registry.redhat.io/rhoai/odh-rhoai-mcp-rhel9@sha256:9215108a29711d21afd0fc937e5e7a71eaa03e467436a689e562e3d23e5e30c5
  config:
    port: 8000
    path: /mcp
    arguments: ["--transport", "streamable-http"]
    env:
      - { name: RHOAI_MCP_TRANSPORT, value: streamable-http }
      - { name: RHOAI_MCP_HOST, value: 0.0.0.0 }
      - { name: RHOAI_MCP_PORT, value: "8000" }
      - { name: RHOAI_MCP_AUTH_MODE, value: auto }
      - { name: RHOAI_MCP_READ_ONLY_MODE, value: "true" }
      - { name: RHOAI_MCP_ENABLE_DANGEROUS_OPERATIONS, value: "false" }
      - { name: RHOAI_MCP_OIDC_ENABLED, value: "false" }
      - { name: RHOAI_MCP_PLANNER_MODEL_CATALOG_URL, value: "https://model-catalog.rhoai-model-registries.svc:8443" }
      - { name: MODEL_CATALOG_CA_BUNDLE, value: /etc/pki/service-ca/service-ca.crt }
    storage:
      - path: /etc/pki/service-ca
        permissions: ReadOnly
        source: { type: ConfigMap, configMap: { name: rhoai-mcp-service-ca } }
      - path: /tmp
        permissions: ReadWrite
        source: { type: EmptyDir, emptyDir: {} }
  gateway: { provider: kuadrant, configRef: rhoai-mcp-gateway-config }
  network:
    ingressFrom:
      - namespaceSelector: { matchLabels: { kubernetes.io/metadata.name: redhat-ods-applications } }
      - namespaceSelector: { matchLabels: { kubernetes.io/metadata.name: mcp-poc } }
      - namespaceSelector: { matchLabels: { kubernetes.io/metadata.name: openshift-ingress } }
      - namespaceSelector: { matchLabels: { kubernetes.io/metadata.name: llm } }
      - namespaceSelector: { matchLabels: { opendatahub.io/dashboard: "true" } }
  runtime:
    replicas: 1
    security: { serviceAccountName: rhoai-mcp-server }
    health:
      livenessProbe: { httpGet: { path: /health, port: 8000 } }
      readinessProbe: { httpGet: { path: /health, port: 8000 } }
EOF

# 4. Verify BOTH servers report Accepted=True, Available=True, Verified=True, GatewayRegistered=True
oc get mcpserver -n mcp-poc"""

    rhoai36_playground_mcp = """# Register all 3 zero-token MCP endpoints in Gen AI Studio Playground (redhat-ods-applications)
CLUSTER_DOMAIN=$(oc get ingresses.config/cluster -o jsonpath='{.spec.domain}')

cat <<EOF | oc apply -f -
apiVersion: v1
kind: ConfigMap
metadata:
  name: gen-ai-aa-mcp-servers
  namespace: redhat-ods-applications
data:
  OpenShift-MCP-Server: |
    {
      "url": "http://openshift-mcp-server.mcp-poc.svc.cluster.local:8080/mcp",
      "description": "Red Hat OpenShift MCP Server (read-only, no token required). Inspect cluster pods, namespaces, projects, deployments, events, pod logs, and node metrics."
    }
  OpenShift-AI-MCP-Server: |
    {
      "url": "http://rhoai-mcp-server.mcp-poc.svc.cluster.local:8000/mcp",
      "description": "Red Hat OpenShift AI MCP Server (read-only, no token required). Inspect Data Science Projects, KServe/LLMInferenceServices, Workbenches, Pipelines, Model Catalog, and llm-d Planner recommendations."
    }
  Federated-MCP-Gateway: |
    {
      "url": "https://mcp.${CLUSTER_DOMAIN}/mcp",
      "description": "RHCL 1.5 Federated MCP Gateway (no token required). Aggregates OpenShift (ocp_*) and OpenShift AI (rhoai_*) tools behind a single governed MCP endpoint."
    }
EOF

# Playground UI Usage (Zero Token):
# 1. Open RHOAI Dashboard -> Gen AI studio -> AI asset endpoints -> MCP servers (confirm Connected, no lock icon).
# 2. Select OpenShift-MCP-Server and/or OpenShift-AI-MCP-Server -> click "Try in Playground".
# 3. Try prompts:
#    - "List all pods running in the llm namespace and summarize their status."
#    - "List my OpenShift AI Data Science Projects and deployed LLMInferenceServices."
#    - "Recommend a GPU deployment configuration from the Model Catalog using llm-d Planner."

# Optional CLI verification against the federated gateway (no Authorization header needed):
SID=$(curl -skD - -o /dev/null -X POST "https://mcp.${CLUSTER_DOMAIN}/mcp" \\
  -H "Content-Type: application/json" -H "Accept: application/json, text/event-stream" \\
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"poc","version":"1.0"}}}' \\
  | awk -F': ' 'tolower($1)=="mcp-session-id"{gsub(/\\r/,"",$2); print $2}')
curl -sk -X POST "https://mcp.${CLUSTER_DOMAIN}/mcp" \\
  -H "Content-Type: application/json" -H "Accept: application/json, text/event-stream" \\
  -H "Mcp-Session-Id: ${SID}" \\
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'"""

    parts.append(
        step_section(
            sid="rhoai36",
            step_num="",
            kicker="RHOAI 3.6 Upgrades",
            title="OpenShift MCP, OpenShift AI MCP &amp; Zero-Token Playground Setup",
            lede="Deploy OpenShift MCP + OpenShift AI MCP (mcp.x-k8s.io/v1beta1), federate on RHCL 1.5 MCP Gateway, and expose both in Gen AI Studio Playground without requiring any token.",
            icon_placeholder="__ICO_RH_AI__",
            body_html=(
                pt.fold_note("What's New &amp; Changed for MCP in RHOAI 3.6", rhoai36_mcp_notes, kind="info", hint="4 key 3.6 updates")
                + pt.fold_code("YAML &amp; CLI · Deploy RHCL 1.5 Gateway + OpenShift MCP + OpenShift AI MCP (v1beta1)", rhoai36_mcp_servers, "YAML / Bash")
                + pt.fold_code("YAML &amp; CLI · Zero-Token Gen AI Studio Playground Registration (gen-ai-aa-mcp-servers)", rhoai36_playground_mcp, "YAML / Bash")
            ),
            track_step=False,
        )
    )

    # ── SOURCES & REFERENCES ──────────────────────────────────────────────────
    sources_list = """
<ul>
  <li><code>raw/rhoai/3.5/working-with-the-mcp-catalog.md</code> — Official RHOAI 3.5 guide (MCP Gateway prereq, MCPLO enable/disable, Technology Preview limits, Catalog deploy/upgrade/scale/monitor/remove).</li>
  <li><code>wiki/pages/mcp-in-rhoai-overview.md</code>, <code>mcp-gateway.md</code>, <code>mcp-lifecycle-operator.md</code> — Component architecture, gateway comparisons, and version floors.</li>
  <li><code>wiki/pages/enabling-the-mcp-lifecycle-operator.md</code>, <code>deploying-mcp-servers-from-the-catalog.md</code> — RHOAI 3.5 MCPLO and Catalog procedures.</li>
  <li><code>wiki/pages/installing-the-mcp-gateway.md</code>, <code>mcpgatewayextension.md</code> — RHCL 1.4.1+ operator install, dual-listener Gateway synthesis, <code>ReferenceGrant</code>, and status reason table.</li>
  <li><code>wiki/pages/registering-mcp-servers-with-the-gateway.md</code>, <code>registering-external-mcp-servers.md</code>, <code>mcpserverregistration.md</code> — In-cluster and external SaaS federation procedures.</li>
  <li><code>wiki/pages/creating-virtual-mcp-servers.md</code>, <code>mcpvirtualserver.md</code> — <code>MCPVirtualServer</code> discovery curation and intersection behavior.</li>
  <li><code>wiki/pages/configuring-mcp-gateway-authentication.md</code>, <code>configuring-mcp-gateway-authorization.md</code>, <code>revoking-mcp-tool-access.md</code> — OAuth/JWT authn, CEL/OPA per-tool authz on <code>mcps</code>, and ES256 wristband filtering.</li>
  <li><code>wiki/pages/mcp-gateway-audit-trail.md</code> — OpenTelemetry router spans, <code>x-auth-identity</code> injection, and Istio JSON compliance audit logging.</li>
  <li><code>wiki/pages/troubleshooting-mcp-gateway-registration.md</code>, <code>troubleshooting-mcp-gateway-connectivity.md</code>, <code>demo-mcp-tools-end-to-end.md</code> — Full diagnostics and end-to-end demo validation.</li>
</ul>
"""

    parts.append(
        step_section(
            sid="sources",
            step_num="",
            kicker="Provenance",
            title="Documentation",
            lede="See the OpenShift AI and Connectivity Link documentation.",
            icon_placeholder="__ICO_STD_CLI__",
            body_html=pt.fold_note("Full Source List (RHOAI 3.5 &amp; RHCL 1.4.1+)", sources_list, kind="info", hint="17 verified docs"),
            track_step=False,
        )
    )

    return "\n".join(parts)


def main() -> None:
    rail_items = [
        ("arch", "00", "Architecture & Map"),
        ("s1", "01", "Catalog & MCPLO"),
        ("s2", "02", "Deploy MCPServer"),
        ("s3", "03", "Set up the gateway"),
        ("s4", "04", "Register Servers"),
        ("s5", "05", "Virtual MCP Servers"),
        ("s6", "06", "OAuth / JWT AuthN"),
        ("s7", "07", "Tool AuthZ & Revoke"),
        ("s8", "08", "Audit Trail & OTel"),
        ("s9", "09", "E2E Validation"),
        ("rhoai36", "36", "RHOAI 3.6 Updates"),
        ("troubleshoot", "TS", "Troubleshooting"),
        ("sources", "REF", "Sources"),
    ]

    badges_html = (
        '<span class="chip v">MCP Lifecycle Operator GA (RHOAI 3.6)</span>'
        '<span class="chip tp">RHCL 1.5.1+ Gateway · Catalog (TP)</span>'
        '<span class="chip d">Feast MCP GA · NetworkPolicies</span>'
        '<span class="chip dark">~100 min End-to-End</span>'
    )

    out = pt.render_subguide(
        module_id="mcp",
        page_title="03 · MCP Management",
        eyebrow="Red Hat OpenShift AI 3.6 · Red Hat Connectivity Link 1.5.1+ · Module 03",
        h1="MCP Management",
        subtitle='Deploy MCP servers (Lifecycle Operator GA), connect Feast MCP, and govern tools through the gateway.',
        badges_html=badges_html,
        skus=[
            ("ICO_RH_OPENSHIFT", "OpenShift 4.22+"),
            ("ICO_RH_AI", "Red Hat OpenShift AI 3.6.0"),
            ("ICO_RH_CONNECTIVITY_LINK", "Connectivity Link 1.5.1+"),
        ],
        comps=[
            ("ICO_COMP_PLUGIN", "AI Hub MCP Catalog"),
            ("ICO_COMP_OPERATOR", "MCP Lifecycle Operator"),
            ("ICO_COMP_ORCHESTRATOR", "MCP Gateway"),
            ("ICO_COMP_OBSERVABILITY", "Audit & OTel"),
        ],
        verified_html="",
        sections_html=pt.cluster_execution("mcp") + '<p><a href="agent-management-runbook.html#mortgage-3730">Run the Fed Aura mortgage tools through OGX and the MCP gateway</a></p>' + build_sections(),
        rail_items=rail_items,
        out_path=OUT_HTML,
    )

    res = pt.verify_html(out)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
