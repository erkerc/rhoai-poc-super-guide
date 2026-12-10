# Submodule 02 — GPU Management, HardwareProfile & RWX Model Serving

Creates the `NVidia GPU L40s 48GB` (`g6e.2xlarge`) HardwareProfile, an RWX CephFS PVC
(`ocs-storagecluster-cephfs`), a UBI9 Python HuggingFace pre-download Job for
`RedHatAI/Qwen3.8-27B-NVFP4`, and the live-tuned `LLMInferenceService` + MaaS governance CRs.

## Customizable Parameters
- `storageClassName` in `rwx-pvc.yaml` (default `ocs-storagecluster-cephfs`).
- `nodeSelector` & CPU/Memory bounds in `hardwareprofile-l40s.yaml` (default `g6e.2xlarge`, CPU `1..8`, Memory `8Gi..16Gi`).
- `VLLM_ADDITIONAL_ARGS` in `qwen-llmisvc.yaml`: keeps `--enforce-eager --language-model-only` to avoid CUDA graph profiling OOM on 48GB L40S SM89.
