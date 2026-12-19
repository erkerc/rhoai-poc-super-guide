# Red Hat OpenShift AI 3.6 — Enterprise PoC Super Guide & GitOps

End-to-end, live-verified (OpenShift `4.22` / **RHOAI `3.6.0` GA** / **RHCL `1.5.1+`** — with 3.5 compatibility notes) proof-of-concept toolkit combining:

- **[`super-guide/`](super-guide/index.html)** — Offline, Red Hat–branded interactive HTML PoC Super Guide (Hub + 10 modules with syntax-highlighted YAML/CLI drawers, 1-click Copy, and interactive SVG diagrams).
- **[`gitops/`](gitops/README.md)** — Declarative Kustomize repository with parameterized operator channels (`versions.env`), idempotent wave-ordered install & dependency-gate scripts, 3 operator overlays, all 8 modular PoC submodule packages, and Argo CD sync-wave manifests.

---

## Repository Layout

```text
.
├── index.html                  # Redirects to super-guide/index.html (GitHub Pages ready)
├── super-guide/
│   ├── index.html              # Interactive PoC Hub (tracks, search, live step progress)
│   ├── registry.json           # Pluggable module catalog
│   ├── guides/
│   │   ├── platform-operators-runbook.html   # 00 · Pure oc CLI & Console YAML (RHOAI 3.6, DSC v3, rhai-cli)
│   │   ├── gitops-kustomize-runbook.html     # G0 · Dedicated GitOps & Kustomize Guide (DSC v3)
│   │   ├── gpu-management-runbook.html       # 02 · HardwareProfiles, ClusterServingRuntimes, KEDA & llm-d 1.0
│   │   ├── mcp-management-runbook.html       # 03 · MCP Lifecycle (GA), MCP Gateway, Feast MCP & Registry
│   │   ├── agent-management-runbook.html     # 04 · Gen AI Studio (GA), AutoRAG (GA), MaaS AIGuardrail & OpenShell
│   │   ├── mlflow-runbook.html               # 05 · MLflow 3.17, Agent Observability, Skill Registry & AI Hub
│   │   ├── evalhub-runbook.html              # 06 · EvalHub (LightEval, Inspect AI, Garak, GuideLLM) & Python TrustyAI
│   │   ├── workbenches-runbook.html          # 07 · Minimal Multi-Arch Images, GitHub Copilot & Workbenches 2.0
│   │   └── external-models-runbook.html      # 08 · External Models GA (OpenAI, Claude, Praxis & API Passthrough)
│   ├── maas-guide/
│   │   └── maas-poc-runbook.html             # 01 · Canonical MaaS Gateway & Governance Runbook
│   ├── manifests/              # Standalone module manifests
│   ├── scripts/                # HTML builders & live verification scripts
│   └── shared/                 # poc_theme.py (offline highlighter & Red Hat brand assets)
└── gitops/
    ├── gitops-guide.html       # Standalone HTML copy of Guide G0
    ├── versions.env            # Operator channels, optional toggles & UI config override
    ├── operators/              # Required (7) + Optional (5 Kustomize Components)
    ├── overlays/               # poc-minimal, poc-gpu-full, custom
    ├── scripts/                # configure.sh, apply-idempotent.sh, verify-deps.sh
    └── submodules/             # 01-maas .. 08-external-models (oc apply -k ready)
```

---

## Quick Start

### 1. Open the Interactive PoC Guide Locally
Open `super-guide/index.html` in any browser (100% offline — zero external CDNs).
- For **pure CLI / Console `+ Import YAML`** installation: open `super-guide/guides/platform-operators-runbook.html`.
- For **GitOps / Kustomize** automation: open `super-guide/guides/gitops-kustomize-runbook.html` (or `gitops/gitops-guide.html`).

### 2. Deploy via Kustomize / GitOps (`gitops/`)
```bash
cd gitops

# Optional: select operator channels & optional modules (NFD, NVIDIA GPU, JobSet, Kueue)
./scripts/configure.sh --interactive

# Preview & apply operators idempotently by wave, then verify all dependencies
./scripts/apply-idempotent.sh --dry-run
./scripts/apply-idempotent.sh
./scripts/verify-deps.sh

# Apply only the PoC submodules you need (each is independent)
oc apply -k submodules/02-gpu
oc apply -k submodules/03-mcp
oc apply -k submodules/04-agents
oc apply -k submodules/05-mlflow     # Always apply 05-mlflow before 06-evalhub
oc apply -k submodules/06-evalhub
oc apply -k submodules/07-workbenches
oc apply -k submodules/08-external-models   # OpenAI & Anthropic Claude via MaaS (inject keys out-of-band)
```
*(See [`gitops/README.md`](gitops/README.md) for Submodule `01-maas` domain substitution, Authorino TLS, and Argo CD `Application` sync waves.)*

---

## Rebuild & Verify Everything Locally

Requires Python 3 (with `beautifulsoup4` and `pyyaml`), Node.js (`node --check`), and `kustomize`:

```bash
# Rebuild all 10 Super Guide HTML pages & sync gitops/gitops-guide.html
for s in \
  super-guide/scripts/build_hub.py \
  super-guide/scripts/build_operators_guide.py \
  super-guide/scripts/build_gitops_guide.py \
  super-guide/scripts/build_gpu_guide.py \
  super-guide/scripts/build_mcp_guide.py \
  super-guide/scripts/build_agent_guide.py \
  super-guide/scripts/build_mlflow_guide.py \
  super-guide/scripts/build_evalhub_guide.py \
  super-guide/scripts/build_workbenches_guide.py \
  super-guide/scripts/build_external_models_guide.py; do
  python3 "$s" || exit 1
done

# Validate all 11 Kustomize packages
for d in \
  gitops/overlays/poc-minimal gitops/overlays/poc-gpu-full gitops/overlays/custom \
  gitops/submodules/01-maas gitops/submodules/02-gpu gitops/submodules/03-mcp \
  gitops/submodules/04-agents gitops/submodules/05-mlflow gitops/submodules/06-evalhub \
  gitops/submodules/07-workbenches gitops/submodules/08-external-models; do
  kustomize build "$d" >/dev/null && echo "PASS: $d"
done
```

---

## Push to GitHub & Enable GitHub Pages / Argo CD

```bash
git remote -v   # origin -> https://github.com/erkerc/rhoai-poc-super-guide.git
git push -u origin main
```

- **GitHub Pages:** Settings → Pages → Source: `Deploy from a branch` → `main` / `/ (root)`. Opening `https://erkerc.github.io/rhoai-poc-super-guide/` redirects straight to `super-guide/index.html`.
- **OpenShift GitOps (Argo CD):** Point your `Application` resources at `https://github.com/erkerc/rhoai-poc-super-guide.git` (`path: gitops/overlays/custom` and `path: gitops/submodules/<module>`) with `ServerSideApply=true` and `SkipDryRunOnMissingResource=true`.
