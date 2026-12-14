#!/usr/bin/env python3
"""Shared Red Hat AI PoC Super Guide builder, branding assets, and verifier.

Follows wiki/pages/applying-red-hat-branding-to-deliverables.md strictly:
- Official Red Hat palette (#EE0000, #151515, #FFFFFF, #F2F2F2, #EBEBEB, #4D4D4F)
- Offline Red Hat Display / Red Hat Text / Red Hat Mono font stacks (zero external CDNs)
- Inline base64 PNG official logos & icons (SKU black-square vs component white-square)
- Minimal text by default: collapsed <details class="fold"> with 1-click Copy on summary bar
- Zero nested <details>, XML-valid interactive SVGs with hover/click inspector bars
- Official Red Hat Fortune 500 closing footer
"""
from __future__ import annotations

import base64
import html as hlib
import json
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from bs4 import BeautifulSoup, Tag

SUPER_DIR = Path(__file__).resolve().parents[1]
BRAND_DIR = SUPER_DIR / "shared/assets"

MODULES_META = [
    {"id": "operators", "label": "00 · Platform & Operators (CLI / YAML)", "href_from_guide": "platform-operators-runbook.html", "href_from_hub": "guides/platform-operators-runbook.html"},
    {"id": "gitops", "label": "G0 · GitOps & Kustomize Repo Guide", "href_from_guide": "gitops-kustomize-runbook.html", "href_from_hub": "guides/gitops-kustomize-runbook.html"},
    {"id": "maas", "label": "01 · MaaS (Models-as-a-Service)", "href_from_guide": "../maas-guide/maas-poc-runbook.html", "href_from_hub": "maas-guide/maas-poc-runbook.html"},
    {"id": "gpu", "label": "02 · GPU Management & Serving", "href_from_guide": "gpu-management-runbook.html", "href_from_hub": "guides/gpu-management-runbook.html"},
    {"id": "mcp", "label": "03 · MCP Management", "href_from_guide": "mcp-management-runbook.html", "href_from_hub": "guides/mcp-management-runbook.html"},
    {"id": "agents", "label": "04 · Agent Management", "href_from_guide": "agent-management-runbook.html", "href_from_hub": "guides/agent-management-runbook.html"},
    {"id": "mlflow", "label": "05 · MLflow & Model Registry", "href_from_guide": "mlflow-runbook.html", "href_from_hub": "guides/mlflow-runbook.html"},
    {"id": "evalhub", "label": "06 · EvalHub & LLM Evaluation", "href_from_guide": "evalhub-runbook.html", "href_from_hub": "guides/evalhub-runbook.html"},
    {"id": "workbenches", "label": "07 · Workbenches & IDEs", "href_from_guide": "workbenches-runbook.html", "href_from_hub": "guides/workbenches-runbook.html"},
    {"id": "external-models", "label": "08 · External Models (OpenAI & Claude)", "href_from_guide": "external-models-runbook.html", "href_from_hub": "guides/external-models-runbook.html"},
]


def load_brand_assets() -> dict[str, str]:
    """Load official Red Hat logos and all 27 core icons as base64 data URIs."""
    assets: dict[str, str] = {}
    for key, rel in [
        ("RH_LOGO_WHITE", "logos/red-hat-logo-white-64h.png"),
        ("RH_LOGO_BLACK", "logos/red-hat-logo-black-64h.png"),
    ]:
        data = (BRAND_DIR / rel).read_bytes()
        assets[key] = "data:image/png;base64," + base64.b64encode(data).decode("ascii")
    for p in sorted((BRAND_DIR / "icons").glob("*.png")):
        key = "ICO_" + p.stem.upper()
        assets[key] = "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode("ascii")
    return assets


