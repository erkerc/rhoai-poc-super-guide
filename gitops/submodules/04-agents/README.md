# Submodule 04 — Agent Management & Guardrails (OGX + NeMo Guardrails)

Creates the `agents-poc` namespace and deploys an `OGXServer` (`ogx.io/v1beta1`, replacing legacy
`LlamaStackDistribution` in RHOAI 3.5) wired to the MaaS inference endpoint, plus a standalone
`NemoGuardrails` CR (default AI safety runtime in RHOAI 3.5).

## Customizable Parameters
- Update `MAAS_BASE_URL` and `INFERENCE_MODEL` in `ogx-server.yaml` / Secret `maas-credentials`.
- Apply with: `oc apply -k submodules/04-agents`
