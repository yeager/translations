import json, re, html
from pathlib import Path
import polib
base=Path(__file__).parent
po=polib.pofile(str(base/'gweather-locations.main.sv.reviewed.po'))
entries=[e for e in po if not e.obsolete and e.msgid]
tmx=Path('/home/yeager/.codex/worktrees/gnome-tm-libgda-main-20261204/sv-gnome.tmx').read_text(encoding='utf-8')
project_review='gnome:reviewed/gweather-locations/main/locations'
project_generic='gnome:gweather-locations'
rows=[]
for i in range(4481,4561):
 e=entries[i-1]
 needle='<tuv xml:lang="en"><seg>'+html.escape(e.msgid,quote=False)+'</seg></tuv>'
 start=0; candidates=[]
 while True:
  pos=tmx.find(needle,start)
  if pos<0: break
  a=tmx.rfind('<tu',0,pos); b=tmx.find('</tu>',pos)
  if a<0 or b<0: break
  block=tmx[a:b+5]
  if ('type="project">'+project_review+'<' in block or 'type="project">'+project_generic+'<' in block):
   ctx=re.search(r'<prop type="gettext-context">(.*?)</prop>',block,re.S)
   context=html.unescape(ctx.group(1)) if ctx else ''
   pr=project_review if project_review in block else project_generic
   sv=re.search(r'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',block,re.S)
   candidates.append({'project':pr,'context':context,'target':html.unescape(sv.group(1)) if sv else ''})
  start=pos+len(needle)
 rows.append({'index':i,'context':e.msgctxt or '', 'source':e.msgid,'current':e.msgstr,'exact_context_match':any(c['context']==(e.msgctxt or '') for c in candidates),'candidates':candidates})
out={'component':'gweather-locations/main/locations','batch':'4481-4560','tmx':'github/yeager/swedish-tm main @ f973f755','rows':rows,'exact_matches':sum(r['exact_context_match'] for r in rows),'no_exact_match':sum(not r['exact_context_match'] for r in rows)}
(base/'tm-match-batch-4481-4560.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(out['exact_matches'],out['no_exact_match'])
for r in rows:
 if not r['exact_context_match']:
  print(r['index'],repr(r['context']),repr(r['source']),repr(r['current']),r['candidates'])
