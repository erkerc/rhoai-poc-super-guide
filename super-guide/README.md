# Red Hat OpenShift AI 3.5 — PoC Super Guide

Open [`index.html`](index.html) in any browser. All pages are self-contained and offline-ready (embedded Red Hat logos/icons, offline syntax highlighting, zero external CDNs).

- **Module 00 (`guides/platform-operators-runbook.html`)** — Direct `oc` CLI & Console-importable YAML operator installation (zero wrapper scripts).
- **Guide G0 (`guides/gitops-kustomize-runbook.html`)** — Dedicated GitOps & Kustomize automation guide for `../gitops/`.
- **Module 01 (`maas-guide/maas-poc-runbook.html`)** — Canonical Models-as-a-Service (MaaS) runbook.
- **Modules 02–08 (`guides/`)** — GPU Management & Qwen3.8, MCP Management, Agent Management & Guardrails, MLflow & Model Registry, EvalHub & GuideLLM, Workbenches, and External Models (OpenAI, Anthropic Claude & Cloud LLMs with Multi-Provider API Passthrough).

## Rebuild the Guide

Requires Python 3 (`beautifulsoup4`), and Node.js (used by `shared/poc_theme.py` to syntax-check generated scripts):

```sh
for script in scripts/build_hub.py scripts/build_*_guide.py; do
  python3 "$script" || exit 1
done
```
