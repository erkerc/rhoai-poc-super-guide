# Submodule 01 — Models-as-a-Service (MaaS)

Configures the GatewayClass (`openshift-default`), MaaS Gateway (`maas-default-gateway`),
TLS passthrough OpenShift Route, PostgreSQL API-key store, Redis 7 AOF Limitador backend,
and the CPU simulator baseline (`facebook-opt-125m-simulated`) with `MaaSModelRef`,
`MaaSSubscription`, and `MaaSAuthPolicy`.

## Customizable Parameters
- Replace `REPLACE_CLUSTER_DOMAIN` with your cluster ingress domain (`oc get ingresses.config/cluster -o jsonpath='{.spec.domain}'`), or run `../../scripts/configure.sh`.
- Adjust `tokenRateLimits` in `maas-governance.yaml` (default `100` tokens / `1m` for HTTP 429 burst demo).
- Apply with: `oc apply -k submodules/01-maas`
