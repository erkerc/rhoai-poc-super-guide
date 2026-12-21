# Submodule 04 — Agent Management & Enterprise NeMo Guardrails (Presidio + RHOAI 3.6 Built-in Detectors)

Creates the `agents-poc` namespace and deploys `NemoGuardrails/nemo-poc-guardrails` (`trustyai.opendatahub.io/v1alpha1`) wired to `RedHatAI/Qwen3.8-27B-NVFP4` with **3 selectable guardrail profiles** (`guardrails.config_id`), plus publishes `trustyai-service-operator-nemo-guardrails-default-poc-presidio` to the platform-wide RHOAI 3.6 Default Guardrails Catalog in `redhat-ods-applications`.

## Guardrail Profiles & Scenarios Included
1. **`poc-enterprise-guard` (Default):**
   - **Microsoft Presidio PII & Enterprise Secrets Masking (Input + Output):** Masks `CREDIT_CARD`, `US_SSN`, `EMAIL`, `PHONE_NUMBER`, `IP_ADDRESS`, `PERSON`, `LOCATION`, `IBAN_CODE`, `PASSPORT`, plus custom regex recognizers for `API_KEY` (`sk-oai-...`, `sk-...`, `ghp_...`, `AKIA...`), `JWT_TOKEN` (`eyJ...`), and `EMPLOYEE_ID` (`EMP-######`).
   - **Wolf Defender Prompt Injection Classifier** (RHOAI 3.6 bundled `/app/models/prompt-injection`, zero external dependencies).
   - **Granite Guardian HAP 125M Safety Classifier** (RHOAI 3.6 bundled `/app/models/hap`, input + output).
   - **Code / SQLi / XSS / Template Injection Detection** (`injection_detection`).
   - **Custom Enterprise Colang + Python `@action` Policies:**
     - **Destructive Ops Blocker:** Blocks `oc delete ns/project/all`, `kubectl delete --all`, `drop table`, `truncate table`, `rm -rf /`, `etcdctl del`.
     - **System Prompt & Secrets Exfiltration Guard:** Blocks prompt-leak requests, `/etc/shadow`, Kubernetes SA token paths, and HR salary dumps.
     - **Regulated Financial & Medical Advice Refusal:** Blocks stock/crypto picks and medical diagnosis/prescription prompts.
2. **`presidio-strict-block`:** Hard-blocks any prompt containing PII, API keys, JWTs, or employee IDs (`detect sensitive data on input`) instead of masking — ideal for live mask-vs-block PoC comparisons.
3. **`presidio-mask-only`:** Fast Presidio-only input+output masking profile for latency benchmarking.

## Apply & Test
```bash
# 1. Deploy standalone/LLM NeMo Guardrails + platform default catalog ConfigMap
oc apply -k submodules/04-agents
oc wait --for=jsonpath='{.status.phase}'=Ready nemoguardrails/nemo-poc-guardrails -n agents-poc --timeout=180s

# 2. Optional (RHOAI 3.6 GA): Deploy MaaS Gateway Guardrails (AIGuardrail + aiGatewayMode: true)
#    Requires MaaS tenant namespace `models-as-a-service` (Submodule 01).
oc apply -f submodules/04-agents/maas-gateway-guardrails.yaml
oc get aiguardrail maas-poc-guardrail -n models-as-a-service
oc get deploy -n redhat-ai-gateway-infra | grep nemo-maas-guardrails
```

> **RHOAI 3.6.0 Caveat:** Do not attach `AIGuardrail` to a MaaS tenant that also serves `ExternalModel` resources on 3.6.0 (causes 401/403 on external models; attach to a tenant/subscription serving local `LLMInferenceService` models).

## Customizable Parameters
- Update `models[0].model` and `models[0].parameters.base_url` in `nemo-guardrails.yaml` to match your deployed LLM (`LLMInferenceService` internal KServe Service or MaaS Gateway URL).
- Add annotation `security.opendatahub.io/enable-auth: "true"` on `NemoGuardrails` for production bearer-token enforcement.
