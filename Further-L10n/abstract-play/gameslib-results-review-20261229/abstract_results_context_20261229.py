from pathlib import Path
import json,requests,polib,re,collections,subprocess
from auth import token
root=Path(__file__).resolve().parent
s=requests.Session();s.headers['Authorization']='Token '+token()
r=s.get('https://hosted.weblate.org/api/translations/abstract-play/gameslib-results/en/file/',timeout=90)
r.raise_for_status()
def flat(x,p=()):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+(k,))
 else:yield p,x
source=dict(flat(r.json()))
path=root/'abstract-results-complete-local.json'
target=json.loads(path.read_text())
changes={
'btt.PLACE.large':'{{player}} placerade en stor pjäs på {{where}} riktad mot {{how}}.',
'btt.PLACE.medium':'{{player}} placerade en medelstor pjäs på {{where}} riktad mot {{how}}.',
'btt.PLACE.small':'{{player}} placerade en liten pjäs på {{where}} riktad mot {{how}}.',
'camelot.USE.castle_move_one':'{{player}} har 1 drag in i borgen kvar.',
'camelot.USE.castle_move_other':'{{player}} har {{count}} drag in i borgen kvar.',
'spook.CAPTURE.lateral_opponent_one':'{{player}} fick 1 av motståndarens bollar fångad av Spooky på samma nivå vid {{where}}.',
'spook.CAPTURE.lateral_opponent_other':'{{player}} fick {{count}} av motståndarens bollar fångade av Spooky på samma nivå vid {{where}}.',
'spook.CAPTURE.lateral_self_one':'{{player}} fick 1 av sina egna bollar fångad av Spooky på samma nivå vid {{where}}.',
'spook.CAPTURE.lateral_self_other':'{{player}} fick {{count}} av sina egna bollar fångade av Spooky på samma nivå vid {{where}}.',
}
paths={'.'.join(k):k for k in source}
out=root/'abstract-results-context-20261229';out.mkdir(exist_ok=True)
q=polib.POFile();q.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
audit=[]
for key,new in changes.items():
 p=paths[key];node=target
 for k in p[:-1]:node=node[k]
 old=node[p[-1]]
 assert collections.Counter(re.findall(r'{{[^{}]+}}',source[p]))==collections.Counter(re.findall(r'{{[^{}]+}}',new)),key
 audit.append({'key':key,'source':source[p],'before':old,'after':new})
 node[p[-1]]=new
 q.append(polib.POEntry(msgctxt=key,msgid=source[p],msgstr=new))
q.save(str(out/'delta.po'))
(out/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(out/'text.txt').write_text('\n'.join(changes.values()))
codes={}
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(out/'delta.po')],'lint':['l10n-lint','--format','json',str(out/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(out/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(out/'text.txt')]}.items():
 v=subprocess.run(cmd,input=(out/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=60)
 (out/(name+'.out')).write_text(v.stdout);(out/(name+'.err')).write_text(v.stderr);codes[name]=v.returncode
assert codes['msgfmt']==0 and json.loads((out/'lint.out').read_text())['errors']==0,codes
path.write_text(json.dumps(target,ensure_ascii=False,indent=2)+'\n')
(out/'checks.json').write_text(json.dumps(codes,indent=2)+'\n')
print('Reviewed',len(audit))
