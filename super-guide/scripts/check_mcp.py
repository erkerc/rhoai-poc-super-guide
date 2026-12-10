"""Exercise MCP initialize, discovery and a harmless tool through a local port-forward."""
import argparse
import json
import os
from urllib.error import HTTPError
from urllib.request import Request, urlopen


def request(url, method, params, headers, notification=False):
    message = {"jsonrpc": "2.0", "method": method, "params": params}
    if not notification:
        message["id"] = 1
    req = Request(url, data=json.dumps(message).encode(), headers=headers)
    try:
        response = urlopen(req, timeout=15)
    except HTTPError as exc:
        return exc.code, exc.headers, None
    with response:
        body = response.read(65536).decode()
        if body.startswith("event:") or body.startswith("data:"):
            body = next((line[5:].strip() for line in body.splitlines() if line.startswith("data:")), "")
        return response.status, response.headers, json.loads(body) if body else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backend", action="store_true", help="Use port 18992 for the tool service. The gateway uses port 18993.")
    args = parser.parse_args()
    url = "http://127.0.0.1:" + ("18992" if args.backend else "18993") + "/mcp"
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    init = {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "poc-check", "version": "1"}}
    if not args.backend:
        headers["Host"] = "mcp.example.com"
        status, _, _ = request(url, "initialize", init, headers)
        print("Anonymous initialization", status)
        if status not in (401, 403):
            raise SystemExit("Gateway did not return the expected authentication challenge.")
        headers["Authorization"] = "Bearer " + os.environ["POC_MCP_TOKEN"]
    code, metadata, data = request(url, "initialize", init, headers)
    if code != 200 or not data or "result" not in data:
        raise SystemExit(f"Initialization failed (HTTP {code}).")
    print("Initialized", data["result"]["serverInfo"]["name"])
    headers["MCP-Protocol-Version"] = data["result"]["protocolVersion"]
    if metadata.get("Mcp-Session-Id"):
        headers["Mcp-Session-Id"] = metadata["Mcp-Session-Id"]
        code, _, _ = request(url, "notifications/initialized", {}, headers, notification=True)
        if code not in (200, 202, 204):
            raise SystemExit(f"Initialization notification failed (HTTP {code}).")
    name = "status" if args.backend else "poc_status"
    code, _, data = request(url, "tools/list", {}, headers)
    tools = [row["name"] for row in (data or {}).get("result", {}).get("tools", [])]
    print("Discovery", code, tools)
    if name not in tools:
        raise SystemExit(f"Missing {name}.")
    if not args.backend:
        view_headers = {**headers, "X-Mcp-Virtualserver": "mcp-system/poc-tools"}
        code, _, view = request(url, "tools/list", {}, view_headers)
        visible = [row["name"] for row in (view or {}).get("result", {}).get("tools", [])]
        print("Virtual server discovery", code, visible)
        if code != 200 or visible != [name]:
            raise SystemExit("Virtual server tool filter did not return the expected catalog.")
    code, _, data = request(url, "tools/call", {"name": name, "arguments": {}}, headers)
    result = (data or {}).get("result", {})
    content = [item.get("text") for item in result.get("content", [])]
    print("Tool call", code, content)
    if code != 200 or result.get("isError") or "PoC tool online" not in content:
        raise SystemExit("Tool call failed.")


if __name__ == "__main__":
    main()
