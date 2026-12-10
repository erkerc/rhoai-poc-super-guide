"""Submit application 3730 from the sandbox and correlate both tools with gateway audit logs."""
import json
import re
import subprocess
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, build_opener

from client import NoRedirect

ROOT=Path(__file__).resolve().parent
EXPECTED={"mortgage_loan_scoring","mortgage_compliance"}


def oc(*args):
    return subprocess.check_output(["oc",*args],text=True).strip()


def model_key_request(method, path, payload=None):
    domain=oc("get","ingress.config.openshift.io","cluster","-o","jsonpath={.spec.domain}")
    host=oc("-n","openshift-ingress","get","route","maas-gateway-route","-o","jsonpath={.spec.host}")
    if host!="maas."+domain:
        raise SystemExit("Unexpected MaaS route")
    headers={"Content-Type":"application/json","Authorization":"Bearer "+oc("whoami","-t")}
    req=Request("https://"+host+"/maas-api/v1/api-keys"+path,headers=headers,method=method,
                data=json.dumps(payload).encode() if payload is not None else None)
    with build_opener(NoRedirect).open(req,timeout=20) as resp:
        data=resp.read()
        return json.loads(data) if data else {}


def run(marker):
    deployed = json.loads(oc("-n", "llm", "get", "configmap", "mortgage-3730-request", "-o", "json"))
    request = json.loads(deployed["data"]["request.json"])
    if request != json.loads((ROOT / "request.json").read_text()):
        raise SystemExit("The deployed request differs from request.json. Reapply the demo manifests.")
    token=oc("-n","my-agent-project","create","token","poc-client","--audience=poc-mcp-gateway","--duration=10m")
    key=model_key_request("POST","",{"name":marker.split("/")[-1],"subscription":"qwen3-8-27b-poc","expiresIn":"10m"})
    try:
        args=["oc","-n","llm","exec","-i","pod/agent-sandbox","-c","workspace","--","python3","-c",(ROOT/"client.py").read_text()]
        proc=subprocess.run(args,input=json.dumps({"request":request,"marker":marker,"model_key":key["key"],"gateway_token":token}),
                            text=True,stdout=subprocess.PIPE)
        if proc.returncode:
            raise SystemExit(f"Sandbox client exited with status {proc.returncode}")
        return json.loads(proc.stdout)
    finally:
        if key.get("id"):
            model_key_request("DELETE","/"+quote(str(key["id"]),safe=""))


def tool_data(output):
    value=json.loads(output) if isinstance(output,str) else output
    if isinstance(value,dict) and "application_id" in value:
        return value
    items=value["content"] if isinstance(value,dict) else value
    return json.loads(next(item["text"] for item in items if item["type"]=="text"))


def audit(since, marker):
    for _ in range(8):
        access=oc("-n","gateway-system","logs","-l","gateway.networking.k8s.io/gateway-name=mcp-gateway",
                  "-c","istio-proxy","--since-time="+since,"--tail=-1")
        broker=oc("-n","mcp-system","logs","deploy/mcp-gateway","--since-time="+since)
        tagged=[row for row in access.splitlines() if marker in row]
        hits={}
        for line in broker.splitlines():
            if not all(part in line for part in ("audit=true","status=200","server=llm/mortgage-tools",
                                                  "user=system:serviceaccount:my-agent-project:poc-client")):
                continue
            tool=re.search(r"\btool=(loan_scoring|compliance)\b",line)
            ident=re.search(r"\brequest_id=([0-9a-f-]+)\b",line)
            if tool and ident and any(ident[1] in row for row in tagged):
                hits["mortgage_"+tool[1]]=ident[1]
        if set(hits)==EXPECTED:
            return hits
        time.sleep(1)
    raise SystemExit("Missing correlated gateway audit records")


def main():
    since=datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00","Z")
    marker="mortgage-demo/"+str(uuid.uuid4())
    result=run(marker)
    if (result["status"] != "completed" or sorted(result["discovered"]) != sorted(EXPECTED)
            or sorted(call["name"] for call in result["calls"]) != sorted(EXPECTED)):
        raise SystemExit("OGX did not complete both tools: "+str([(c["name"],bool(c["error"])) for c in result["calls"]]))
    facts={}
    for call in result["calls"]:
        if call["error"] or call["server_label"]!="fed_aura" or json.loads(call["arguments"])!={"application_id":"3730"}:
            raise SystemExit("Unexpected tool invocation")
        data=tool_data(call["output"])
        if data["application_id"]!="3730":
            raise SystemExit("Unexpected fixture")
        call["output"]=data
        facts[call["name"]]=data
    score=facts["mortgage_loan_scoring"]
    compliance=facts["mortgage_compliance"]
    if (score["risk_score_100"] != 100 or score["loan_amount_usd"] != 380000 or score["risk_tier"] != "LOW-MODERATE"
            or len(compliance["open_conditions"]) != 2 or compliance["decision_owner"] != "Maria, underwriter"
            or compliance["compliance_verdict"] != "APPROVE_WITH_CONDITIONS" or compliance["decision_recorded"] is not False):
        raise SystemExit("Fixture results do not match the demo")
    answer = result["answer"].lower().replace("_", " ").replace(",", "")
    checks = {
        "amount": r"380000|380\s?k\b",
        "score": r"100\s*(?:/|out of)\s*100",
        "risk tier": r"low[\s–—-]+(?:to[\s–—-]+)?moderate",
        "recommendation": r"condition",
        "pay stub": r"pay[\s-]*stub",
        "pay stub dates": r"(?=.*\b30\b)(?=.*\b42\b)",
        "pest inspection": r"(pest|wood.destroying insect).*inspection|inspection.*(pest|wood.destroying insect)",
        "decision owner": r"maria",
    }
    for detail, pattern in checks.items():
        if not re.search(pattern, answer, re.DOTALL):
            raise SystemExit(f"Missing {detail} in the model handoff")
    print(json.dumps({**result, "submittedUTC": since, "toolChoice": "auto", "accessLogMarker": marker,
                      "auditRequestIds": audit(since, marker)}, indent=2))


if __name__=="__main__":
    main()
