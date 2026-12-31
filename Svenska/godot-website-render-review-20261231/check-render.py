from pathlib import Path
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
import functools,threading,subprocess,tempfile,os,json
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
class Page(HTMLParser):
 def __init__(self):super().__init__();self.lang=None;self.swedish=None;self.labels=[];self.in_label=False;self.text=[];self.title='';self.in_title=False
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='html':self.lang=a.get('lang')
  if tag=='span' and 'localize-language-label' in a.get('class',''):self.in_label=True;self.text=[]
  if tag=='title':self.in_title=True
 def handle_endtag(self,tag):
  if tag=='span' and self.in_label:
   self.labels.append(''.join(self.text));self.in_label=False
  if tag=='title':self.in_title=False
 def handle_data(self,data):
  if self.in_label:self.text.append(data)
  if self.in_title:self.title+=data
root=Path(os.environ['GODOT_SITE']).resolve()
chrome=os.environ.get('CHROME_BIN',str(Path.home()/'.cache/ms-playwright/chromium-1260/chrome-linux64/chrome'))
server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(root)))
thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
try:
 with tempfile.TemporaryDirectory(prefix='godot-browser-') as profile:
  result=subprocess.run([chrome,'--headless','--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--disable-background-networking','--no-first-run','--user-data-dir='+profile,'--virtual-time-budget=3000','--dump-dom',f'http://127.0.0.1:{server.server_port}/sv/'],capture_output=True,text=True,timeout=60)
  if result.returncode:raise RuntimeError('Chromium exit '+str(result.returncode)+': '+result.stderr[-1000:])
  p=Page();p.feed(result.stdout)
  report={'lang':p.lang,'title':p.title,'language_labels':p.labels,'has_swedish_selector':'Svenska' in p.labels}
  assert p.lang=='sv' and 'fri spelmotor' in p.title and 'Svenska' in p.labels and 'English' in p.labels,report
  print(json.dumps(report,ensure_ascii=False,indent=2))
finally:server.shutdown();server.server_close()