SHARED_CSS = r"""
:root{
  --bg:#f2f2f2; --surface:#ffffff; --subtle:#ebebeb; --ink:#151515; --muted:#4d4d4f; --muted-2:#666666;
  --line:#d5d5d5; --line-strong:#b8b8b8;
  --red:#ee0000; --red-deep:#a60000; --red-dark:#5f0000; --red-soft:#fcebeb;
  --ok:#3e8635; --ok-deep:#2e6b24; --ok-soft:#edf7e9;
  --warn:#f0561d; --warn-deep:#b83d10; --warn-soft:#fef0eb;
  --info:#0066cc; --info-soft:#e8f2fc;
  --teal:#0097a7; --teal-soft:#e6f6f8;
  --code-bg:#151515; --code-ink:#f2f2f2;
  --radius:8px;
  --font-display:"Red Hat Display","Overpass",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
  --font-text:"Red Hat Text","Overpass",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
  --font-mono:"Red Hat Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
}
:root[data-theme="dark"]{
  --bg:#151515; --surface:#1f1f1f; --subtle:#292929; --ink:#ffffff; --muted:#c7c7c7; --muted-2:#9e9e9e;
  --line:#383838; --line-strong:#525252;
  --red:#ee0000; --red-deep:#f56e6e; --red-soft:#361212;
  --ok:#63993d; --ok-deep:#8bc163; --ok-soft:#162914;
  --warn:#f0561d; --warn-deep:#f48157; --warn-soft:#341a10;
  --info:#73bcf7; --info-soft:#10253a;
  --teal:#4dd0e1; --teal-soft:#102d33;
  --code-bg:#0d0d0d; --code-ink:#f2f2f2;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.6 var(--font-text);-webkit-font-smoothing:antialiased}
a{color:var(--red-deep);text-decoration:none}
a:hover{text-decoration:underline}
code{font-family:var(--font-mono);font-size:.86em;background:var(--subtle);padding:1px 5px;border-radius:4px;color:var(--ink)}
pre code{background:none;padding:0;color:inherit;font-size:12.5px}

/* Sticky Red Hat Topbar */
.topbar{position:sticky;top:0;z-index:100;background:#151515;color:#fff;border-bottom:2px solid var(--red);height:56px;display:flex;align-items:center;justify-content:space-between;padding:0 20px;gap:12px}
.tb-left{display:flex;align-items:center;gap:14px;min-width:0}
.tb-logo{height:26px;width:auto;display:block;flex-shrink:0}
.tb-sep{width:1px;height:22px;background:#3a3a3a;flex-shrink:0}
.tb-hub{display:inline-flex;align-items:center;gap:6px;background:#262626;color:#fff;border:1px solid #444;border-radius:5px;padding:4px 10px;font:600 12px/1.2 var(--font-display);text-decoration:none;white-space:nowrap}
.tb-hub:hover{border-color:var(--red);background:#333;text-decoration:none}
.tb-title{font:700 14px/1.2 var(--font-display);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:#fff}
.tb-right{display:flex;align-items:center;gap:8px;flex-shrink:0}
.tb-select{background:#242424;color:#fff;border:1px solid #444;border-radius:5px;padding:4px 8px;font:500 12px var(--font-text);max-width:210px;cursor:pointer}
.tb-btn{background:#242424;color:#fff;border:1px solid #444;border-radius:5px;padding:5px 10px;font:600 12px var(--font-display);cursor:pointer;white-space:nowrap}
.tb-btn:hover{border-color:var(--red);background:#303030}
.tb-prog{display:flex;align-items:center;gap:6px;font:600 11.5px var(--font-mono);color:#c7c7c7}
.tb-bar{width:64px;height:6px;background:#333;border-radius:3px;overflow:hidden}
.tb-fill{height:100%;width:0%;background:var(--red);transition:width .25s ease}

/* Layout Shell */
.shell{max-width:1340px;margin:0 auto;display:grid;grid-template-columns:236px minmax(0,1fr);gap:24px;padding:24px 20px 48px}
.rail{position:sticky;top:76px;align-self:start;max-height:calc(100vh - 96px);overflow-y:auto;background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:14px 12px}
.rail-title{font:700 10.5px/1.2 var(--font-display);text-transform:uppercase;letter-spacing:.08em;color:var(--muted);border-left:3px solid var(--red);padding-left:8px;margin:0 0 10px}
.rail a{display:flex;align-items:center;gap:8px;padding:6px 8px;border-radius:5px;font:500 13px/1.3 var(--font-text);color:var(--muted);text-decoration:none;margin-bottom:2px}
.rail a:hover,.rail a.active{background:var(--red-soft);color:var(--red-deep);font-weight:600}
.rail .rnum{font:700 11px var(--font-mono);color:var(--red);min-width:20px}
.rail .rdone{margin-left:auto;color:var(--ok);font-weight:700;font-size:12px;opacity:0}
.rail a.done .rdone{opacity:1}
.main{min-width:0}

/* Keynote Hero Banner */
.mast{background:#151515;color:#fff;border-radius:var(--radius);border-left:4px solid var(--red);padding:12px 18px;margin-bottom:12px}
.mast-eye{display:inline-flex;align-items:center;gap:8px;font:700 11px/1.2 var(--font-display);letter-spacing:.1em;text-transform:uppercase;color:#f56e6e;border-left:2px solid var(--red);padding-left:8px;margin-bottom:10px}
.mast h1{font:650 clamp(20px,2.1vw,26px)/1.18 var(--font-display);margin:0;color:#fff;letter-spacing:-.01em}
.mast-sub{color:#dedede;font-size:14px;margin:4px 0 0;max-width:780px}
.mast-meta{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:16px}
.chip{display:inline-flex;align-items:center;gap:4px;font:700 10.5px/1.2 var(--font-mono);text-transform:uppercase;padding:3px 8px;border-radius:4px;letter-spacing:.03em}
.chip.v{background:var(--ok-soft);color:var(--ok-deep);border:1px solid var(--ok)}
.chip.d{background:var(--info-soft);color:var(--info);border:1px solid var(--info)}
.chip.tp{background:var(--warn-soft);color:var(--warn-deep);border:1px solid var(--warn)}
.chip.dark{background:#262626;color:#e0e0e0;border:1px solid #444}
.stack-strip{display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding-top:12px;border-top:1px solid #2e2e2e}
.stack-grp{display:flex;align-items:center;gap:8px;background:#1f1f1f;border:1px solid #333;border-radius:6px;padding:6px 10px}
.stack-lbl{font:700 10px var(--font-display);text-transform:uppercase;letter-spacing:.06em;color:#9e9e9e;margin-right:2px}
.sku-badge{display:inline-flex;align-items:center;gap:6px;background:#0a0a0a;border:1px solid #444;border-radius:4px;padding:3px 7px;font:600 11.5px var(--font-display);color:#fff}
.comp-badge{display:inline-flex;align-items:center;gap:6px;background:#ffffff;border:1px solid #d5d5d5;border-radius:4px;padding:3px 7px;font:600 11.5px var(--font-display);color:#151515}
.rh-ico{display:inline-block;object-fit:contain;vertical-align:middle}
.rh-ico.s18{width:18px;height:18px}
.rh-ico.s20{width:20px;height:20px}
.rh-ico.s24{width:24px;height:24px}

.module-platform{margin-top:6px;font-size:12px;color:#d5d5d5}
.module-platform summary{cursor:pointer;width:fit-content}
.module-platform[open] .mast-meta{margin:8px 0}
/* Phase Band */
.phase-band{background:#151515;color:#fff;border-left:4px solid var(--red);border-radius:6px;padding:10px 16px;margin:26px 0 14px;display:flex;align-items:center;justify-content:space-between;gap:12px}
.phase-band .pk{font:700 10px var(--font-display);text-transform:uppercase;letter-spacing:.1em;color:#f56e6e}
.phase-band .pt{font:700 15px var(--font-display);color:#fff}
.phase-band .pd{font:600 11.5px var(--font-mono);color:#c7c7c7;background:#262626;padding:3px 8px;border-radius:4px}

/* Sections */
section{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:20px 22px;margin-bottom:16px}
.sec-head{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:10px;padding-bottom:10px;border-bottom:1px solid var(--line)}
.sec-title-box{display:flex;align-items:center;gap:12px;min-width:0}
.sec-ico{width:36px;height:36px;border-radius:6px;background:var(--subtle);border:1px solid var(--line);display:flex;align-items:center;justify-content:center;flex-shrink:0}
.sec-kicker{font:700 10.5px/1.2 var(--font-display);text-transform:uppercase;letter-spacing:.08em;color:var(--red-deep);border-left:3px solid var(--red);padding-left:7px;margin-bottom:2px}
section h2{font:700 19px/1.25 var(--font-display);margin:0;color:var(--ink)}
.lede{color:var(--muted);margin:0 0 14px;font-size:14px}
.check-pill{display:inline-flex;align-items:center;gap:6px;font:600 12px var(--font-display);color:var(--muted);background:var(--subtle);border:1px solid var(--line);border-radius:999px;padding:4px 10px;cursor:pointer;white-space:nowrap;user-select:none}
.check-pill input{accent-color:var(--ok);cursor:pointer}
.check-pill.checked{background:var(--ok-soft);border-color:var(--ok);color:var(--ok-deep)}

/* Interactive Architecture Diagram */
.arch-card{background:var(--bg);border:1px solid var(--line);border-radius:var(--radius);padding:12px;margin:12px 0 16px}
.arch-head{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px;gap:8px}
.arch-head h4{margin:0;font:700 12px var(--font-display);text-transform:uppercase;letter-spacing:.07em;color:var(--ink);border-left:3px solid var(--red);padding-left:8px}
.arch-hint{font:500 11.5px var(--font-text);color:var(--muted)}
.arch-svg-wrap{background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:6px;overflow-x:auto}
.arch-svg-wrap svg{display:block;width:100%;height:auto;min-width:680px}
.arch-node{cursor:pointer;transition:opacity .15s ease}
.arch-node:hover rect,.arch-node.active rect{stroke:var(--red)!important;stroke-width:2.2!important}
.arch-inspector{margin-top:8px;background:#151515;color:#f2f2f2;border-left:3px solid var(--red);border-radius:5px;padding:9px 12px;font-size:12.5px;display:flex;flex-wrap:wrap;gap:6px 12px;align-items:baseline;min-height:40px}
.arch-inspector .ai-t{font:700 12.5px var(--font-display);color:#fff}
.arch-inspector .ai-s{font:600 11px var(--font-mono);color:#f56e6e}
.arch-inspector .ai-d{color:#d5d5d5;flex:1 1 320px}

/* Collapsed Drawers (Minimal Text Default, Zero Nesting) */
details.fold{border:1px solid var(--line);border-radius:6px;background:var(--surface);margin:10px 0;overflow:hidden}
details.fold.ok{border-left:3px solid var(--ok)}
details.fold.stop{border-left:3px solid var(--red)}
details.fold.warn{border-left:3px solid var(--warn)}
details.fold.info{border-left:3px solid var(--info)}
details.fold.code-fold{border-left:3px solid var(--red);background:var(--code-bg);color:var(--code-ink);border-color:#2e2e2e}
details.fold>summary{list-style:none;cursor:pointer;padding:9px 13px;display:flex;align-items:center;justify-content:space-between;gap:10px;font:600 13px/1.3 var(--font-display);user-select:none}
details.fold>summary::-webkit-details-marker{display:none}
details.fold>summary:hover{background:rgba(238,0,0,.04)}
details.fold.code-fold>summary{background:#1d1d1d;color:#f2f2f2;font-family:var(--font-mono);font-size:12px}
details.fold.code-fold>summary:hover{background:#252525}
.s-left{display:flex;align-items:center;gap:8px;min-width:0}
.chev{display:inline-block;transition:transform .15s ease;color:var(--red);font-size:12px}
details.fold[open]>summary .chev{transform:rotate(90deg)}
.s-right{display:flex;align-items:center;gap:8px;flex-shrink:0}
.s-hint{font:500 11px var(--font-mono);color:var(--muted-2)}
details.fold.code-fold .s-hint{color:#9e9e9e}
.fold-body{padding:12px 14px;border-top:1px solid var(--line);font-size:13.5px}
details.fold.code-fold .fold-body{padding:0;border-top:1px solid #2e2e2e}
.mini-note{background:var(--subtle);border-left:3px solid var(--info);border-radius:4px;padding:8px 11px;margin:8px 0;font-size:13px}
.mini-note.warn{border-left-color:var(--warn);background:var(--warn-soft)}
.mini-note.stop{border-left-color:var(--red);background:var(--red-soft)}
.mini-note.ok{border-left-color:var(--ok);background:var(--ok-soft)}
.mini-note h5{margin:0 0 4px;font:700 12.5px var(--font-display)}

/* Code Blocks, Syntax Highlighting & Copy */
.code{background:var(--code-bg);color:var(--code-ink);border-radius:6px;border-left:3px solid var(--red);margin:10px 0;overflow:hidden}
.code-head{background:#1f1f1f;padding:6px 12px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #2e2e2e;gap:8px}
.code-label{font:600 11.5px var(--font-mono);color:#c7c7c7}
pre{margin:0;padding:12px 14px;overflow-x:auto;font:12.5px/1.6 var(--font-mono);color:var(--code-ink);tab-size:2}
.copy-btn{background:#2d2d2d;color:#fff;border:1px solid #4a4a4a;border-radius:4px;padding:3px 9px;font:600 11px var(--font-display);cursor:pointer}
.copy-btn:hover{border-color:var(--red);background:#3a3a3a}
.copy-btn.copied{background:var(--ok);border-color:var(--ok);color:#fff}

/* Language-Coded Drawer Accents & Badges */
.lang-badge{display:inline-flex;align-items:center;font:700 10px/1 var(--font-mono);text-transform:uppercase;letter-spacing:.05em;padding:3px 6px;border-radius:3px;flex-shrink:0}
.lang-badge.yaml{background:#e8f2fc;color:#004c99;border:1px solid #9ec5ef}
.lang-badge.bash{background:#fcebeb;color:#a60000;border:1px solid #f0a8a8}
.lang-badge.json{background:#fef0eb;color:#b83d10;border:1px solid #f5beaa}
.lang-badge.python{background:#edf7e9;color:#2e6b24;border:1px solid #a9d6a0}
.lang-badge.text{background:var(--subtle);color:var(--muted);border:1px solid var(--line)}
:root[data-theme="dark"] .lang-badge.yaml{background:#10253a;color:#79c0ff;border-color:#264f78}
:root[data-theme="dark"] .lang-badge.bash{background:#361212;color:#ff7b72;border-color:#6b2626}
:root[data-theme="dark"] .lang-badge.json{background:#341a10;color:#ffa657;border-color:#6e3820}
:root[data-theme="dark"] .lang-badge.python{background:#162914;color:#7ee787;border-color:#2e5c29}
details.fold.code-fold.lang-yaml,.code.lang-yaml{border-left:3.5px solid #0066cc!important}
details.fold.code-fold.lang-bash,.code.lang-bash{border-left:3.5px solid #ee0000!important}
details.fold.code-fold.lang-json,.code.lang-json{border-left:3.5px solid #f0561d!important}
details.fold.code-fold.lang-python,.code.lang-python{border-left:3.5px solid #3e8635!important}

/* Syntax Token Colors — Light Surface (WCAG AA) */
:root:not([data-theme="dark"]) .hl-com{color:#6a737d;font-style:italic}
:root:not([data-theme="dark"]) .hl-sep{color:#ee0000;font-weight:700}
:root:not([data-theme="dark"]) .hl-k8s{color:#a60000;font-weight:700}
:root:not([data-theme="dark"]) .hl-key{color:#0052a3;font-weight:600}
:root:not([data-theme="dark"]) .hl-str{color:#1d6f2e}
:root:not([data-theme="dark"]) .hl-num{color:#b83d10}
:root:not([data-theme="dark"]) .hl-bool{color:#7b2cbf;font-weight:600}
:root:not([data-theme="dark"]) .hl-cmd{color:#a60000;font-weight:700}
:root:not([data-theme="dark"]) .hl-sub{color:#0052a3;font-weight:600}
:root:not([data-theme="dark"]) .hl-flg{color:#006d77}
:root:not([data-theme="dark"]) .hl-var{color:#b83d10;font-weight:600}
:root:not([data-theme="dark"]) .hl-dash{color:#ee0000;font-weight:700}
:root:not([data-theme="dark"]) .hl-ok{color:#2e6b24;font-weight:700}
:root:not([data-theme="dark"]) .hl-warn{color:#b83d10;font-weight:700}

/* Syntax Token Colors — Dark Surface (WCAG AA) */
:root[data-theme="dark"] .hl-com{color:#8b949e;font-style:italic}
:root[data-theme="dark"] .hl-sep{color:#f56e6e;font-weight:700}
:root[data-theme="dark"] .hl-k8s{color:#ff7b72;font-weight:700}
:root[data-theme="dark"] .hl-key{color:#79c0ff;font-weight:600}
:root[data-theme="dark"] .hl-str{color:#7ee787}
:root[data-theme="dark"] .hl-num{color:#ffa657}
:root[data-theme="dark"] .hl-bool{color:#d2a8ff;font-weight:600}
:root[data-theme="dark"] .hl-cmd{color:#ff7b72;font-weight:700}
:root[data-theme="dark"] .hl-sub{color:#79c0ff;font-weight:600}
:root[data-theme="dark"] .hl-flg{color:#56d4dd}
:root[data-theme="dark"] .hl-var{color:#ffa657;font-weight:600}
:root[data-theme="dark"] .hl-dash{color:#f56e6e;font-weight:700}
:root[data-theme="dark"] .hl-ok{color:#7ee787;font-weight:700}
:root[data-theme="dark"] .hl-warn{color:#ffa657;font-weight:700}

@media (max-width:720px){.stack-grp{max-width:100%;flex-wrap:wrap}.stack-strip{min-width:0}}

/* The Red Hat Labs light palette for reading surfaces. */
:root:not([data-theme="dark"]) {--code-bg:#f6f7f9;--code-ink:#151515}
:root:not([data-theme="dark"]) .rail {background:#f2f2f2}
:root:not([data-theme="dark"]) .rail a.active {background:#fff}
:root:not([data-theme="dark"]) details.code-fold {border:1px solid #d0d5dd;border-left:3.5px solid #707070}
:root:not([data-theme="dark"]) details.code-fold > summary,
:root:not([data-theme="dark"]) .code-head {background:#eef0f3;color:#151515}
:root:not([data-theme="dark"]) details.code-fold > summary:hover {background:#e3e6eb}
:root:not([data-theme="dark"]) .code-label,
:root:not([data-theme="dark"]) details.code-fold .s-hint {color:#4d4d4d}
:root:not([data-theme="dark"]) pre {background:#f6f7f9;color:#151515}
:root:not([data-theme="dark"]) .code-head,
:root:not([data-theme="dark"]) details.code-fold .fold-body {border-color:#d0d5dd}
:root:not([data-theme="dark"]) .copy-btn:not(.copied) {color:#151515;background:#fff;border-color:#707070}
.attention {position:relative;padding:10px 14px 10px 40px;background:var(--subtle);border-left:3px solid var(--red);border-radius:4px}
.attention::before {content:"!";position:absolute;left:12px;top:12px;border:1.5px solid var(--red-deep);border-radius:50%;width:16px;height:16px;text-align:center;font:700 12px/16px var(--font-display);color:var(--red-deep)}
.attention strong {display:block}

/* Clean Print / PDF Output */
@media print{
  .topbar,.rail,.copy-btn,.check-pill,#toggleAllFolds,#themeToggle{display:none!important}
  .shell{display:block;padding:0;max-width:none}
  body{background:#fff!important;color:#151515!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}
  pre{white-space:pre-wrap;word-break:break-word;border:1px solid #d5d5d5}
  section{break-inside:avoid;box-shadow:none}
}

/* Tabs */
.tabs{margin:12px 0;border:1px solid var(--line);border-radius:6px;overflow:hidden;background:var(--surface)}
.tab-bar{display:flex;flex-wrap:wrap;background:var(--subtle);border-bottom:1px solid var(--line);padding:4px 6px;gap:4px}
.tab-btn{background:transparent;border:none;border-radius:4px;padding:6px 11px;font:600 12.5px var(--font-display);color:var(--muted);cursor:pointer}
.tab-btn.active{background:var(--surface);color:var(--red-deep);box-shadow:0 1px 2px rgba(0,0,0,.08);border-bottom:2px solid var(--red)}
.tab-panel{display:none;padding:12px}
.tab-panel.active{display:block}

/* Tables & Filter Bar */
.tw{overflow-x:auto;margin:10px 0;border:1px solid var(--line);border-radius:6px}
table{width:100%;border-collapse:collapse;font-size:13px;background:var(--surface)}
th{text-align:left;background:var(--subtle);font:700 11.5px var(--font-display);text-transform:uppercase;letter-spacing:.04em;color:var(--muted);padding:8px 10px;border-bottom:1px solid var(--line)}
td{padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}
tr:last-child td{border-bottom:none}
.filter-bar,.fbar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:8px 0 10px}
.filter-input,.fbar input[type="search"]{flex:1 1 200px;padding:6px 10px;border:1px solid var(--line);border-radius:5px;background:var(--surface);color:var(--ink);font:13px var(--font-text)}
.fpill{background:var(--subtle);border:1px solid var(--line);color:var(--muted);border-radius:999px;padding:4px 10px;font:600 11.5px var(--font-display);cursor:pointer}
.fpill.active{background:var(--red);border-color:var(--red);color:#fff}
.fold-body .tw{margin:0}
.fold-body > table{border:1px solid var(--line);border-radius:6px;overflow:hidden}
.fold-body > p:first-child{margin-top:0}
.fold-body > p:last-child,.fold-body > ul:last-child,.fold-body > ol:last-child{margin-bottom:0}

/* Quick Map Grid */
.map-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:8px;margin:12px 0}
.map-tile{display:flex;align-items:center;gap:9px;padding:9px 11px;background:var(--bg);border:1px solid var(--line);border-radius:6px;text-decoration:none;color:var(--ink);font-size:13px}
.map-tile:hover{border-color:var(--red);background:var(--red-soft);text-decoration:none}
.map-tile .mn{font:700 11px var(--font-mono);color:var(--red);background:var(--surface);border:1px solid var(--line);border-radius:4px;padding:2px 6px}

/* Corporate Red Hat Footer */
.rh-footer{background:#151515;color:#c7c7c7;border-top:3px solid var(--red);padding:26px 24px;margin-top:36px}
.rh-footer-in{max-width:1300px;margin:0 auto;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px}
.rh-footer p{margin:0;font-size:12px;max-width:760px;line-height:1.5;color:#b8b8b8}
.rh-footer .fmeta{font:600 11px var(--font-mono);color:#8a8a8a;margin-top:6px}

@media (max-width:960px){
  .shell{grid-template-columns:1fr;padding:16px 12px}
  .rail{position:static;max-height:none}
  .tb-select,.tb-title{display:none}
}
"""

