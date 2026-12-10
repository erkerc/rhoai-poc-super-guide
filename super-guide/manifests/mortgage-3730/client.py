"""Run inside the llm sandbox. Receive scoped credentials through standard input."""
import json
import sys
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def main():
    message = json.load(sys.stdin)
    body = message["request"]
    gateway = body["tools"][0]
    if (gateway["server_url"] != "http://mcp-gateway-openshift-default.gateway-system.svc:8001/mcp"
            or gateway["headers"]["Host"] != "mcp.example.com" or body["store"] is not False):
        raise SystemExit("Unexpected MCP destination or storage option")
    gateway["authorization"] = message["gateway_token"]
    gateway["headers"]["User-Agent"] = message["marker"]
    headers = {"Content-Type":"application/json",
               "X-OGX-Provider-Data":json.dumps({"vllm_api_token":message["model_key"]})}
    req = Request("http://lsd-genai-playground-service.llm.svc:8321/v1/responses",
                  data=json.dumps(body).encode(),headers=headers)
    try:
        with build_opener(NoRedirect).open(req,timeout=160) as resp:
            result=json.load(resp)
    except HTTPError as err:
        detail=err.read(5000).decode(errors="replace")
        for token in (message["gateway_token"],message["model_key"]):
            detail=detail.replace(token,"[redacted]")
        raise SystemExit(f"OGX HTTP {err.code}: {detail[:450]}") from None
    output=result.get("output",[])
    calls=[{k:item.get(k) for k in ("name","id","server_label","arguments","output","error")}
           for item in output if item["type"]=="mcp_call"]
    answer=" ".join(c["text"] for item in output if item["type"]=="message"
                    for c in item.get("content",[]) if c["type"]=="output_text")
    listed=[t["name"] for item in output if item["type"]=="mcp_list_tools" for t in item.get("tools",[])]
    print(json.dumps({"responseId":result["id"],"status":result["status"],"model":result["model"],
                      "discovered":listed,"calls":calls,"answer":answer}))


if __name__ == "__main__":
    main()
