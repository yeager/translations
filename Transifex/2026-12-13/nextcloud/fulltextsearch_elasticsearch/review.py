import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'fulltextsearch_elasticsearch-live.json').read_text())['rows']
fix={
3:{'one':'%n dokument måste indexeras igen för att innehållet ska bli sökbart. Kör "%s".','other':'%n dokument måste indexeras igen för att innehållet ska bli sökbart. Kör "%s".'},
4:'Det gick inte att kontrollera Elasticsearch-inläsningspipelinen: %s',
5:'Inläsningspipelinen saknas i Elasticsearch, så dokumentens innehåll kan inte indexeras. Skapa den genom att köra "%s".',
6:'Inläsningspipelinen i Elasticsearch är inaktuell. Uppdatera den och indexera alla dokument på nytt genom att köra "%s".',
7:'Inläsningspipelinen i Elasticsearch uppdateras nästa gång "%s" körs.',
13:'Ange autentiseringsuppgifter om autentisering krävs.',
15:'Indexets namn.',
16:'[Avancerat] Tokeniserare för analysatorn',
}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  if isinstance(fix[i],dict):
   assert set(src)==set(before)==set(fix[i]),(i,set(src),set(before),set(fix[i]));after.update(fix[i])
  else:
   assert set(src)==set(before)=={'other'},(i,set(src),set(before));after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,form,ph(s),ph(after.get(form,'')))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':'Radgranskad mot Nextcloud-appens Elasticsearch-kontext, svenska termer, grammatik, typografi, markup och platshållare.'})
(b/'fulltextsearch_elasticsearch-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'fulltextsearch_elasticsearch','date':'2026-12-13','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Full Text Search Elasticsearch\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'nextcloud-fulltextsearch-elasticsearch-reviewed.sv.po').write_text('\n'.join(lines))
env={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip().strip('"').strip("'")
t=env['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
for r in rows:
 if r['decision']!='change':continue
 url=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with urllib.request.urlopen(urllib.request.Request(url,data=body,headers=headers,method='PATCH'),timeout=120) as z:z.read()
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'rows':len(rows),'corrections_proposed':sum(r['decision']=='change' for r in rows),'sent_and_readback_verified':verified},ensure_ascii=False))
