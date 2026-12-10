"""Check live discovery for the llm project using the same API as the Playground MCP tab."""
import json
import subprocess
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

EXPECTED = {
    "llm-mortgage": ["mortgage_compliance", "mortgage_loan_scoring"],
    "llm-openshift": ["pods_list_in_namespace"],
    "llm-openshift-user": None,
    "llm-status": ["poc_status"],
}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def oc(*args):
    return subprocess.check_output(["oc", *args], text=True).strip()


def main():
    domain = oc("get", "ingress.config.openshift.io", "cluster", "-o", "jsonpath={.spec.domain}")
    host = oc("-n", "openshift-ingress", "get", "route", "data-science-gateway", "-o", "jsonpath={.spec.host}")
    if host != "rh-ai." + domain:
        raise SystemExit("Verify the dashboard hostname for this installation before sending credentials.")
    endpoint = "https://" + host + "/gen-ai/api/v1/"
    dashboard_headers = {"Authorization": "Bearer " + oc("whoami", "-t")}
    gateway_token = oc("-n", "my-agent-project", "create", "token", "poc-client",
                       "--audience=poc-mcp-gateway", "--duration=10m")
    opener = build_opener(NoRedirect)

    def get(path, url=None, credential=None):
        query = {"namespace": "llm"}
        headers = dashboard_headers.copy()
        if url:
            query["server_url"] = url
        if credential:
            headers["X-MCP-Bearer"] = credential
        request = Request(endpoint + path + "?" + urlencode(query), headers=headers)
        try:
            with opener.open(request, timeout=45) as response:
                return json.load(response)["data"]
        except HTTPError as error:
            raise SystemExit(f"Dashboard {path} returned HTTP {error.code}") from None

    catalog = {entry["name"]: entry["url"] for entry in get("aaa/mcps")["servers"]}
    for name, expected_tools in EXPECTED.items():
        url = "http://playground-mcp.llm.svc:8080/" + name.removeprefix("llm-") + "/mcp"
        if name == "llm-openshift-user":
            url = "https://openshift-mcp-user.llm.svc:8443/mcp"
        if catalog.get(name) != url:
            raise SystemExit(f"Check the catalog address for {name}.")
        unauthenticated = get("mcp/status", url)
        credential = {"llm-status": "Bearer " + gateway_token,
                      "llm-openshift-user": dashboard_headers["Authorization"]}.get(name)
        if credential and unauthenticated.get("error_details", {}).get("status_code") != 401:
            raise SystemExit(f"Expected an authentication challenge for {name}, received {unauthenticated}.")
        status = get("mcp/status", url, credential) if credential else unauthenticated
        if status.get("status") != "connected":
            raise SystemExit(f"Could not connect to {name}: {status.get('error_details', {}).get('code')}.")
        listing = get("mcp/tools", url, credential)
        names = sorted(tool["name"] for tool in listing.get("tools") or [])
        if expected_tools is None:
            if len(set(names)) != 101 or len(names) != 101:
                raise SystemExit(f"{name} expected 101 distinct tools from the pinned image, received {len(set(names))}.")
            required = {"pods_list_in_namespace", "resources_get", "pods_run", "tekton_pipeline_start"}
            if not required.issubset(names):
                raise SystemExit(f"{name} missing native tools: {sorted(required - set(names))}")
        elif names != expected_tools:
            raise SystemExit(f"{name} expected {expected_tools}, received {names}.")
        print(f"{name} connected: {', '.join(names)}")


if __name__ == "__main__":
    main()