SHARED_JS = r"""
(function(){
  const MOD_ID = document.body.dataset.module || "module";
  const STORE_KEY = "rh_ai_poc_v1_" + MOD_ID;
  const THEME_KEY = "rh_ai_poc_theme";

  // Theme toggle
  const savedTheme = localStorage.getItem(THEME_KEY);
  if (savedTheme === "dark") document.documentElement.setAttribute("data-theme", "dark");
  const tBtn = document.getElementById("themeToggle");
  if (tBtn) {
    tBtn.addEventListener("click", () => {
      const dark = document.documentElement.getAttribute("data-theme") === "dark";
      document.documentElement.setAttribute("data-theme", dark ? "light" : "dark");
      localStorage.setItem(THEME_KEY, dark ? "light" : "dark");
    });
  }

  // Expand / Collapse all
  const expBtn = document.getElementById("toggleAllFolds");
  if (expBtn) {
    expBtn.addEventListener("click", () => {
      const all = Array.from(document.querySelectorAll("details.fold"));
      const anyClosed = all.some(d => !d.open);
      all.forEach(d => d.open = anyClosed);
      expBtn.textContent = anyClosed ? "Collapse all" : "Expand all";
    });
  }

  // Module switcher
  const sel = document.getElementById("modSwitcher");
  if (sel) {
    sel.addEventListener("change", () => {
      if (sel.value) window.location.href = sel.value;
    });
  }

  // Step progress persistence (shared with Hub)
  function loadState(){
    try { return JSON.parse(localStorage.getItem(STORE_KEY) || "{}"); } catch(e){ return {}; }
  }
  function updateProgress(){
    const checks = Array.from(document.querySelectorAll("section[data-step] .check-pill input"));
    const state = loadState();
    let done = 0;
    checks.forEach(cb => {
      const sec = cb.closest("section[data-step]");
      const sid = sec.dataset.step;
      if (cb.checked) done++;
      cb.closest(".check-pill").classList.toggle("checked", cb.checked);
      const link = document.querySelector('.rail a[href="#' + sec.id + '"]');
      if (link) link.classList.toggle("done", cb.checked);
      state[sid] = cb.checked;
    });
    const pct = checks.length ? Math.round((done / checks.length) * 100) : 0;
    const fill = document.getElementById("progFill");
    const txt = document.getElementById("progText");
    if (fill) fill.style.width = pct + "%";
    if (txt) txt.textContent = done + "/" + checks.length;
    localStorage.setItem(STORE_KEY, JSON.stringify({steps: state, done: done, total: checks.length, pct: pct}));
  }
  const init = loadState();
  const savedSteps = init.steps || {};
  document.querySelectorAll("section[data-step] .check-pill input").forEach(cb => {
    const sid = cb.closest("section[data-step]").dataset.step;
    if (savedSteps[sid]) cb.checked = true;
    cb.addEventListener("change", updateProgress);
  });
  updateProgress();

  // Copy buttons (works inside collapsed summary or open code blocks; uses textContent for byte-exact raw text)
  document.querySelectorAll(".copy-btn").forEach(btn => {
    btn.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      const target = btn.closest("details.code-fold") || btn.closest(".code");
      const codeEl = target ? target.querySelector("pre code") : null;
      if (!codeEl) return;
      navigator.clipboard.writeText(codeEl.textContent).then(() => {
        const old = btn.textContent;
        btn.textContent = "Copied";
        btn.classList.add("copied");
        setTimeout(() => { btn.textContent = old; btn.classList.remove("copied"); }, 1400);
      });
    });
  });

  // Lightweight live Bash highlighter for dynamic widgets (e.g. Channel Picker)
  window.rhHighlightBash = function(raw) {
    const esc = s => s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
    return raw.split("\n").map(line => {
      if (/^\s*#/.test(line)) return '<span class="hl-com">' + esc(line) + '</span>';
      return esc(line)
        .replace(/^(\s*)(export)\b/, '$1<span class="hl-cmd">$2</span>')
        .replace(/([A-Z0-9_]+)(=)/g, '<span class="hl-var">$1</span>$2')
        .replace(/(&quot;[^&]*?&quot;|"[^"]*?")/g, '<span class="hl-str">$1</span>');
    }).join("\n");
  };

  // Tabs
  document.querySelectorAll(".tabs").forEach(tabs => {
    tabs.querySelectorAll(".tab-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        const id = btn.dataset.tab;
        tabs.querySelectorAll(".tab-btn").forEach(b => b.classList.toggle("active", b === btn));
        tabs.querySelectorAll(".tab-panel").forEach(p => p.classList.toggle("active", p.dataset.panel === id));
      });
    });
  });

  // Interactive SVG inspector
  document.querySelectorAll(".arch-card").forEach(card => {
    const insp = card.querySelector(".arch-inspector");
    if (!insp) return;
    const nodes = card.querySelectorAll(".arch-node");
    function show(n){
      nodes.forEach(x => x.classList.toggle("active", x === n));
      insp.innerHTML =
        '<span class="ai-t">' + (n.dataset.title || "") + '</span>' +
        (n.dataset.sub ? '<span class="ai-s">' + n.dataset.sub + '</span>' : '') +
        '<span class="ai-d">' + (n.dataset.tip || "") + '</span>';
    }
    nodes.forEach(n => {
      n.addEventListener("mouseenter", () => show(n));
      n.addEventListener("click", () => show(n));
    });
  });

  // Troubleshooting filter
  const tSearch = document.getElementById("tSearch");
  const tRows = Array.from(document.querySelectorAll("#tTable tbody tr"));
  let activeCat = "all";
  function applyFilter(){
    const q = (tSearch ? tSearch.value : "").trim().toLowerCase();
    tRows.forEach(r => {
      const catOk = activeCat === "all" || r.dataset.cat === activeCat;
      const txtOk = !q || r.innerText.toLowerCase().includes(q);
      r.style.display = (catOk && txtOk) ? "" : "none";
    });
  }
  if (tSearch) tSearch.addEventListener("input", applyFilter);
  document.querySelectorAll(".fpill").forEach(p => {
    p.addEventListener("click", () => {
      activeCat = p.dataset.cat || "all";
      document.querySelectorAll(".fpill").forEach(x => x.classList.toggle("active", x === p));
      applyFilter();
    });
  });
})();
"""


