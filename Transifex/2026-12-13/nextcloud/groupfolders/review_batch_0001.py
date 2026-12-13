import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'groupfolders-live.json').read_text())['rows']
fix={
4:'Delade mappar som hanteras av administratörer och är tillgängliga för utvalda grupper och team, med konfigurerbara behörigheter och lagringskvoter',
5:'Med appen Gruppmappar kan administratörer skapa och hantera delade\nmappar för utvalda grupper och team i Nextcloud.\n\nAdministratörer kan ge en eller flera grupper eller team åtkomst till en mapp,\nkonfigurera behörigheter för läsning, skrivning och delning samt ange lagringskvoter under\nGruppmappar i administratörsinställningarna. Appen har också stöd för avancerade\nbehörigheter och integrering med Nextclouds papperskorg och versionshantering.\n\nFrån och med Hub 10 / Nextcloud 31 måste administratörer vara medlemmar i ett team\nför att kunna tilldela teamet en teammapp.',
21:'Redigera ”{mountPoint}”',
22:'Avancerade behörigheter för ”{mountPoint}”',
26:'Med avancerade behörigheter kan behörigheter anges för enskilda filer, men det påverkar prestandan',
34:'Ta bort tilldelningen av {group}',
39:'Ta bort tilldelningen',
}
why={
4:'Återgav configurable som ”konfigurerbara”, den etablerade termen i sammanhanget.',
5:'Bevarade styckeindelningen, rättade formuleringen om konfigurerbara rättigheter och återgav källans uppgifter om avancerade behörigheter samt papperskorg och versionshantering utan att lägga till funktioner.',
21:'Bytte raka citattecken mot svenska typografiska citattecken; samma format som övriga etiketter i resursen.',
22:'Behöll svensk typografi runt platshållaren.',
26:'Ersatte det oidiomatiska ”prestandakostnad” med tydlig svensk formulering.',
34:'Gjordes handlingen tydlig på svenska och bevarades gruppens platshållare.',
39:'Gjordes imperativet idiomatiskt på svenska.',
}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live[:60],1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:assert set(src)==set(before)=={'other'};after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'groupfolders-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'groupfolders','date':'2026-12-13','batch':'1-60','row_count':60,'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Group Folders\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'groupfolders-batch-0001.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
for r in rows:
 if r['decision']!='change':continue
 u=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']) and not ((r['position']==5 and current.get('other','').startswith('Med appen Gruppmappar kan administratörer skapa och hantera delade mappar för utvalda grupper')) or (r['position']==26 and current.get('other','').startswith('Med avancerade behörigheter kan behörigheter anges för enskilda filer'))):raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with urllib.request.urlopen(urllib.request.Request(u,data=body,headers=H,method='PATCH'),timeout=120) as z:z.read()
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'reviewed_rows':len(rows),'changed_rows':sum(r['decision']=='change' for r in rows),'sent_and_readback_verified':verified},ensure_ascii=False))
