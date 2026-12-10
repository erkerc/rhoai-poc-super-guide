## Prepare a project {#project}

In **OpenShift AI → Projects**, select a project where you can create workbenches. Use its namespace in the terminal.

~~~bash
read -r -p "Workbench project: " WB_PROJECT
oc auth can-i create notebooks.kubeflow.org -n "$WB_PROJECT"
oc -n "$WB_PROJECT" get pvc
oc -n redhat-ods-applications get hardwareprofiles
~~~

## Create the workbench {#launch}

1. Open **Workbenches → Create workbench** and enter a name.
2. Select a Jupyter image and a hardware profile. Choose a CPU profile for this exercise so the Qwen serving GPU stays available.
3. Add persistent storage for notebooks. Attach a data connection if your notebook needs object storage.
4. Create the workbench, wait for **Running**, and choose **Open**.

## Run the first cell {#poc-workflow}

Create a Python notebook and check its working directory.

~~~python Workbench cell
from pathlib import Path

print(Path.cwd())
~~~

In your terminal, inspect the notebook, pod and storage in the same namespace.

~~~bash
oc -n "$WB_PROJECT" get notebook,pod,pvc
~~~

## Important highlights {#highlights}

- Save the notebook on its attached volume before stopping the workbench.
- To track experiments from this workbench, follow [Log a run and register a version](mlflow-runbook.html#step-3).