def cluster_execution(module_id: str) -> str:
    registry = json.loads((SUPER_DIR / "registry.json").read_text())
    module = next(m for m in registry["modules"] if m["id"] == module_id)
    files = " · ".join(
        f'<a href="../manifests/{hlib.escape(f)}">{hlib.escape(f)}</a>' for f in module["clusterFiles"]
    )
    if script := module.get("verificationScript"):
        files += f' · <a href="../scripts/{hlib.escape(script)}">{hlib.escape(script)}</a>'
    return (
        '<section id="cluster-execution"><div class="sec-kicker">Quick start</div>'
        f'<h2>{hlib.escape(module["shortTitle"])}</h2>'
        '<p class="lede">Run from <code>super-guide</code> with <code>oc</code>, <code>jq</code>, and <code>curl</code>.</p>'
        + fold_code("Deploy and verify", module["clusterCommands"], "Shell")
        + fold_note("Included manifests &amp; scripts", f"<p>{files}</p>", kind="info", hint="Files")
        + '</section>'
    )


def fold_note(title: str, body_html: str, kind: str = "info", hint: str = "Expand", chip: str = "") -> str:
    chip_html = f' {chip}' if chip else ''
    return (
        f'<details class="fold {kind}">\n'
        f'  <summary><span class="s-left"><span class="chev">▸</span><span>{title}{chip_html}</span></span>'
        f'<span class="s-right"><span class="s-hint">{hint}</span></span></summary>\n'
        f'  <div class="fold-body">\n{body_html}\n  </div>\n'
        f'</details>'
    )


