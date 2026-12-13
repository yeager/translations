import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'guests-live.json').read_text())['rows']
fix={
63:'Gästanvändaren måste läggas till i minst en grupp',64:'Gästen har lagts till',
70:'Ett fel inträffade. Försök igen',
80:'Gäster är enkla konton med begränsade behörigheter som du kan skapa åt personer utanför din Nextcloud-instans.',
81:'De får inget eget lagringsutrymme, men kan logga in och samarbeta kring filer, mappar och chattar som du delar med dem.',
84:'Det går inte att skapa gästkonton när inställningen ”Begränsa konton till att endast dela med konton i sina grupper” är aktiverad.',
85:'Endast gruppadministratörer får skapa gästkonton, och gäster måste läggas till i minst en grupp där den som skapade delningen är gruppadministratör.',
86:'Gästkonton kan komma åt monterad extern lagring',
90:'Begränsa vilka grupper som får skapa gästkonton',91:'Välj grupper som får skapa gästkonton',
92:'Begränsa gästers åtkomst till appar på tillåtelselistan',94:'Redigera tillåtelselistan',95:'Bekräfta tillåtelselistan',96:'Återställ tillåtelselistan',
99:'En användare med detta ID eller denna e-postadress finns redan',100:'Gästen kommer snart att konverteras till ett vanligt konto med kontonamnet ”{userId}”'}
why={63:'Rättade numerus och gjorde instruktionen fullständig.',64:'Ersatte det engelsknära participfragmentet med en naturlig status.',70:'Återgav källans uppmaning med en fullständig svensk instruktion och utan att lägga till slutpunkt.',80:'Rättade det oidiomatiska ”ge till” och behöll betydelsen.',81:'Använde den idiomatiska frasen ”samarbeta kring” för gemensamt arbete i delat innehåll.',84:'Gjorde inställningens villkor begripligt och använde svenska citattecken.',85:'Rättade meningsbyggnaden och förtydligade gruppadministratörens roll.',86:'Använde etablerad svensk term i singular för extern lagring.',90:'Tog bort den överflödiga upprepningen ”till endast”.',91:'Förtydligade vilka grupper som avses i inställningen.',92:'Förtydligade att det är appar på tillåtelselistan som gäster får komma åt.',94:'Använde bestämd form konsekvent med termen tillåtelselista.',95:'Använde bestämd form konsekvent med termen tillåtelselista.',96:'Rättade terminologin så den följer tillåtelselista.',99:'Tog bort en tillagd slutpunkt som saknas i källan.',100:'Använde svenska typografiska citattecken runt platshållaren.'}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live[60:101],61):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:assert set(src)==set(before)=={'other'};after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 assert src['other'].count('\n')==after['other'].count('\n'),(i,src['other'].count('\n'),after['other'].count('\n'))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'guests-batch-0002-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'guests','date':'2026-12-13','batch':'61-101','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Guests\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'guests-batch-0002.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
for r in rows:
 if r['decision']!='change':continue
 u=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with urllib.request.urlopen(urllib.request.Request(u,data=body,headers=H,method='PATCH'),timeout=120) as z:z.read()
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'reviewed_rows':len(rows),'changed_rows':sum(r['decision']=='change' for r in rows),'sent_and_readback_verified':verified},ensure_ascii=False))
