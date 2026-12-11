import json,re,time
from pathlib import Path
from xml.etree import ElementTree as ET
import requests
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text());receipt=json.loads((D/'apply-enemies-and-allies-receipt.json').read_text());rowmap={r['translation_id']:r for r in rows}
assert len(receipt)==172
assert all(rowmap[x['translation_id']]['target_forms']['other']==x['target'] for x in receipt)
# Persist current, project-wide stats from the Transifex API.
T=next(x.split('=',1)[1].strip() for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'}
u='https://rest.api.transifex.com/resource_language_stats';p={'filter[project]':'o:megaglest:p:megaglest-mods-techtrees','filter[language]':'l:sv'};stats=[]
while u:
 for attempt in range(6):
  try:
   x=requests.get(u,headers=H,params=p,timeout=60)
   if x.status_code in {429,500,502,503,504}:raise requests.HTTPError('retryable',response=x)
   x.raise_for_status();body=x.json();break
  except requests.RequestException:
   if attempt==5:raise
   time.sleep(min(2**attempt,30))
 stats.extend(body['data']);u=body.get('links',{}).get('next');p={}
(D/'stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
# Build a TMX segment file for this independently reviewed batch.
ET.register_namespace('xml','http://www.w3.org/XML/1998/namespace')
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'});body=ET.SubElement(root,'body')
for x in receipt:
 r=rowmap[x['translation_id']];tu=ET.SubElement(body,'tu',{'tuid':x['translation_id']})
 for name,value in [('project','MegaGlest Mods: Techtrees'),('resource',r['resource']),('key',r['key']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-11')]:ET.SubElement(tu,'prop',{'type':name}).text=value
 if r.get('context'):ET.SubElement(tu,'prop',{'type':'context'}).text=r['context']
 for lang,text in [('en',x['source']),('sv',x['target'])]:
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
ET.indent(root,space='  ')
standalone=D/'sv-transifex-meglest-techtrees-enemies-and-allies-20261211.tmx';standalone.write_bytes(b"<?xml version='1.0' encoding='utf-8'?>\n"+ET.tostring(root,encoding='utf-8')+b'\n')
# Update the root-level master TMX without reformatting existing content.
tm=Path('/home/yeager/.codex/worktrees/swedish-tm-publish-20261210/sv-transifex-reviewed.tmx');raw=tm.read_text(encoding='utf-8')
for x in receipt:
 if f'tuid="{x["translation_id"]}"' in raw:raise RuntimeError('Duplicate TMX id: '+x['translation_id'])
fragments=[ET.tostring(t,encoding='unicode') for t in list(body)];insert='\n'.join('    '+line for chunk in fragments for line in chunk.splitlines())+'\n';needle='  </body>'
if raw.count(needle)!=1:raise RuntimeError('Unexpected master TMX terminator')
tm.write_text(raw.replace(needle,insert+needle),encoding='utf-8')
for path in (standalone,tm):
 ids=[tu.get('tuid') for tu in ET.parse(path).findall('.//tu')]
 if len(ids)!=len(set(ids)):raise RuntimeError(f'Duplicate TMX IDs in {path}')
 if path==standalone and len(ids)!=len(receipt):raise RuntimeError('Standalone TMX count mismatch')
print(json.dumps({'updated':len(receipt),'resources':len({x['resource_id'] for x in receipt}),'standalone_units':len(receipt),'total':sum(x['attributes']['total_strings'] for x in stats),'translated':sum(x['attributes']['translated_strings'] for x in stats),'empty':sum(x['attributes']['untranslated_strings'] for x in stats),'reviewed':sum(x['attributes']['reviewed_strings'] for x in stats),'xml_valid':True},ensure_ascii=False))
