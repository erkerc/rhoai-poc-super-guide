# Red Hat OpenShift AI 3.6 — PoC Super Guide

Open [`index.html`](index.html) in any browser. All pages are self-contained and offline-ready (embedded Red Hat logos/icons, offline syntax highlighting, zero external CDNs).

- **Module 00 (`guides/platform-operators-runbook.html`)** — Direct `oc` CLI & Console-importable YAML for RHOAI 3.6 (`DSC v3`, `rhai-cli` pre-upgrade lint, RHCL `1.5.1+`, NetworkPolicies, UI flags).
- **Guide G0 (`guides/gitops-kustomize-runbook.html`)** — Dedicated GitOps & Kustomize automation guide for `../gitops/`.
- **Module 01 (`maas-guide/maas-poc-runbook.html`)** — Canonical Models-as-a-Service (MaaS) runbook.
- **Modules 02–08 (`guides/`)** — GPU Serving (`ClusterServingRuntime`, KEDA, llm-d 1.0), MCP Management (Lifecycle GA, Feast MCP), Agents & Guardrails (Gen AI Studio GA, AutoRAG GA, MaaS `AIGuardrail` GA, NeMo sole runtime, OpenShell TP), MLflow 3.17 & AI Hub (Agent Observability, Skill Registry), EvalHub (LightEval, Inspect AI, HF/Git data, Python TrustyAI), Workbenches (Minimal multi-arch, GitHub Copilot, Workbenches 2.0 DP), and External Models GA (OpenAI, Claude, Praxis & API Passthrough).

## Rebuild the Guide

Requires Python 3 (`beautifulsoup4`), and Node.js (used by `shared/poc_theme.py` to syntax-check generated scripts):

```sh
for script in scripts/build_hub.py scripts/build_*_guide.py; do
  python3 "$script" || exit 1
done
```
