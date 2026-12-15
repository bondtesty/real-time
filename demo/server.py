"""Local sandbox, no OS actions. Optional OpenAI-compatible vision endpoint."""
import argparse, json, os, pathlib, urllib.request, re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
try:
    from .vision import observe
except ImportError:
    from vision import observe
ROOT = pathlib.Path(__file__).resolve().parent

def decide(payload, endpoint=None, model=None):
    command = payload['command'].strip().lower()
    if not endpoint:
        match = re.search(r'\b(red|green|blue)\b', command)
        color = match.group(1) if match else None
        return {'action':'click','color':color} if color in payload['colors'] else {'action':'wait'}
    prompt = ('You control ONLY a sandbox canvas. Given the instruction and screenshot, return JSON only: '
              '{"action":"click","color":"red|green|blue"} or {"action":"wait"}. '
              'Click only if the requested color is currently present. Instruction: '+payload['command'])
    body = {'model':model,'messages':[{'role':'user','content':[{'type':'text','text':prompt},{'type':'image_url','image_url':{'url':payload['image']}}]}], 'temperature':0,'max_tokens':100}
    req = urllib.request.Request(endpoint.rstrip('/')+'/chat/completions',data=json.dumps(body).encode(),headers={'Content-Type':'application/json','Authorization':'Bearer '+os.getenv('VLLM_API_KEY','EMPTY')})
    with urllib.request.urlopen(req,timeout=30) as r: raw=json.load(r)['choices'][0]['message']['content']
    raw=raw.strip().removeprefix('\x60\x60\x60json').removeprefix('\x60\x60\x60').removesuffix('\x60\x60\x60').strip()
    result=json.loads(raw)
    if not isinstance(result,dict) or result.get('action') not in ('click','wait'): raise ValueError('Invalid model action')
    if result['action']=='click' and result.get('color') not in ('red','green','blue'): raise ValueError('Invalid color')
    return result

class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, payload):
        data=json.dumps(payload).encode(); self.send_response(status); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path=='/health': return self.send_json(200,{'backend':'vlm' if self.server.endpoint else 'mock'})
        if self.path not in ('/', '/vision'): return self.send_json(404,{'error':'not found'})
        data=(ROOT/('vision.html' if self.path=='/vision' else 'index.html')).read_bytes(); self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_POST(self):
        if self.path not in ('/decide','/observe'): return self.send_json(404,{'error':'not found'})
        if self.headers.get('Content-Type','').split(';')[0] != 'application/json': return self.send_json(415,{'error':'expected application/json'})
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=2_000_000: return self.send_json(400,{'error':'invalid size'})
            payload=json.loads(self.rfile.read(size))
            if self.path=='/observe': return self.send_json(200,observe(payload,self.server.endpoint,self.server.model))
            if not isinstance(payload.get('command'),str) or not isinstance(payload.get('colors'),list) or not isinstance(payload.get('image'),str) or not payload['image'].startswith('data:image/png;base64,'): raise ValueError('Invalid observation')
            return self.send_json(200,decide(payload,self.server.endpoint,self.server.model))
        except (ValueError, KeyError, TypeError) as exc: return self.send_json(400,{'error':str(exc)})
        except Exception as exc: return self.send_json(502,{'error':str(exc)})

def main():
    p=argparse.ArgumentParser(); p.add_argument('--port',type=int,default=8765); p.add_argument('--endpoint'); p.add_argument('--model'); a=p.parse_args()
    if a.endpoint and not a.model: p.error('--model required with --endpoint')
    with ThreadingHTTPServer(('127.0.0.1',a.port),Handler) as server:
        server.endpoint=a.endpoint; server.model=a.model
        print(f'http://127.0.0.1:{a.port} ({"VLM" if a.endpoint else "MOCK"})',flush=True); server.serve_forever()
if __name__=='__main__': main()
