## Check the GPU and storage {#cluster-execution}

Start in `ai-poc-super-guide`. This example uses one NVIDIA L40S, the `llm` project and a CephFS storage class. Check their names before applying the manifests.

~~~bash
oc get namespace llm
oc get nodes -L node.kubernetes.io/instance-type
oc get storageclass ocs-storagecluster-cephfs
oc -n llm get pvc
~~~

## Stage the weights {#step4}

If the Qwen weights are already on the PVC, skip the download. Otherwise create the profile, cache and download job.

~~~bash
oc apply -f manifests/qwen38-hardware-profile.yaml
oc apply -f manifests/qwen38-cache.yaml
oc apply -f manifests/qwen38-download.yaml

oc -n llm wait job/download-qwen38-27b-nvfp4 \
  --for=condition=Complete --timeout=60m
~~~

## Serve Qwen {#step3}

Review the changes and preserve local settings. A diff exits with code 1 when it finds changes.

~~~bash
oc diff -f manifests/qwen38-single-gpu.yaml
~~~

~~~bash
oc apply -f manifests/qwen38-single-gpu.yaml
oc -n llm get llminferenceservice qwen3-8-27b-nvfp4
oc -n llm rollout status deployment/qwen3-8-27b-nvfp4-kserve \
  --timeout=12m
~~~

~~~manifest
qwen38-single-gpu.yaml
~~~

## Important highlights {#highlights}

- Keep `qwen3_coder` as the tool-call parser for this model and `qwen3` as the reasoning parser.
- If the old replica holds the only GPU, the new replica can stay Pending. Use a maintenance window to release the GPU before retrying the rollout.
- Use the [HA manifest](../manifests/qwen38-ha.yaml) only with capacity for its replicas.
