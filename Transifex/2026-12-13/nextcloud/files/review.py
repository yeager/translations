import json,re,urllib.request,urllib.error
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'files-live.json').read_text())['rows']
fix={
11:'Namn ändrat av {user}',
13:'”fjärrkonto”',
53:'Anpassning av filnamn för Windows har redan startat.',
54:'Ingen anpassning av filnamn för Windows pågår.',
74:'Externt delad',
90:'När hämtning är inaktiverad döljs alternativet för att hämta filer',
163:'Markera alla filer',
192:'Kolumnrubriker med knappar går att sortera.',
210:'Det gick inte att starta anpassningen av filnamn för Windows.',
211:'Det gick inte att uppdatera statusen för anpassningen av filnamn för Windows.',
212:'Anpassar filnamn för Windows.',
218:'Fel vid anpassning av filnamn för Windows',
223:'Observera att detta kan orsaka hög belastning på synkroniseringsklienterna.',
330:'Filen eller mappen finns redan i den här mappen',
351:'Öppna i webbläsaren',
}
why={
11:'Rättar en oklar sammansättning och anger att filens namn har ändrats.',
13:'Använder svenska citattecken.',
53:'Samordnar termen för filnamnsanpassning med Windows-stödets sammanhang.',
54:'Samordnar termen för filnamnsanpassning med Windows-stödets sammanhang.',
74:'Gör statusetiketten idiomatisk på svenska.',
90:'Förtydligar att alternativet gäller hämtning av filer.',
163:'Förenhetligar välj/markera med motsvarande avmarkeringskommando.',
192:'Gör tillgänglighetsbeskrivningen idiomatisk.',
210:'Samordnar termen och förtydligar att filnamnen anpassas för Windows.',
211:'Samordnar termen och förtydligar att filnamnen anpassas för Windows.',
212:'Samordnar termen och förtydligar att filnamnen anpassas för Windows.',
218:'Samordnar termen och förtydligar att filnamnen anpassas för Windows.',
223:'Använder svensk sammansättning för sync clients.',
330:'Använder ”mapp” i stället för ”katalog” i filgränssnittet.',
351:'Förtydligar att ”online” öppnar filen i webbgränssnittet.',
}
rows=[]
def placeholders(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  if 'other' not in after:raise ValueError((i,'expected singular other form'))
  after['other']=fix[i]
 for form,s in src.items():
  if placeholders(s)!=placeholders(after.get(form,'')):raise ValueError((i,form,'placeholder mismatch',placeholders(s),placeholders(after.get(form,''))))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if after!=before else 'keep','reason':why.get(i,'Radgranskad mot källtext, filhanteringssammanhang, terminologi, grammatik, typografi och platshållare; befintlig översättning behålls.')})
(b/'files-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'files','date':'2026-12-13','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Files\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'nextcloud-files-reviewed.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};writes=[];locked=[]
for r in rows:
 if r['decision']!='change':continue
 url=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=60) as z:cur=json.load(z)['data']['attributes'].get('strings')or{}
 if cur not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent change',r['position']))
 if cur!=r['target_after']:
  payload={'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}}
  try:
   with urllib.request.urlopen(urllib.request.Request(url,data=json.dumps(payload,ensure_ascii=False).encode(),headers=H,method='PATCH'),timeout=60) as z:z.read()
  except urllib.error.HTTPError as ex:
   if ex.code==403:locked.append(r['position']);continue
   raise
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=60) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback',r['position']))
 writes.append(r['position'])
print(json.dumps({'rows':len(rows),'changes_proposed':len(fix),'sent_readback':writes,'locked':locked}))