_K8S_KEYS = frozenset({
    "apiVersion", "kind", "metadata", "spec", "status", "data", "stringData",
    "rules", "resources", "components", "patches", "listeners", "parentRefs",
    "backendRefs", "containers", "volumes", "volumeMounts", "env", "ports",
})
_BASH_CMDS = (
    "oc|kubectl|kustomize|curl|jq|git|python3|python|envsubst|export|unset|for|in|do|done|"
    "if|then|else|elif|fi|while|local|return|echo|cat|sed|grep|awk|head|tail|cd|mkdir|chmod|"
    "sh|bash|helm|podman|docker|skopeo|openssl|base64|tr|cut|sort|wc|xargs|true|false"
)
_BASH_SUBS = (
    "apply|patch|get|wait|rollout|create|delete|annotate|label|logs|set|build|diff|status|"
    "exec|port-forward|describe|explain|whoami|login|project|new-project|process|adm|expose|"
    "restart|scale|rsh|cp|rsync|edit|replace|run"
)
_PY_KWS = (
    "import|from|as|def|class|return|if|elif|else|for|in|while|try|except|finally|with|"
    "raise|pass|break|continue|and|or|not|is|None|True|False|async|await|yield|lambda"
)


def _detect_lang(code_text: str, lang_hint: str = "") -> str:
    """Detect code language cleanly from hint + content for color coding."""
    h = (lang_hint or "").lower()
    txt = code_text.strip()
    if "python" in h:
        return "python"
    if "json" in h and not any(k in h for k in ("bash", "shell", "cli")):
        return "json"
    if ("yaml" in h or "yml" in h) and not any(k in h for k in ("bash", "shell", "cli")):
        return "yaml"
    if any(k in h for k in ("bash", "shell", "kustomize", "curl")):
        return "bash"
    # Content heuristics when hint is generic ("YAML / CLI", "CLI / YAML", "")
    if txt.startswith(("{", "[")):
        return "json"
    first_code = next((ln.strip() for ln in txt.splitlines() if ln.strip() and not ln.strip().startswith("#")), "")
    if re.match(r"^(?:import |from \S+ import |def |class )", first_code):
        return "python"
    if re.search(r"(?m)^\s*(?:apiVersion|kind):\s+\S+", txt) and not re.search(
        r"(?m)^\s*(?:oc|kubectl|curl|kustomize|export|for|cat\s+<<|python3?|\./)\b", txt
    ):
        return "yaml"
    if re.search(r"(?m)^\s*(?:oc|kubectl|curl|kustomize|export|for|if|cd|git|python3?|\./|jq|envsubst|cat)\b", txt):
        return "bash"
    if re.search(r"(?m)^(?:\s*-\s+)?[A-Za-z0-9_.-]+:\s*(?:\S|$)", txt):
        return "yaml"
    return "text"


def _hl_yaml_val(val: str) -> str:
    """Highlight a YAML scalar value + optional trailing comment (100% text-preserving)."""
    if not val:
        return ""
    # Split off trailing comment outside quotes
    in_q = ""
    com_idx = -1
    for i, ch in enumerate(val):
        if in_q:
            if ch == in_q and (i == 0 or val[i - 1] != "\\"):
                in_q = ""
        else:
            if ch in ("'", '"'):
                in_q = ch
            elif ch == "#" and (i == 0 or val[i - 1].isspace()):
                com_idx = i
                break
    main_part = val[:com_idx] if com_idx >= 0 else val
    com_part = val[com_idx:] if com_idx >= 0 else ""

    m_ws = re.match(r"^(\s*)(.*?)(\s*)$", main_part)
    pre_ws, core, post_ws = m_ws.groups() if m_ws else ("", main_part, "")
    if not core:
        hl_core = ""
    elif (core.startswith('"') and core.endswith('"')) or (core.startswith("'") and core.endswith("'")):
        hl_core = f'<span class="hl-str">{hlib.escape(core)}</span>'
    elif core in ("true", "false", "True", "False", "null", "Null", "~"):
        hl_core = f'<span class="hl-bool">{hlib.escape(core)}</span>'
    elif re.match(r"^-?\d+(?:\.\d+)?(?:[KMGTPE]i?|m|s|h|d|w|%)?$", core):
        hl_core = f'<span class="hl-num">{hlib.escape(core)}</span>'
    elif core in ("|", ">", "|-", ">-", "|+", ">+", "{}", "[]"):
        hl_core = f'<span class="hl-dash">{hlib.escape(core)}</span>'
    elif core.startswith(("{", "[")):
        hl_core = _hl_json_inline(core)
    else:
        hl_core = hlib.escape(core)

    out = hlib.escape(pre_ws) + hl_core + hlib.escape(post_ws)
    if com_part:
        out += f'<span class="hl-com">{hlib.escape(com_part)}</span>'
    return out


def _hl_yaml_line(line: str) -> str:
    if not line:
        return ""
    stripped = line.lstrip()
    if stripped.startswith("#"):
        return f'<span class="hl-com">{hlib.escape(line)}</span>'
    if re.match(r"^\s*---\s*$", line):
        return f'<span class="hl-sep">{hlib.escape(line)}</span>'
    m = re.match(r"^(\s*)(-\s+)?([A-Za-z0-9_./-]+)(:)([ \t].*)?$", line)
    if m:
        ind, dash, key, colon, rest = m.groups()
        kcls = "hl-k8s" if key in _K8S_KEYS else "hl-key"
        dash_html = f'<span class="hl-dash">{hlib.escape(dash)}</span>' if dash else ""
        return (
            hlib.escape(ind)
            + dash_html
            + f'<span class="{kcls}">{hlib.escape(key)}</span>'
            + hlib.escape(colon)
            + _hl_yaml_val(rest or "")
        )
    m_item = re.match(r"^(\s*)(-\s+)(.*)$", line)
    if m_item:
        ind, dash, rest = m_item.groups()
        return hlib.escape(ind) + f'<span class="hl-dash">{hlib.escape(dash)}</span>' + _hl_yaml_val(rest)
    return hlib.escape(line)


