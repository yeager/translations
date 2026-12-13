import json,re,urllib.request,time,urllib.error
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_nuiteq-live.json').read_text())['rows']
def open_retry(req,timeout=120):
 for attempt in range(5):
  try:return urllib.request.urlopen(req,timeout=timeout)
  except urllib.error.HTTPError as ex:
   if ex.code not in (429,500,502,503,504) or attempt==4:raise
   time.sleep(min(2**attempt,8))
fix={7:'Inloggningen misslyckades: NUITEQ Stage-URL:en svarade %s',9:'NUITEQ Stage-integrering för whiteboard',10:'NUITEQ',11:'Utfasad och underhålls inte längre. Skapa och dela snabbt NUITEQ Stage-tavlor i Nextcloud',12:'**Den här appen är utfasad och underhålls inte längre.**\nNUITEQ Stage, whiteboardtjänsten som appen ansluter till, finns inte längre på NUITEQ:s webbplats och det går inte längre att registrera ett konto. Vi kan inte längre testa appen mot Stage, så version 1.3.1 är den sista utgåvan. Den kan bara installeras i Nextcloud 33–36, och eftersom ingen nyare version kommer att släppas inaktiveras appen om du uppgraderar till Nextcloud 37. I dessa versioner kan den fortsätta fungera så länge Stage-tjänsten godkänner ditt konto, men vi kan inte kontrollera det.\n\nNUITEQ Stage skapar ett naturligt samspel mellan deltagarna i ett modernt möte genom att förena samskapande på en whiteboard med samtal via video och chatt. Förbered och ladda upp filer och presentationer och dela dem med de andra mötesdeltagarna. NUITEQ Stage är utformat med samarbete i fokus för att engagera teammedlemmar – tjänsten är säker, enkel och effektiv att använda.\n\nDen här appen har ett enkelt gränssnitt för att visa, skapa och dela NUITEQ Stage-whiteboardtavlor.',15:'NUITEQ-integrering',20:'Integrering med NUITEQ Stage-whiteboardtavlan',22:'Du måste bekräfta lösenordet för att spara de här inställningarna',24:'NUITEQ-administrationsinställningarna har sparats',25:'Det gick inte att spara NUITEQ-administrationsinställningarna',26:'NUITEQ-integrering',27:'Standardadress till NUITEQ Stage för användarna',28:'Standardklientnyckel för NUITEQ Stage för användarna',30:'Lämna fältet tomt för att använda standardnyckeln.',35:'Dela en länk till en Talk-konversation',37:'Kopiera till urklipp',45:'Anslutningen till NUITEQ lyckades!',46:'NUITEQ-inställningarna har sparats',47:'Det gick inte att spara NUITEQ-inställningarna',49:'Lämna klientnyckeln tom för att använda standardnyckeln.',50:'Användarnamn',56:'Koppla från NUITEQ',60:'NUITEQ-tavla ”{name}”: {link}',63:'Skicka en länk till ett Talk-rum',72:'Tavlans namn'}
why={i:'Rättade varumärkesform, formulering eller terminologi efter jämförelse med källan.' for i in fix}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 assert all(src[f].count('\n')==after[f].count('\n') for f in src),i
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'integration_nuiteq-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_nuiteq','date':'2026-12-13','batch':'1-73','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud NUITEQ Integration\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(r['source_id']+':'+form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'integration_nuiteq-batch-0001.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
for r in rows:
 if r['decision']!='change':continue
 u=base+r['translation_id']
 with open_retry(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'})) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with open_retry(urllib.request.Request(u,data=body,headers=H,method='PATCH')) as z:z.read()
 with open_retry(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'})) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'reviewed_rows':len(rows),'changed_rows':sum(r['decision']=='change' for r in rows),'sent_and_readback_verified':verified},ensure_ascii=False))
