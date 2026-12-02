#!/usr/bin/env python3
"""Local webhook inbox with conservative header redaction."""
import argparse, json
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SECRET_HEADERS={"authorization","cookie","set-cookie","x-api-key","proxy-authorization"}
MAX_BODY=1024*1024

def safe_headers(headers):
    return {k:("[REDACTED]" if k.lower() in SECRET_HEADERS else v) for k,v in headers.items()}

def make_record(method,path,headers,body=b"",discard_body=False):
    return {"received_at":datetime.now(timezone.utc).isoformat(timespec="seconds"),"method":method,
            "path":path,"headers":safe_headers(headers),"body":None if discard_body else body[:MAX_BODY].decode("utf-8","replace"),
            "body_truncated":len(body)>MAX_BODY}

def handler_for(output,discard_body):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path=="/health":
                data=b'{"status":"ok"}'; self.send_response(200); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data); return
            self._capture()
        def do_POST(self): self._capture()
        def do_PUT(self): self._capture()
        def do_PATCH(self): self._capture()
        def do_DELETE(self): self._capture()
        def _capture(self):
            length=min(int(self.headers.get("Content-Length","0") or 0),MAX_BODY+1)
            body=self.rfile.read(length) if length else b""
            record=make_record(self.command,self.path,dict(self.headers.items()),body,discard_body)
            with open(output,"a",encoding="utf-8") as f: f.write(json.dumps(record,ensure_ascii=False)+"\n")
            self.send_response(202); self.send_header("Content-Length","0"); self.end_headers()
        def log_message(self,*args): pass
    return Handler

def main():
    p=argparse.ArgumentParser(description="Receive development webhooks on localhost.")
    p.add_argument("--host",default="127.0.0.1"); p.add_argument("--port",type=int,default=8765)
    p.add_argument("--out",default="inbox.jsonl"); p.add_argument("--discard-body",action="store_true")
    a=p.parse_args()
    if not 1<=a.port<=65535: p.error("port must be between 1 and 65535")
    server=ThreadingHTTPServer((a.host,a.port),handler_for(a.out,a.discard_body))
    print(f"Listening on http://{a.host}:{a.port}; writing {a.out}")
    try: server.serve_forever()
    except KeyboardInterrupt: print("\nStopping")
    finally: server.server_close()
if __name__=="__main__": main()