def _hl_yaml(code_text: str) -> str:
    return "\n".join(_hl_yaml_line(ln) for ln in code_text.split("\n"))


def _hl_json_inline(text: str) -> str:
    pat = re.compile(
        r'(?P<key>"(?:\\.|[^"\\])*")(?=\s*:)'
        r'|(?P<str>"(?:\\.|[^"\\])*")'
        r'|(?P<bool>\b(?:true|false|null)\b)'
        r'|(?P<num>-?\b\d+(?:\.\d+)?(?:[eE][+-]?\d+)?\b)'
    )
    out: list[str] = []
    pos = 0
    for m in pat.finditer(text):
        if m.start() > pos:
            out.append(hlib.escape(text[pos:m.start()]))
        tok = hlib.escape(m.group(0))
        kind = m.lastgroup
        cls = {"key": "hl-key", "str": "hl-str", "bool": "hl-bool", "num": "hl-num"}[kind]
        out.append(f'<span class="{cls}">{tok}</span>')
        pos = m.end()
    if pos < len(text):
        out.append(hlib.escape(text[pos:]))
    return "".join(out)


def _hl_json(code_text: str) -> str:
    lines = []
    for ln in code_text.split("\n"):
        if ln.lstrip().startswith("#"):
            lines.append(f'<span class="hl-com">{hlib.escape(ln)}</span>')
        else:
            lines.append(_hl_json_inline(ln))
    return "\n".join(lines)


def _hl_bash_line(line: str) -> str:
    if not line:
        return ""
    if line.lstrip().startswith("#"):
        return f'<span class="hl-com">{hlib.escape(line)}</span>'
    pat = re.compile(
        r'(?P<dstr>"(?:\\.|[^"\\])*")'
        r"|(?P<sstr>'[^']*')"
        r"|(?P<com>(?<=\s)#.*$)"
        r"|(?P<var>\$\{[^}]+\}|\$[A-Za-z_][A-Za-z0-9_]*)"
        r"|(?P<assign>(?:^|(?<=\s))[A-Z_][A-Z0-9_]*(?==))"
        r"|(?P<flg>(?<=\s)--?[A-Za-z0-9][A-Za-z0-9_.-]*(?:=)?)"
        r"|(?P<op>&&|\|\||\|)"
        rf"|(?P<cmd>(?:^|(?<=[\s;|&(]))(?:{_BASH_CMDS})\b)"
        rf"|(?P<sub>(?<=\s)(?:{_BASH_SUBS})\b)"
    )
    out: list[str] = []
    pos = 0
    for m in pat.finditer(line):
        if m.start() > pos:
            out.append(hlib.escape(line[pos:m.start()]))
        raw = m.group(0)
        kind = m.lastgroup
        if kind == "dstr":
            # Highlight $VAR inside double-quoted strings too
            inner = re.sub(
                r"\$\{[^}]+\}|\$[A-Za-z_][A-Za-z0-9_]*",
                lambda vm: f'</span><span class="hl-var">{hlib.escape(vm.group(0))}</span><span class="hl-str">',
                hlib.escape(raw),
            )
            out.append(f'<span class="hl-str">{inner}</span>')
        else:
            cls = {
                "sstr": "hl-str", "com": "hl-com", "var": "hl-var", "assign": "hl-var",
                "flg": "hl-flg", "op": "hl-dash", "cmd": "hl-cmd", "sub": "hl-sub",
            }[kind]
            out.append(f'<span class="{cls}">{hlib.escape(raw)}</span>')
        pos = m.end()
    if pos < len(line):
        out.append(hlib.escape(line[pos:]))
    return "".join(out)


def _hl_bash(code_text: str) -> str:
    """Highlight Bash/oc commands, automatically highlighting embedded YAML/JSON heredocs."""
    out_lines: list[str] = []
    heredoc_end: str | None = None
    for ln in code_text.split("\n"):
        if heredoc_end is not None:
            if ln.strip() == heredoc_end:
                out_lines.append(f'<span class="hl-sep">{hlib.escape(ln)}</span>')
                heredoc_end = None
            else:
                out_lines.append(_hl_yaml_line(ln))
            continue
        out_lines.append(_hl_bash_line(ln))
        m_hd = re.search(r"<<-?\s*['\"]?([A-Za-z0-9_]+)['\"]?", ln)
        if m_hd and not ln.lstrip().startswith("#"):
            heredoc_end = m_hd.group(1)
    return "\n".join(out_lines)


def _hl_python(code_text: str) -> str:
    pat = re.compile(
        r'(?P<com>#[^\n]*)'
        r'|(?P<str>"""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')'
        rf'|(?P<kw>\b(?:{_PY_KWS})\b)'
        r'|(?P<num>\b\d+(?:\.\d+)?\b)'
    )
    out: list[str] = []
    pos = 0
    for m in pat.finditer(code_text):
        if m.start() > pos:
            out.append(hlib.escape(code_text[pos:m.start()]))
        kind = m.lastgroup
        cls = {"com": "hl-com", "str": "hl-str", "kw": "hl-cmd", "num": "hl-num"}[kind]
        out.append(f'<span class="{cls}">{hlib.escape(m.group(0))}</span>')
        pos = m.end()
    if pos < len(code_text):
        out.append(hlib.escape(code_text[pos:]))
    return "".join(out)


def _hl_text(code_text: str) -> str:
    out_lines = []
    for ln in code_text.split("\n"):
        esc = hlib.escape(ln)
        if ln.lstrip().startswith("#"):
            out_lines.append(f'<span class="hl-com">{esc}</span>')
            continue
        esc = re.sub(r"\[(PASS|OK|READY|ACTIVE)\]", r'<span class="hl-ok">[\1]</span>', esc)
        esc = re.sub(r"\[(SKIP|INFO)\]", r'<span class="hl-key">[\1]</span>', esc)
        esc = re.sub(r"\[(WARN|PATCH)\]", r'<span class="hl-warn">[\1]</span>', esc)
        esc = re.sub(r"\[(FAIL|ERROR|CREATE)\]", r'<span class="hl-cmd">[\1]</span>', esc)
        out_lines.append(esc)
    return "\n".join(out_lines)


def highlight_code(code_text: str, lang_hint: str = "") -> tuple[str, str]:
    """Return (highlighted_html, detected_lang) while preserving 100% raw text fidelity."""
    lang = _detect_lang(code_text, lang_hint)
    fn = {"yaml": _hl_yaml, "bash": _hl_bash, "json": _hl_json, "python": _hl_python}.get(lang, _hl_text)
    return fn(code_text), lang


_LANG_BADGE_LABELS = {"yaml": "YAML", "bash": "BASH / OC", "json": "JSON", "python": "PYTHON", "text": "LOG"}


def fold_code(label: str, code_text: str, lang_hint: str = "YAML / CLI") -> str:
    """Collapsed color-coded code drawer with 1-click Copy right in the summary bar."""
    raw = code_text.strip()
    lines = len(raw.splitlines())
    hl_html, lang = highlight_code(raw, lang_hint)
    badge = f'<span class="lang-badge {lang}">{_LANG_BADGE_LABELS.get(lang, lang.upper())}</span>'
    return (
        f'<details class="fold code-fold lang-{lang}">\n'
        f'  <summary><span class="s-left"><span class="chev">▸</span>{badge}<span>{hlib.escape(label)}</span></span>'
        f'<span class="s-right"><span class="s-hint">{lines} lines · {hlib.escape(lang_hint)}</span>'
        f'<button type="button" class="copy-btn">Copy</button></span></summary>\n'
        f'  <div class="fold-body"><pre><code class="lang-{lang}" data-hl="1">{hl_html}</code></pre></div>\n'
        f'</details>'
    )


