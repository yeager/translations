import json,re,time,urllib.parse,urllib.request
from pathlib import Path
B=Path(__file__).parent
env={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip().strip('"').strip("'")
token=env['TRANSIFEX_TOKEN'];H={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'}),timeout=120) as z:return json.load(z)
q=urllib.parse.urlencode({'filter[resource]':'o:nextcloud:p:nextcloud:r:gestion','filter[language]':'l:sv','include':'resource_string'});u='https://rest.api.transifex.com/resource_translations?'+q;live=[]
while u:
 d=get(u);inc={x['id']:x['attributes'] for x in d.get('included',[]) if x.get('type')=='resource_strings'}
 for x in d['data']:
  sid=x['relationships']['resource_string']['data']['id'];live.append({'source_id':sid,'translation_id':x['id'],'source':inc[sid].get('strings')or{},'target':x['attributes'].get('strings')or{},'reviewed':x['attributes'].get('reviewed',False)})
 u=d.get('links',{}).get('next')
(B/'gestion-live-before-batch-0015.json').write_text(json.dumps({'project':'Nextcloud','resource':'gestion','date':'2026-12-13','row_count':len(live),'rows':live},ensure_ascii=False,indent=2)+'\n')
if len(live)!=1039:raise SystemExit(('unexpected live row count',len(live)))
fix={845:'Om kunden är en beskattningsbar person etablerad i EU ska du använda ”Autoliquidation” (omvänd skattskyldighet).',857:'Av skatteskäl ska räkenskapsböcker, register, dokument och verifikationer hållas tillgängliga för skattemyndigheternas granskning i sex år. Vid oredovisad verksamhet förlängs denna tid till 10 år.',860:'Överträdelser av faktureringsreglerna kan få tre konsekvenser.',863:'Kundens avdragsrätt för moms kan ifrågasättas. I praktiken är detta ofta den allvarligaste konsekvensen för kunden.',864:'2. Föra kassabok och inköpsregister',866:'Mikroföretagare, andra företagare och självständiga yrkesutövare som beskattas enligt BIC- eller BNC-reglerna måste hålla kassaboken och inköpsregistret tillgängliga för skattekontroll. Kassaboken ska registrera alla mottagna betalningar i kronologisk ordning. Poster för ett kalenderår får inte ändras eller tas bort. Skattemyndigheten ska kunna kontrollera de faktiska inbetalningarna och upptäcka oredovisade intäkter eller momsbedrägeri. Spara fakturor och underlag i minst 10 år. Alla inbetalningar i kassaboken måste också ha registrerats på ett bankkonto som är avsett för mikroföretagarens verksamhet.',868:'Beloppet och vem betalningen kommer från, inklusive kundens eller uppdragsgivarens namn.',883:'Så deklarerar du och betalar socialavgifter',886:'För handel och logiverksamhet, bland annat hotell, gästrum, klassificerade möblerade semesterbostäder på landsbygden och möblerade turistboenden, är gränsen 176 200 €.',895:'Tjänster inom EU, oavsett belopp.',899:'De kan avstå både från den förenklade mikroföretagarregimen och från momsundantaget och välja reglerna för beskattning av faktisk vinst, i förenklad eller normal form. Då kan de ta ut moms och dra av moms som leverantörerna har fakturerat. Skicka ett brev med uppgift om valet till skattekontoret som ansvarar för verksamheten.'}
why={668:'SEPA credit transfer uttrycks naturligare som SEPA-överföring i betalningssättslistan.',669:'Samordnade betalningssätt med den tidigare etiketten Means of payment.',670:'Gjorde relationen mellan fakturan, offerten, villkoren och kunden tydlig och idiomatisk.',671:'Legal number betyder fakturans officiella nummer; rättade den direkta juridisk-numret-kalken.',680:'Rättade källans grammatiska fel och gjorde den svenska frågan idiomatisk.',682:'Använde app i stället för det engelskpåverkade applikation.',694:'Legal business name betyder registrerat namn; gjorde fältinstruktionen tydlig.',704:'Flyttade landsnamnet till svensk ordföljd.',710:'Förklarade att termen gäller moms vid handel inom EU.'}
rows=[]
for i,r in enumerate(live[840:900],841):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  if set(src)!=set(before) or set(src)!={'other'}:raise SystemExit(('unexpected forms',i,src,before))
  after['other']=fix[i]
 for form,source in src.items():
  target=after.get(form,'')
  ph=lambda s:sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n|</?\d+>',s))
  if ph(source)!=ph(target):raise SystemExit(('placeholder mismatch',i,form,ph(source),ph(target)))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext, radens gränssnittskontext och etablerad svensk UI-terminologi; befintlig formulering behålls.')})
if len(rows)!=60:raise SystemExit(('expected 60 rows',len(rows)))
(B/'gestion-batch-0015-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'gestion','date':'2026-12-13','batch':'841-900','row_count':60,'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Gestion\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:po += [f"#: {r['source_id']}",f"msgid {q(r['source'].get('other',''))}",f"msgstr {q(r['target_after'].get('other',''))}",'']
(B/'gestion-batch-0015.sv.po').write_text('\n'.join(po))
(B/'gestion-batch-0015-targets.txt').write_text('\n'.join(r['target_after'].get('other','') for r in rows)+'\n')
verified=[]
for r in rows:
 if r['decision']!='change':continue
 url='https://rest.api.transifex.com/resource_translations/'+r['translation_id'];current=get(url)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']):raise SystemExit(('concurrent change',r['position']))
 if current!=r['target_after']:
  req=urllib.request.Request(url,data=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode(),headers=H,method='PATCH')
  with urllib.request.urlopen(req,timeout=120) as z:z.read()
 item=get(url)['data']['attributes']
 if item.get('strings')!=r['target_after']:raise SystemExit(('readback mismatch',r['position']))
 r['write_status']='readback-verified';verified.append(r['position']);time.sleep(.15)
(B/'gestion-batch-0015-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'gestion','date':'2026-12-13','batch':'841-900','row_count':60,'corrected_rows_verified':verified,'rows':rows},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'live_rows':len(live),'reviewed':len(rows),'changed':len(verified),'verified_positions':verified},ensure_ascii=False))
