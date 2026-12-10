## Run the saved mortgage agent {#saved-mortgage-agent}

1. In the [llm Playground](https://rh-ai.apps.ocp.7r8vt.sandbox3636.opentlc.com/gen-ai-studio/playground/llm), open **Settings → Load agent → Fed Aura Mortgage Review**.
2. Under **Model**, confirm **Qwen3.8-27B-NVFP4** and the **qwen3-8-27b-poc** subscription. Under **MCP**, check **llm-mortgage**. The header should show **2 tools enabled**.
3. Send the prompt below. Read the scoring recommendation, the compliance conditions and the final decision owner in Qwen’s reply.

~~~text Playground prompt
Review synthetic mortgage application #3730 for Maria. /no_think
~~~

## Choose an MCP server {#playground-mcp}

Under **Settings → MCP**, check the server you want. For entries with a lock, select **Authorize → Save**, then check the server row.

| Server | Use it for | Credential |
| --- | --- | --- |
| **llm-mortgage** | Loan scoring and compliance | Automatic gateway credential |
| **llm-openshift** | List pods in `llm` | Automatic |
| **llm-openshift-user** | Native OpenShift tools, including writes | Your own OpenShift token and permissions |
| **llm-status** | Call `poc_status` | Short-lived PoC gateway token |

For **llm-status**, issue the token in a terminal. For **llm-openshift-user**, use the token from your own `oc` login. Enter credentials in **Access token**.

~~~bash Status server only
oc -n my-agent-project create token poc-client \
  --audience=poc-mcp-gateway --duration=15m
~~~

## Save the agent on a new project setup {#mortgage-3730}

If the tools are missing, [set up the agent environment](agent-setup.html) first.

1. In project **llm**, choose **Qwen3.8-27B-NVFP4** and the **qwen3-8-27b-poc** subscription.
2. On **Prompt**, load **fed-aura-mortgage-review** version 1, or save the instructions below as that prompt.
3. Enable only **mortgage_loan_scoring** and **mortgage_compliance** on **llm-mortgage**. Set temperature to **0**.
4. Select **Save as new agent**, enter **Fed Aura Mortgage Review**, then **Save**.

~~~text Agent instructions
For each synthetic application, call mortgage_loan_scoring and
mortgage_compliance once each with the supplied application ID.
Give Maria the loan amount, score, risk tier, compliance recommendation,
outstanding document conditions and final decision owner. /no_think
~~~

## Important highlights {#highlights}

- The mortgage credential rotates inside the project router. Both tools stay behind the MCP gateway.
- For `llm-openshift-user`, select only the tools your task needs. The caller’s OpenShift permissions and the image’s default destructive-operation filter apply.
- For a guardrails exercise, [send two inputs to NeMo](agent-setup.html#guardrails).
