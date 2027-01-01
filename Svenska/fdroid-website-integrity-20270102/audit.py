from pathlib import Path
import polib,re,collections,json,requests
p=Path(__file__).resolve().parent
root=p.parent/'fdroid-weblate-po-upload-20270101'
links=re.compile(r'\]\(([^\s)]+)')
inline=re.compile(r'`([^`\n]+)`')
fences=re.compile(r'^```[^\n]*\n(.*?)^```',re.M|re.S)
flags=re.compile(r'(?<![\w-])--[a-zA-Z][\w-]*')
def code(s):
 return '\n'.join(x.split(' #',1)[0].rstrip() for x in s.splitlines() if not x.lstrip().startswith('#'))
report={}
for section in ['docs','pages','posts']:
 po=polib.pofile(str(root/f'website-{section}.sv.po'))
 differences={k:[] for k in ['links','inline','flags','fences']}
 for e in po:
  if e.obsolete:continue
  for label,extract in [('links',lambda s:collections.Counter(links.findall(s))),('inline',lambda s:collections.Counter(inline.findall(s))),('flags',lambda s:collections.Counter(flags.findall(s))),('fences',lambda s:[code(x) for x in fences.findall(s)])]:
   a,b=extract(e.msgid),extract(e.msgstr)
   if label=='fences':
    if a!=b:differences[label].append({'source':e.msgid[:160]})
   elif a-b:
    differences[label].append({'source':e.msgid[:160],'missing':list((a-b).elements()),'extra':list((b-a).elements())})
 report[section]={'entries':len(po),'differences':differences}
u='https://gitlab.com/api/v4/projects/fdroid%2Ffdroid-website/merge_requests/1688'
mr=requests.get(u,timeout=45);mr.raise_for_status()
pipes=requests.get(u+'/pipelines',timeout=45);pipes.raise_for_status()
report['merge_request']={k:mr.json().get(k) for k in ['state','draft','sha','merge_status','web_url']}
report['pipelines']=[{k:x.get(k) for k in ['id','status']} for x in pipes.json()]
(p/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
for s in ['docs','pages','posts']:
 print(s,report[s]['entries'],{k:len(v) for k,v in report[s]['differences'].items()})
