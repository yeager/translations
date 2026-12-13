import json,re,urllib.request,urllib.error
from pathlib import Path
b=Path(__file__).parent
p=b/'fulltextsearch-live.json';data=json.loads(p.read_text());live=data['rows'];old_path=b/'fulltextsearch-reviewed.json';old_rows={r['source_id']:r for r in json.loads(old_path.read_text())['rows']} if old_path.exists() else {}
fix={
4:'Processens tidsgräns överskreds',
7:'Kärnappen för ramverket för fulltextsökning i Nextcloud.',
9:'Läs wikin för dokumentation om hur du installerar och konfigurerar fulltextsökning i Nextcloud.',
13:'Det gick inte att nå servern. Läs in sidan på nytt',
24:'Sökningen i {title} efter ”{search}” gav {total} resultat på {time} ms',
26:'Läs dokumentationen i wikin om hur du installerar och konfigurerar fulltextsökning i Nextcloud',
}
def forms(row,key):return row[key]
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  assert set(after)==set(src)=={'other'}, (i,set(after),set(src))
  after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,form,ph(s),ph(after.get(form,'')))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':'Radgranskad mot källtext, användningskontext, svensk grammatik och idiomatik, terminologi, skiljetecken och platshållare.'})
(b/'fulltextsearch-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'fulltextsearch','date':'2026-12-13','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Full Text Search\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'nextcloud-fulltextsearch-reviewed.sv.po').write_text('\n'.join(lines))
# Environment token read without printing.
env={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip().strip('"').strip("'")
token=env['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
verified=[]
for r in rows:
 if r['decision']!='change':continue
 url=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'}),timeout=120) as z:current=json.load(z)['data']['attributes'].get('strings') or {}
 allowed=[r['target_before'],r['target_after']];previous=old_rows.get(r['source_id']);
 if previous:allowed.append(previous.get('target_after',{}))
 allowed += {13:[{'other':'Det gick inte att nå servern. Läs in sidan på nytt.'}],26:[{'other':'Läs dokumentationen i wikin om installation och konfiguration av fulltextsökning i din Nextcloud'},{'other':'Läs dokumentationen i wikin om hur du installerar och konfigurerar fulltextsökning i Nextcloud.'}]}.get(r['position'],[])
 if current not in allowed:raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with urllib.request.urlopen(urllib.request.Request(url,data=body,headers=headers,method='PATCH'),timeout=120) as z:z.read()
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'rows':len(rows),'corrections':len(fix),'sent_and_readback_verified':verified},ensure_ascii=False))
