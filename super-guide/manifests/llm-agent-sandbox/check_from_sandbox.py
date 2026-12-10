import json, os
from urllib.request import Request, urlopen

endpoint = os.environ['OPENSHIFT_MCP_URL']
headers = {'Content-Type':'application/json','Accept':'application/json, text/event-stream'}

def rpc(method, params, ident=None):
    msg={'jsonrpc':'2.0','method':method,'params':params}
    if ident is not None: msg['id']=ident
    req=Request(endpoint,data=json.dumps(msg).encode(),headers=headers)
    with urlopen(req, timeout=12) as response:
        session=response.headers.get('Mcp-Session-Id')
        if session:headers['Mcp-Session-Id']=session
        if ident is None:return
        if 'event-stream' in response.headers.get('Content-Type',''):
            for line in response:
                if line.startswith(b'data:'):
                    obj=json.loads(line[5:])
                    if obj.get('id')==ident:break
        else:obj=json.load(response)
        if 'error' in obj:raise RuntimeError(obj['error'])
        return obj['result']

info=rpc('initialize',{'protocolVersion':'2025-03-26','clientInfo':{'name':'llm-sandbox-check','version':'1'},'capabilities':{}},1)
headers['MCP-Protocol-Version']=info['protocolVersion']
rpc('notifications/initialized',{})
tools=rpc('tools/list',{},2)['tools'];names=[t['name'] for t in tools]
print('Server',info['serverInfo'],'tools',names,flush=True)
assert 'pods_list_in_namespace' in names
data=rpc('tools/call',{'name':'pods_list_in_namespace','arguments':{'namespace':'llm'}},3)
assert not data.get('isError'),str(data)[:350]
content=' '.join(str(x.get('text','')) for x in data.get('content',[]))
expected=['agent-sandbox','openshift-mcp-server-','qwen3-8-27b-nvfp4-kserve-']
assert all(n in content for n in expected),content[:250]
print('Live pod listing matched',expected)
print('Sandbox has API token mount:',os.path.exists('/var/run/secrets/kubernetes.io/serviceaccount/token'))
