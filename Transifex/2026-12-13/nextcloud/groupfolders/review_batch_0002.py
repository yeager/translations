import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'groupfolders-live.json').read_text())['rows']
fix={
62:'Ta bort ”{mountPoint}”',63:'Ta bort ”{folderName}”?',
64:'Är du säker på att du vill ta bort ”{folderName}” och alla filer i mappen? Åtgärden kan inte ångras',
67:'Delegering av administrationen av gruppmappar',
68:'Nextcloud gör det möjligt att delegera hanteringen av gruppmappar till användare som inte är administratörer.',
69:'Ange nedan vilka grupper som ska få hantera gruppmappar och använda gruppmappsappens API/REST-gränssnitt.',
71:'Ange nedan vilka grupper som ska få hantera gruppmappar enbart via gruppmappsappens API/REST-gränssnitt.',
72:'De får bara åtkomst till gruppmappar där de har tilldelats avancerade behörigheter.',
86:'Det gick inte att uppdatera krypteringsinställningen',
88:'Kryptera gruppmappar på serversidan. Tänk på att data inte går att komma åt om krypteringsnyckeln går förlorad.',
90:'Kryptering av gruppmappar kan bara inaktiveras med OCC. Se dokumentationen.',
91:'Kryptering av gruppmappar kan inte aktiveras på servern eftersom kryptering på serversidan är inaktiverad.',
94:'Gruppmappar visas här',97:'Det gick inte att skapa mappen',99:'Det gick inte att byta namn på mappen',
105:'Kunde inte uppdatera listan över användare som hanterar avancerade behörigheter',
112:'Teammappar (tidigare ”Gruppmappar”) gör det möjligt för administratörer att skapa och hantera\ndelade mappar för utvalda team i Nextcloud.\n\nAdministratörer kan ge ett eller flera team åtkomst till en mapp, konfigurera behörigheter för läsning,\nskrivning och delning samt ange lagringskvoter i avsnittet Teammappar i\nadministratörsinställningarna. Appen har också stöd för avancerade behörigheter och integrering med\nNextclouds papperskorg och versionshantering.\n\nFrån och med Hub 10 / Nextcloud 31 måste administratörer vara medlemmar i ett team för att\ntilldela teamet en teammapp.',
119:'Nextcloud gör det möjligt att delegera administrationen av teammappar till användare som inte är administratörer.',
120:'Ange nedan vilka grupper som ska få hantera teammappar och använda appens API/REST-gränssnitt.'}
why={62:'Använde svenska typografiska citattecken runt platshållaren.',63:'Använde svenska typografiska citattecken runt platshållaren.',64:'Använde svensk typografi runt platshållaren och bevarade källans utelämnade slutpunkt.',67:'Gjordes nominalfrasen idiomatisk och tydlig.',68:'Ersatte det engelsknära ”tillåter att du” med idiomatisk svenska.',69:'Förtydligade vad API/REST hör till och använde idiomatisk behörighetsformulering.',71:'Förtydligade API/REST-gränssnittet och att åtkomsten är begränsad till detta gränssnitt.',72:'Gjorde åtkomstvillkoret tydligt och naturligt på svenska.',86:'Tog bort en tillagd slutpunkt som saknas i källan.',88:'Tog bort upprepningen ”kryptera ... med kryptering” och gjorde varningen idiomatisk.',90:'Använde etablerad svensk term ”inaktivera” och delade upp källans kommateringsfel.',91:'Använde konsekvent termen ”inaktiverad”.',94:'Kortade den onödigt omständliga formuleringen.',97:'Tog bort en tillagd slutpunkt som saknas i källan.',99:'Tog bort en tillagd slutpunkt som saknas i källan.',105:'Förtydligade vilka som avses med ”managers”.',112:'Rättade betydelsefel och bevarade källans stycke- och radbrytningar utan att lägga till funktioner.',119:'Ersatte det engelsknära ”tillåter att du” med idiomatisk svenska.',120:'Förtydligade API/REST-gränssnittet som tillhör appen.'}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live[60:120],61):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:assert set(src)==set(before)=={'other'};after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 assert src['other'].count('\n')==after['other'].count('\n'),(i,src['other'].count('\n'),after['other'].count('\n'))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'groupfolders-batch-0002-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'groupfolders','date':'2026-12-13','batch':'61-120','row_count':60,'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Group Folders\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'groupfolders-batch-0002.sv.po').write_text('\n'.join(lines))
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
