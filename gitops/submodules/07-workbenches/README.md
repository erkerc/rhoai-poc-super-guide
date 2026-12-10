# Submodule 07 — Workbenches & Data Science IDEs

Creates a Data Science Project (`poc-workbench`), persistent storage PVC, and a lightweight CPU
JupyterLab `Notebook` CR wired into RHOAI 3.5's Gateway API (`kube-rbac-proxy`) and `odh-trusted-ca-bundle`.

## Customizable Parameters
- Change `storageClassName` in `pvc.yaml` to `ocs-storagecluster-cephfs` + `ReadWriteMany` for shared team workspaces.
- Attach GPU `HardwareProfile` annotations (`opendatahub.io/hardware-profile-name: nvidia-gpu-l40s-48gb`) when GPU capacity is available.
