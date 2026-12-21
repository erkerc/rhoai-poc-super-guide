# Submodule 08 — External Models (OpenAI, Anthropic Claude, Google Gemini & Cloud LLMs)

Exposes external foundation models through Red Hat OpenShift AI 3.6 GA (and 3.5+) Models-as-a-Service (MaaS) using the native `inference.opendatahub.io/v1alpha1` (`ExternalProvider` + `ExternalModel`) CRDs, **Praxis ExtProc** (auto-enabled in 3.6), and Multi-Provider API Passthrough.

> **RHOAI 3.6 Notes & Known Issues:**
> - **External model egress is GA in RHOAI 3.6**; Dashboard CRUD management and non-default tenant routing (`ExternalModel.spec.gatewayRefs` + `MaaSModelRef.spec.tenantRef`) are available as Technology Preview.
> - **RHCL 1.5.1+ required on RHOAI 3.6** to avoid 45–50s TelemetryPolicy drain cutoffs on long-running streams.
> - **3.6.0 Known Issue (Auth):** `ai-gateway-controller` in 3.6.0 accepts only `apikey` / `bearer_token` — GCP `oauth2` and AWS `sigv4` ExternalProviders fail reconciliation (use Bedrock Mantle `bedrock-openai` with `apikey`, or remain on 3.5 for `oauth2`/`sigv4`).
> - **3.6.0 Known Issue (Guardrails):** Do **not** attach `AIGuardrail` to a tenant that serves `ExternalModel` resources (causes `401`/`403`).

## Included Resources

- `secrets.yaml` — Placeholder Secrets (`openai-api-key`, `anthropic-api-key`, `gemini-api-key`) in `llm` with required label `inference.llm-d.ai/ipp-managed: "true"`.
- `openai.yaml` — `ExternalProvider/openai-provider`, `ExternalModel/gpt-4o` (`openai-chat`), `ExternalModel/gpt-4o-responses` (`openai-responses` native passthrough), and their `MaaSModelRef`s.
- `anthropic-claude.yaml` — `ExternalProvider/anthropic-provider`, `ExternalModel/claude-sonnet` (`apiFormat: messages` — supports both native `/v1/messages` passthrough for Claude Code and automatic OpenAI `/v1/chat/completions` translation), and `MaaSModelRef`.
- `google-gemini.yaml` — `ExternalProvider/google-gemini-provider` (`provider: openai`, `endpoint: generativelanguage.googleapis.com`), `ExternalModel/gemini-2-5-flash` & `gemini-2-5-pro` (`path: /v1beta/openai/chat/completions`), `MaaSModelRef`s, plus a commented Google Vertex AI (`provider: vertex-openai`, `targetModel: google/gemini-2.5-flash`) option.
- `maas-governance.yaml` — `MaaSSubscription/external-models-tier` and `MaaSAuthPolicy/external-models-access` in `models-as-a-service`.

## Prerequisites

1. `submodules/01-maas` deployed (`maas-default-gateway` Programmed, `llm` namespace labeled `maas.opendatahub.io/gateway-access=true`).
2. `OdhDashboardConfig` `externalModels: true` (already enabled by default in `operators/required/rhoai/odh-dashboard-config.yaml`).

## Apply (Keep Real API Keys Out of Git)

```bash
# 1. Apply the Kustomize package (creates CRDs + placeholder Secrets)
oc apply -k submodules/08-external-models

# 2. Inject real provider API keys out-of-band (never commit real keys!)
oc create secret generic openai-api-key \
  --from-literal=api-key="${OPENAI_UPSTREAM_KEY}" \
  -n llm --dry-run=client -o yaml | oc apply -f -
oc label secret openai-api-key inference.llm-d.ai/ipp-managed=true -n llm --overwrite

oc create secret generic anthropic-api-key \
  --from-literal=api-key="${ANTHROPIC_UPSTREAM_KEY}" \
  -n llm --dry-run=client -o yaml | oc apply -f -
oc label secret anthropic-api-key inference.llm-d.ai/ipp-managed=true -n llm --overwrite

oc create secret generic gemini-api-key \
  --from-literal=api-key="${GEMINI_UPSTREAM_KEY}" \
  -n llm --dry-run=client -o yaml | oc apply -f -
oc label secret gemini-api-key inference.llm-d.ai/ipp-managed=true -n llm --overwrite

# 3. Verify reconciliation & auto-created Istio egress objects
oc get externalprovider,externalmodel,maasmodelref -n llm
oc get service,httproute,serviceentry,destinationrule -n llm
```

## Customizable Parameters

- **Upstream Model IDs:** Update `spec.externalProviderRefs[].targetModel` in `openai.yaml` (e.g. `gpt-4o`, `gpt-5`, `o3`) or `anthropic-claude.yaml` (e.g. `claude-sonnet-4-20250514`, `claude-opus-4-6`).
- **Token Budgets & Access Groups:** Edit `spec.modelRefs[].tokenRateLimits` and `groups` in `maas-governance.yaml`. Note that MaaS subscription-level token rate limits apply to `openai-chat` requests; passthrough formats (`messages`, `openai-responses`) rely on provider-level API key quotas.
- **Additional Providers:** Add Azure OpenAI (`provider: azure`, `auth.type: apikey`), Google Vertex AI (`provider: vertex`, `auth.type: oauth2`), or AWS Bedrock (`provider: bedrock`, `auth.type: sigv4`) using the patterns in `super-guide/guides/external-models-runbook.html`.
