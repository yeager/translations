import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'guests-live.json').read_text())['rows']
fix={
6:'Användaren har skapats',22:'Ditt användarnamn',23:'Aktivera ditt gästkonto för att komma åt delningen.',
36:'👥 Användare kan samarbeta bättre med externa användare genom att skapa gästkonton.\n\nGästkonton kan skapas från delningsmenyn genom att ange mottagarens e-postadress eller namn och välja ”Skapa gästkonto”. När delningen har skapats får gästanvändaren ett e-postmeddelande med en länk för att ange sitt lösenord.\n\nGästanvändare kan bara komma åt filer som delats med dem och kan inte skapa filer utanför delningarna. Gästkontons åtkomst till appar begränsas dessutom med en tillåtelselista.',
38:'Kontot ”{userId}” konverteras till ett gästkonto. Det behåller sitt användarnamn och lösenord men får begränsad åtkomst och kan bara använda appar som är tillåtna för gäster.',
46:'Delningsdatum',53:'Inga gästkonton har skapats',58:'Konvertera gästkonto till vanligt konto'}
why={6:'Ersatte det oidiomatiska fragmentet med en fullständig svensk status.',22:'Förtydligade att login syftar på användarnamnet i inbjudan.',23:'Återgav ”open it” som åtkomst till delningen, vilket är sammanhanget för aktiveringslänken.',36:'Rättade källtextens grammatik i en idiomatisk svensk text och bevarade alla funktioner, platshållare och styckeindelningen.',38:'Tog bort den upprepade formuleringen ”begränsat” och använde idiomatisk svenska utan betydelseförlust.',46:'Använde ett naturligt svenskt kolumnnamn för tidpunkten då delningen gjordes.',53:'Gjorde tomtillståndet till en fullständig svensk mening.',58:'Förtydligade att det är ett gästkonto som konverteras.'}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live[:60],1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:assert set(src)==set(before)=={'other'};after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 assert src['other'].count('\n')==after['other'].count('\n'),(i,src['other'].count('\n'),after['other'].count('\n'))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'guests-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'guests','date':'2026-12-13','batch':'1-60','row_count':60,'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Guests\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'guests-batch-0001.sv.po').write_text('\n'.join(lines))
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
