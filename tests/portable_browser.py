from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from functools import partial
from http.server import ThreadingHTTPServer
import os,subprocess,json
from electroagent.server import App,Handler,ROOT

def main():
 with TemporaryDirectory() as t:
  app=App(ROOT/"examples",Path(t))
  try:
   with ThreadingHTTPServer(("127.0.0.1",0),partial(Handler,app=app)) as server:
    thread=Thread(target=server.serve_forever,daemon=True);thread.start()
    try:
     env=os.environ|{"EA_URL":"http://127.0.0.1:"+str(server.server_port)}
     r=subprocess.run(["node",str(ROOT/"tests/portable_browser.cjs")],capture_output=True,text=True,encoding="utf8",env=env,timeout=100)
     print(r.stdout,end="")
     if r.returncode:raise RuntimeError(r.stderr[:1200])
    finally:server.shutdown()
  finally:app.agent.pool.shutdown()
if __name__=="__main__":main()
