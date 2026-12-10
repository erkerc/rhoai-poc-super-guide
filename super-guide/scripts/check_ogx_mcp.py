"""Check Qwen's parsed tool call and OGX's remote invocation through a local OGX port-forward."""
import json
import re
import subprocess
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


CLIENT = build_opener(NoRedirect)
OGX = "http://127.0.0.1:18321/v1"
FIXTURE = Path(__file__).resolve().parents[1] / "manifests/11-ogx-poc-status.json"
EXPECTED = "PoC tool online"


def oc(*args):
    return subprocess.check_output(["oc", *args], text=True).strip()


def api(path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = Request(OGX + path, data=data, headers={"Content-Type": "application/json"})
    try:
        with CLIENT.open(req, timeout=120) as response:
            return json.load(response)
    except HTTPError as err:
        # OGX error payloads may reproduce request fields, including MCP credentials.
        print("OGX", path, "returned HTTP", err.code)
        raise SystemExit(1) from None


def check_chat(model):
    tool = {"type": "function", "function": {"name": "poc_status", "description": "Read the current PoC status.",
            "parameters": {"type": "object", "properties": {}, "additionalProperties": False}}}
    result = api("/chat/completions", {"model": model, "tools": [tool], "tool_choice": "auto",
                 "messages": [{"role": "user", "content": "Use poc_status to check the current deployment."}],
                 "temperature": 0, "max_tokens": 256})
    choice = result["choices"][0]
    calls = choice["message"].get("tool_calls") or []
    if len(calls) != 1 or choice["finish_reason"] != "tool_calls" or "<tool_call>" in (choice["message"].get("content") or ""):
        raise SystemExit("Expected one structured automatic function call.")
    call = calls[0]
    if not call.get("id") or call["function"]["name"] != "poc_status" or json.loads(call["function"]["arguments"]) != {}:
        raise SystemExit("Unexpected automatic function call.")
    return {"id": call["id"], "name": call["function"]["name"], "arguments": {}, "finishReason": choice["finish_reason"]}


def main():
    body = json.loads(FIXTURE.read_text())
    model = body["model"]
    if model not in [m["id"] for m in api("/models")["data"]]:
        raise SystemExit("The expected Qwen model is missing from OGX /models.")
    structured = check_chat(model)
    tool = body["tools"][0]
    if tool["server_url"] != "http://mcp-gateway-openshift-default.gateway-system.svc:8001/mcp" or tool["headers"]["Host"] != "mcp.example.com":
        raise SystemExit("Unexpected MCP gateway destination.")
    req_id = str(uuid.uuid4())
    agent = "poc-status-check/" + req_id
    tool["headers"]["User-Agent"] = agent
    tool["authorization"] = oc("-n", "my-agent-project", "create", "token", "poc-client",
                               "--audience=poc-mcp-gateway", "--duration=10m")
    since = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    response = api("/responses", body)
    output = response.get("output") or []
    calls = [item for item in output if item["type"] == "mcp_call"]
    discovery = [t["name"] for item in output if item["type"] == "mcp_list_tools" for t in item.get("tools", [])]
    answer = " ".join(c["text"] for item in output if item["type"] == "message"
                      for c in item.get("content", []) if c.get("type") == "output_text")
    if response.get("status") != "completed" or discovery != ["poc_status"] or len(calls) != 1:
        raise SystemExit("Unexpected OGX response status, discovery list, or number of MCP calls.")
    call = calls[0]
    if (call["name"] != "poc_status" or call["server_label"] != tool["server_label"] or call.get("error")
            or json.loads(call["arguments"]) != {} or EXPECTED not in str(call.get("output")) or EXPECTED not in answer):
        raise SystemExit("The remote status-tool result did not round-trip through the model.")
    # The gateway generates its own request IDs. Match the unique caller marker in
    # the proxy access log with the ID assigned to the successful broker call.
    audit_id = None
    for _ in range(5):
        access = oc("-n", "gateway-system", "logs", "-l", "gateway.networking.k8s.io/gateway-name=mcp-gateway",
                    "-c", "istio-proxy", "--tail=-1", "--since-time=" + since)
        broker = oc("-n", "mcp-system", "logs", "deploy/mcp-gateway", "--since-time=" + since)
        tagged = [line for line in access.splitlines() if agent in line]
        for line in broker.splitlines():
            if all(part in line for part in ("audit=true", "tool=status ", "status=200",
                   "server=mcp-test/poc-status", "user=system:serviceaccount:my-agent-project:poc-client")):
                match = re.search(r"\brequest_id=([0-9a-f-]+)\b", line)
                if match and any(match.group(1) in row for row in tagged):
                    audit_id = match.group(1)
                    break
        if audit_id:
            break
        time.sleep(1)
    if not audit_id:
        raise SystemExit("No matching tool call in the gateway access and broker audit logs.")
    print(json.dumps({"time": since, "model": model, "structuredAutoCall": structured,
                      "responseId": response["id"], "responseStatus": response["status"],
                      "discovery": discovery, "mcpCallId": call["id"], "tool": call["name"],
                      "toolResult": EXPECTED, "answer": answer, "accessLogMarker": agent, "gatewayAuditRequestId": audit_id}, indent=2))


if __name__ == "__main__":
    main()
