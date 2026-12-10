"""Read-only demo tools for fictional Fed Aura application 3730."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

DATA_FILE = Path(__file__).parent / "mortgage_3730.json"

def load_application(application_id: str) -> dict:
    data = json.loads(DATA_FILE.read_text())
    if application_id != data["application_id"]:
        return {"error": f"Application #{application_id} not found."}
    return data

def loan_scoring_tool(application_id: str) -> dict:
    app = load_application(application_id)
    if "error" in app: return app
    a = app["applicant"]
    score = (35 if a["credit_score"] >= 700 else 22) + (30 if a["dti_percent"] <= 41 else 0) \
          + (20 if a["residual_income_usd"] >= a["va_residual_income_minimum_usd"]*1.2 else 0) \
          + (15 if a["employment_years"] >= 2 and a["reserves_months"] >= 2 else 0)
    return {
        "tool": "loan_scoring_tool", "application_id": app["application_id"],
        "loan_type": app["loan_type"], "loan_amount_usd": app["loan_amount_usd"],
        "risk_score_100": score, "risk_tier": "LOW-MODERATE" if score >= 80 else "HIGH",
        "credit_score": a["credit_score"], "dti_percent": a["dti_percent"],
        "residual_income_usd": a["residual_income_usd"],
        "scoring_recommendation": "ELIGIBLE_FOR_APPROVAL" if score >= 80 else "REFER_TO_UNDERWRITER",
    }

def compliance_tool(application_id: str) -> dict:
    app = load_application(application_id)
    if "error" in app: return app
    d = app["documents_on_file"]
    conds = []
    if d["pay_stub_age_days"] > 30:
        conds.append(f"Provide updated pay stub dated within 30 days (current: {d['pay_stub_age_days']} days old)")
    if not d["va_pest_inspection_clearance"]:
        conds.append("Submit clear VA wood-destroying insect (pest) inspection report")
    return {
        "tool": "compliance_tool", "application_id": app["application_id"],
        "check_scope": "Fictional Fed Aura document checklist", "decision_owner": "Maria, underwriter", "decision_recorded": False, "open_conditions": conds,
        "compliance_verdict": "APPROVE_WITH_CONDITIONS" if conds else "CLEAR_TO_CLOSE",
    }

TOOLS = {
    "loan_scoring": ("Compute the fictional bank's risk score for application 3730.", loan_scoring_tool),
    "compliance": ("Check the fictional application's documents and return open conditions for Maria.", compliance_tool),
}
SCHEMA = {"type": "object", "properties": {"application_id": {"type": "string", "enum": ["3730"]}},
          "required": ["application_id"], "additionalProperties": False}


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, body=None):
        data = json.dumps(body).encode() if body is not None else b""
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self.reply(200 if self.path == "/health" else 405)

    def do_POST(self):
        if self.path.split("?")[0] != "/mcp":
            return self.reply(404)
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= 65536:
                return self.reply(413)
            req = json.loads(self.rfile.read(size))
            method = req["method"]
        except (KeyError, ValueError, TypeError):
            return self.reply(400)
        if "id" not in req:
            return self.reply(202)
        msg = {"jsonrpc": "2.0", "id": req["id"]}
        if method == "initialize":
            msg["result"] = {"protocolVersion": "2025-03-26", "capabilities": {"tools": {}},
                             "serverInfo": {"name": "fed-aura-mortgage-tools", "version": "1.0"}}
        elif method == "tools/list":
            msg["result"] = {"tools": [{"name": name, "description": desc, "inputSchema": SCHEMA, "annotations": {"readOnlyHint": True}}
                                       for name, (desc, _) in TOOLS.items()]}
        elif method == "tools/call":
            params = req.get("params")
            if not isinstance(params, dict) or not isinstance(params.get("name"), str) or params["name"] not in TOOLS:
                msg["error"] = {"code": -32602, "message": "Unknown tool"}
            elif params.get("arguments") != {"application_id": "3730"}:
                msg["result"] = {"isError": True, "content": [{"type": "text", "text": "Only demo application 3730 is available."}]}
            else:
                _, run = TOOLS[params["name"]]
                msg["result"] = {"content": [{"type": "text", "text": json.dumps(run("3730"))}]}
        elif method == "ping":
            msg["result"] = {}
        else:
            msg["error"] = {"code": -32601, "message": "Method unavailable"}
        self.reply(200, msg)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 9090), Handler).serve_forever()
