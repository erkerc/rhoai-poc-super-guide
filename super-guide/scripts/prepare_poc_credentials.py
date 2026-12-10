"""Create dedicated PoC database credentials and subscription-limited MaaS keys."""
import argparse
import json
import secrets
import subprocess
import uuid
from urllib.request import HTTPRedirectHandler, Request, build_opener

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

def oc(*args):
    return subprocess.check_output(["oc", *args], text=True).strip()

def exists(namespace, name):
    return bool(oc("-n", namespace, "get", "secret", name, "--ignore-not-found", "-o", "name"))

def create(namespace, name, fields):
    manifest = {"apiVersion": "v1", "kind": "Secret",
                "metadata": {"name": name, "namespace": namespace, "labels": {"ogx.io/watch": "true"}},
                "type": "Opaque", "stringData": fields}
    subprocess.run(["oc", "create", "-f", "-", "-o", "name"], input=json.dumps(manifest), text=True, check=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--renew-maas-keys", action="store_true",
                        help="Issue fresh 24-hour keys for the two PoC workloads, preserving database passwords.")
    renew = parser.parse_args().renew_maas_keys
    for namespace, name in [("rhoai-model-registries", "poc-registry-db-credentials"),
                            ("my-agent-project", "poc-ogx-db-credentials")]:
        if not exists(namespace, name):
            create(namespace, name, {"password": secrets.token_urlsafe(36)})
    host = oc("-n", "openshift-ingress", "get", "route", "maas-gateway-route", "-o", "jsonpath={.spec.host}")
    domain = oc("get", "ingress.config.openshift.io", "cluster", "-o", "jsonpath={.spec.domain}")
    if host != "maas." + domain:
        raise ValueError("Verify the MaaS route hostname against the cluster ingress domain.")
    opener = build_opener(NoRedirect)
    token = oc("whoami", "-t")
    for namespace in ("llm-eval", "my-agent-project"):
        found = exists(namespace, "poc-qwen-key")
        if found and not renew:
            continue
        payload = {"name": "super-guide-" + namespace + "-" + uuid.uuid4().hex[:8],
                   "subscription": "qwen3-8-27b-poc", "expiresIn": "24h"}
        req = Request("https://" + host + "/maas-api/v1/api-keys", data=json.dumps(payload).encode(),
                      headers={"Content-Type": "application/json", "Authorization": "Bearer " + token})
        with opener.open(req, timeout=25) as resp:
            key = json.load(resp)
        if found:
            subprocess.run(["oc", "-n", namespace, "patch", "secret", "poc-qwen-key", "--type=merge",
                            "--patch-file=/dev/stdin", "-o", "name"], text=True, check=True,
                           input=json.dumps({"stringData": {"api-key": key["key"]}}))
        else:
            create(namespace, "poc-qwen-key", {"api-key": key["key"]})
        print(namespace, "MaaS key expires", key.get("expiresAt", "in 24h"), flush=True)

if __name__ == "__main__":
    main()