def inline_code(label: str, code_text: str, lang_hint: str = "CLI / YAML") -> str:
    """Short color-coded inline code block with Copy button."""
    raw = code_text.strip()
    hl_html, lang = highlight_code(raw, lang_hint)
    badge = f'<span class="lang-badge {lang}">{_LANG_BADGE_LABELS.get(lang, lang.upper())}</span>'
    return (
        f'<div class="code lang-{lang}"><div class="code-head"><span class="s-left">{badge}'
        f'<span class="code-label">{hlib.escape(label)}</span></span>'
        f'<button type="button" class="copy-btn">Copy</button></div>'
        f'<pre><code class="lang-{lang}" data-hl="1">{hl_html}</code></pre></div>'
    )


def arch_diagram(title: str, svg_markup: str, default_title: str, default_sub: str, default_tip: str) -> str:
    return (
        f'<div class="arch-card">\n'
        f'  <div class="arch-head"><h4>{hlib.escape(title)}</h4>'
        f'<span class="arch-hint">Click or hover a node</span></div>\n'
        f'  <div class="arch-svg-wrap">{svg_markup}</div>\n'
        f'  <div class="arch-inspector"><span class="ai-t">{hlib.escape(default_title)}</span>'
        f'<span class="ai-s">{hlib.escape(default_sub)}</span>'
        f'<span class="ai-d">{hlib.escape(default_tip)}</span></div>\n'
        f'</div>'
    )


def _make_fold_tag(soup: BeautifulSoup, title: str, kind: str, hint: str, nodes: list[Tag]) -> Tag:
    """Create a collapsed <details class='fold ...'> wrapping given sibling tags."""
    det = soup.new_tag("details", attrs={"class": f"fold {kind}"})
    summ = soup.new_tag("summary")
    s_left = soup.new_tag("span", attrs={"class": "s-left"})
    chev = soup.new_tag("span", attrs={"class": "chev"})
    chev.string = "▸"
    lbl = soup.new_tag("span")
    lbl.string = title
    s_left.append(chev)
    s_left.append(lbl)
    s_right = soup.new_tag("span", attrs={"class": "s-right"})
    sh = soup.new_tag("span", attrs={"class": "s-hint"})
    sh.string = hint
    s_right.append(sh)
    summ.append(s_left)
    summ.append(s_right)
    det.append(summ)
    body = soup.new_tag("div", attrs={"class": "fold-body"})
    for n in nodes:
        body.append(n)
    det.append(body)
    return det


def _compact_sections(sections_html: str) -> str:
    """Reduce visible text clutter while preserving 100% of commands, diagrams, and tables.

    Rules (guaranteeing zero nested <details> and zero open-by-default <details>):
    - Drop duplicate .map-grid blocks (left rail already navigates every step).
    - Shorten verbose .arch-hint text.
    - Convert standalone open .code blocks (outside #opPicker and outside <details>)
      into collapsed details.fold.code-fold drawers with 1-click Copy in the summary bar.
    - Collapse troubleshooting filter bars + #tTable into one <details class="fold warn">.
    - Collapse any open .tw / <table> (not inside <details>) into <details class="fold info">.
    - Keep at most 1 concise visible <p> per section; fold extra open prose/lists/headings
      into collapsed <details class="fold info"> drawers without ever nesting <details>.
    """
    # Preserve <svg>...</svg> byte-for-byte so HTML parser never lowercases viewBox/markerWidth
    svg_stash: dict[str, str] = {}

    def _stash_svg(m: re.Match) -> str:
        key = f"__SVG_STASH_{len(svg_stash)}__"
        svg_stash[key] = m.group(0)
        return f'<div data-svg-stash="{key}"></div>'

    stashed_html = re.sub(r"<svg\b.*?</svg>", _stash_svg, sections_html, flags=re.S)
    soup = BeautifulSoup(stashed_html, "html.parser")

    # 1. Remove redundant .map-grid (left rail already lists all steps)
    for mg in soup.select(".map-grid"):
        mg.decompose()

    # 2. Shorten verbose diagram hint text
    for hint in soup.select(".arch-hint"):
        hint.string = "Click or hover a node"

    # 3. Convert standalone open .code blocks into collapsed code-fold drawers
    for code_div in list(soup.select("div.code")):
        if code_div.find_parent("details") or code_div.find_parent(id="opPicker"):
            continue
        code_el = code_div.find("code")
        if not code_el:
            continue
        lbl_el = code_div.select_one(".code-label")
        label = lbl_el.get_text(" ", strip=True) if lbl_el else "Command"
        code_text = code_el.get_text()
        replacement = BeautifulSoup(fold_code(label, code_text, "CLI / YAML"), "html.parser")
        code_div.replace_with(replacement)

    # 3b. Syntax-highlight any remaining raw <pre><code> blocks (e.g. inside fold_note or manual HTML)
    for code_el in soup.select("pre > code"):
        if code_el.get("data-hl") == "1" or code_el.get("id") == "pickerOut":
            continue
        raw_txt = code_el.get_text()
        if not raw_txt.strip():
            continue
        hl_html, lang = highlight_code(raw_txt, "")
        code_el.clear()
        code_el["class"] = list(set((code_el.get("class") or []) + [f"lang-{lang}"]))
        code_el["data-hl"] = "1"
        frag = BeautifulSoup(f"<pre><code>{hl_html}</code></pre>", "html.parser").code
        for node in list(frag.contents):
            code_el.append(node)

    # 4. Process each section for tables, troubleshooting, and excess prose
    for sec in soup.find_all("section"):
        sid = (sec.get("id") or "").lower()

        # 4a. Troubleshooting section: fold filter bar + table into a single warn drawer
        if sid in ("troubleshooting", "troubleshoot"):
            to_fold: list[Tag] = []
            for ch in list(sec.children):
                if not isinstance(ch, Tag):
                    continue
                if ch.name == "details" or ch.find("details"):
                    continue
                cls = set(ch.get("class") or [])
                if ch.name in ("h2",) or "sec-head" in cls or "sec-kicker" in cls or "lede" in cls:
                    continue
                to_fold.append(ch)
            if to_fold:
                rows = sum(len(el.select("tbody tr")) for el in to_fold)
                hint_txt = f"{rows} issues" if rows else "Search & filter"
                anchor = to_fold[0]
                extracted = [el.extract() for el in to_fold[1:]]
                det = _make_fold_tag(soup, "Troubleshooting matrix (search & filter)", "warn", hint_txt, [])
                anchor.replace_with(det)
                fb = det.select_one(".fold-body")
                fb.append(anchor)
                for el in extracted:
                    fb.append(el)
            continue

        # 4b. Fold any open table wrapper (.tw) or direct <table> inside this section
        for tbl_wrap in list(sec.find_all(recursive=False)):
            if not isinstance(tbl_wrap, Tag):
                continue
            if tbl_wrap.name == "details" or tbl_wrap.find("details"):
                continue
            cls = set(tbl_wrap.get("class") or [])
            if tbl_wrap.name == "table" or ("tw" in cls and tbl_wrap.find("table")):
                rows = len(tbl_wrap.select("tbody tr"))
                title = "Reference table"
                prev = tbl_wrap.find_previous_sibling()
                while prev is not None and not isinstance(prev, Tag):
                    prev = prev.find_previous_sibling()
                if prev is not None and prev.name in ("h3", "h4"):
                    title = prev.get_text(" ", strip=True)
                    prev.decompose()
                hint_txt = f"{rows} rows" if rows else "Table"
                det = _make_fold_tag(soup, title, "info", hint_txt, [])
                tbl_wrap.replace_with(det)
                det.select_one(".fold-body").append(tbl_wrap)

        # 4c. Keep at most 1 concise visible <p> per section; fold extra open prose/lists/headings
        kept_p = False
        prose_run: list[Tag] = []

        def flush_run(run: list[Tag]) -> None:
            if not run:
                return
            first_h = next((x for x in run if x.name in ("h3", "h4")), None)
            if first_h:
                title = first_h.get_text(" ", strip=True)
            elif any(x.name == "ol" for x in run):
                title = "Step-by-step instructions"
            else:
                title = "Notes & details"
            words = sum(len(x.get_text(" ", strip=True).split()) for x in run)
            hint_txt = f"~{words}w" if words > 40 else "Expand"
            first = run[0]
            rest = [el.extract() for el in run[1:]]
            det = _make_fold_tag(soup, title, "info", hint_txt, [])
            first.replace_with(det)
            fb = det.select_one(".fold-body")
            if first_h is not None and first is first_h:
                first.decompose()
            else:
                fb.append(first)
            for el in rest:
                if el is first_h:
                    continue
                fb.append(el)

        for ch in list(sec.children):
            if not isinstance(ch, Tag):
                continue
            cls = set(ch.get("class") or [])
            is_boundary = (
                ch.name in ("details", "script", "style", "h2")
                or "sec-head" in cls
                or "sec-kicker" in cls
                or "arch-card" in cls
                or "tabs" in cls
                or ch.get("id") == "opPicker"
                or ch.find("details") is not None
            )
            if is_boundary:
                flush_run(prose_run)
                prose_run = []
                continue
            if ch.name == "p" and not kept_p and not prose_run:
                w = len(ch.get_text(" ", strip=True).split())
                if w <= 34 or "lede" in cls:
                    kept_p = True
                    continue
            prose_run.append(ch)
        flush_run(prose_run)

    out_html = str(soup)
    for key, svg_raw in svg_stash.items():
        out_html = out_html.replace(f'<div data-svg-stash="{key}"></div>', svg_raw)
    return out_html


