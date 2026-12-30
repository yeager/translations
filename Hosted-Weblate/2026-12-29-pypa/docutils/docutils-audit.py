import json,re,collections,io
from docutils.parsers.rst import Parser,roles
from docutils.utils import new_document
from docutils.frontend import get_default_settings
from docutils import nodes
a=json.load(open('/tmp/pypa-full-audit.json'))
for name in set(re.findall(r':([a-zA-Z][a-zA-Z0-9_:.-]*):`', '\n'.join(u['source'][0]+' '+u['target'][0] for u in a))):
 roles.register_local_role(name,roles.generic_custom_role)
settings=get_default_settings(Parser);settings.halt_level=6;settings.report_level=2;settings.warning_stream=io.StringIO()
def issues(t):
 d=new_document('fragment',settings=settings);Parser().parse(t,d)
 return collections.Counter((n.get('level'),n.children[0].astext().split('\n')[0].split(': (')[-1][:160]) for n in d.findall(nodes.system_message) if n.get('level',0)>=2)
bad=[]
for u in a:
 if u['state']==100:continue
 x,y=issues(u['source'][0]),issues(u['target'][0])
 if y-x:bad.append((u['id'],list((y-x).elements())[:2]))
print('Target extra syntax warnings',len(bad))
for x in bad[:35]:print(x)
json.dump(bad,open('/tmp/pypa-docutils-results.json','w'),ensure_ascii=False,indent=2)
