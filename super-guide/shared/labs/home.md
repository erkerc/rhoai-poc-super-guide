## Before you start {#start}

Use a terminal signed in to the intended OpenShift cluster. Start in the workspace root with `oc`, `curl`, `jq`, `envsubst` and Python 3 installed.

~~~bash
cd deliverables/ai-poc-super-guide
oc whoami --show-server
oc get datasciencecluster
~~~

## Choose a lab {#labs}

Follow the setup order for a new PoC, or go straight to the task you need on an existing cluster.

{{lab-list}}

## Important highlights {#highlights}

- **Running the mortgage demo?** Open [the saved-agent exercise](guides/agent-management-runbook.html#saved-mortgage-agent). Use the deployment steps only when setting up the demo.
- **Sharing one GPU?** Schedule Qwen model changes during a maintenance window.
- **Running a benchmark?** Bring up MLflow before starting EvalHub.