def render_subguide(
    *,
    module_id: str,
    page_title: str,
    eyebrow: str,
    h1: str,
    subtitle: str,
    badges_html: str,
    skus: list[tuple[str, str]],
    comps: list[tuple[str, str]],
    verified_html: str,
    sections_html: str,
    rail_items: list[tuple[str, str, str]],
    out_path: Path,
) -> Path:
    """Assemble and write a complete, offline Red Hat-branded sub-guide HTML file."""
    assets = load_brand_assets()

    opts = ['<option value="../index.html">← AI PoC Super Guide Hub</option>']
    for m in MODULES_META:
        sel = " selected" if m["id"] == module_id else ""
        opts.append(f'<option value="{m["href_from_guide"]}"{sel}>{hlib.escape(m["label"])}</option>')

    sku_html = "".join(
        f'<span class="sku-badge"><img class="rh-ico s18" src="{assets[ico]}" alt="">{hlib.escape(lbl)}</span>'
        for ico, lbl in skus
    )
    comp_html = "".join(
        f'<span class="comp-badge"><img class="rh-ico s18" src="{assets[ico]}" alt="">{hlib.escape(lbl)}</span>'
        for ico, lbl in comps
    )
    rail_html = "".join(
        f'<a href="#{sid}"><span class="rnum">{num}</span><span>{hlib.escape(lbl)}</span><span class="rdone">✓</span></a>\n'
        for sid, num, lbl in rail_items
    )

    sections_html = _compact_sections(sections_html)

    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{hlib.escape(page_title)} — Red Hat OpenShift AI 3.5 PoC Guide</title>
<style>{SHARED_CSS}</style>
</head>
<body data-module="{hlib.escape(module_id)}">
<header class="topbar">
  <div class="tb-left">
    <img class="tb-logo" src="{assets['RH_LOGO_WHITE']}" alt="Red Hat">
    <span class="tb-sep"></span>
    <a class="tb-hub" href="../index.html">← AI PoC Hub</a>
    <span class="tb-title">{hlib.escape(page_title)}</span>
  </div>
  <div class="tb-right">
    <select id="modSwitcher" class="tb-select" aria-label="Switch module">
      {''.join(opts)}
    </select>
    <div class="tb-prog" title="Step completion saved in browser">
      <div class="tb-bar"><div class="tb-fill" id="progFill"></div></div>
      <span id="progText">0/0</span>
    </div>
    <button type="button" class="tb-btn" id="toggleAllFolds">Expand all</button>
    <button type="button" class="tb-btn" id="themeToggle">Theme</button>
  </div>
</header>

<div class="shell">
  <aside class="rail">
    <div class="rail-title">In this tutorial</div>
    {rail_html}
  </aside>
  <main class="main">
    <header class="mast">
      <h1>{hlib.escape(h1)}</h1>
      <p class="mast-sub">{hlib.escape(subtitle)}</p>
      <details class="module-platform"><summary>Platform details</summary>
      <div class="mast-meta">{badges_html}</div>
      <div class="stack-strip">
        <div class="stack-grp"><span class="stack-lbl">Products</span>{sku_html}</div>
        <div class="stack-grp"><span class="stack-lbl">Components</span>{comp_html}</div>
      </div></details>
    </header>

    {verified_html}
    {sections_html}
  </main>
</div>

<footer class="rh-footer">
  <div class="rh-footer-in">
    <div>
      <img class="tb-logo" src="{assets['RH_LOGO_WHITE']}" alt="Red Hat" style="margin-bottom:10px">
      <p>Red Hat is the world&rsquo;s leading provider of enterprise open source software solutions, using a community-powered approach to deliver reliable and high-performing Linux, hybrid cloud, container, and Kubernetes technologies. Trusted by more than 90% of Fortune 500 companies.</p>
      <div class="fmeta">Red Hat OpenShift AI 3.5 End-to-End PoC Super Guide &middot; Offline Self-Contained Edition &middot; Module: {hlib.escape(module_id)}</div>
    </div>
    <div>
      <a class="tb-hub" href="../index.html">← Back to End-to-End AI PoC Hub</a>
    </div>
  </div>
</footer>

<script>{SHARED_JS}</script>
</body>
</html>
"""
    # Replace any __ICO_*__ or __RH_LOGO_*__ placeholders inside sections_html
    for k, v in assets.items():
        doc = doc.replace(f"__{k}__", v)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(doc, encoding="utf-8")
    return out_path


def verify_html(path: Path) -> dict:
    """Run full brand, SVG XML, collapsed-drawer, offline, and JS syntax checks."""
    h = path.read_text(encoding="utf-8")
    svgs = re.findall(r"<svg\b.*?</svg>", h, re.S)
    for i, s in enumerate(svgs, 1):
        ET.fromstring(s)

    depth = 0
    max_d = 0
    open_def = 0
    for m in re.finditer(r"<(/?)details(\b[^>]*)>", h):
        if m.group(1) == "":
            depth += 1
            max_d = max(max_d, depth)
            if " open" in m.group(2):
                open_def += 1
        else:
            depth -= 1

    unrep = re.findall(r"__(?:ICO|RH_LOGO)_[A-Z0-9_]+__", h)
    cdn = re.findall(r"https?://(?:fonts\.googleapis|cdn\.jsdelivr|unpkg\.com|cdnjs\.cloudflare)", h)
    pngs = len(re.findall(r"data:image/png;base64,", h))

    assert svgs, f"{path.name}: expected at least 1 SVG diagram"
    assert max_d <= 1, f"{path.name}: nested <details> detected (depth={max_d})"
    assert open_def == 0, f"{path.name}: {open_def} <details> open by default"
    assert depth == 0, f"{path.name}: unbalanced <details> tags"
    assert not unrep, f"{path.name}: unreplaced placeholders {unrep[:5]}"
    assert not cdn, f"{path.name}: external CDN URLs found {cdn[:3]}"
    assert "Red Hat Display" in h and "#ee0000" in h.lower(), f"{path.name}: missing Red Hat brand tokens"
    assert "Fortune 500" in h, f"{path.name}: missing Fortune 500 corporate footer"

    scripts = re.findall(r"<script[^>]*>(.*?)</script>", h, re.S)
    for i, sc in enumerate(scripts, 1):
        with tempfile.NamedTemporaryFile("w", suffix=".js") as tf:
            tf.write(sc)
            tf.flush()
            r = subprocess.run(["node", "--check", tf.name], capture_output=True, text=True)
            assert r.returncode == 0, f"{path.name}: JS syntax error in script {i}: {r.stderr}"

    return {
        "file": str(path),
        "bytes": len(h),
        "svgs": len(svgs),
        "details": len(re.findall(r"<details\b", h)),
        "pngs": pngs,
        "status": "PASS",
    }
