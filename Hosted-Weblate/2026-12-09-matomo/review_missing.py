import json,re,urllib.request,time,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'live-units.json').read_text())
M={
338:['Matomo kan inte uppgraderas till nästa huvudversion eftersom databasen är för gammal.'],339:['Matomo kan inte uppgraderas till nästa huvudversion eftersom PHP-versionen är för gammal.'],440:['Uppgradera %1$s-versionen till minst %1$s %2$s innan du uppdaterar till nästa huvudversion av Matomo.'],441:['Uppgradera PHP-versionen till minst PHP %s innan du uppdaterar till nästa huvudversion av Matomo.'],625:['Du måste uppgradera databasversionen innan du uppdaterar till nästa huvudversion av Matomo.'],626:['Du måste uppgradera PHP-versionen innan du uppdaterar till nästa huvudversion av Matomo.'],281:['Matchar det aktuella tabellfiltret'],282:['av %1$s rapport totalt'],283:['totalt %1$s'],284:['Obs! Filtrerade resultat visas. Värdena i sammanfattningsraden är totaler för hela gruppen och räknas inte om av filtret. Matchande värden sammanfattas i raden %1$s.'],137:['Besökare kan välja bort Matomos spårning via det konfigurerade gränssnittet för avanmäla. Innan gränssnittet läggs till på webbplatsen kan besökarna inte använda den här möjligheten.'],531:['Tredjepartskakor är inaktiverade. Matomo använder förstapartskakor så att kakbaserade besökaridentifierare begränsas till webbplatsen som skapade dem.<br><br>Detta förhindrar att besökare identifieras med kakor mellan orelaterade webbplatser.'],532:['Matomo kan inte använda tredjepartskakor för att känna igen besökare mellan webbplatser. Besökaridentifierare begränsas till den aktuella webbplatsen eller förstapartskakans omfattning.'],445:["Inställningen '%1$s' kan inte ändras till det värdet eftersom %2$s för närvarande tillämpas."],316:["Ogiltigt värde för parametern '%s'."],488:['Omfattningsbegränsade token kan inte användas med force_api_session. Använd denna token utan sessionsläge.'],102:['%1$s (%%)'],103:['(%%)'],131:["Den här tabellen visar hur Matomos konfigurationsinställningar följer %1$sCNIL:s riktlinjer%2$s för mätning av målgrupper utan samtycke. Informationen är endast avsedd som <b>allmän information</b> och utgör inte juridisk rådgivning eller en garanti för fullständig efterlevnad. För att använda CNIL:s undantag från samtyckeskravet måste <b>alla</b> nödvändiga inställningar vara korrekt konfigurerade.<br/><br/>Statusen för varje inställning visar om kravet är uppfyllt och om tillämpning har aktiverats i den här tabellen. Du kan välja <b>Tillämpa alla inställningar</b> för att tillämpa alla understödda undantagskrav. Om du vill skapa en egen konfiguration kan du <b>använda reglagen för att välja vilka understödda krav Matomo ska tillämpa och sedan spara ändringarna.</b><br/><br/>%5$s<br/>Kontakta en juridisk rådgivare för en definitiv bedömning av den övergripande efterlevnaden.<br/>Klicka %3$shär%4$s för att öppna Matomos självbedömning, läsa mer om CNIL:s kriterier för analys utan samtycke och få information om hur Matomo konfigureras för CNIL-undantag."],132:['<b>Uppfyller kraven:</b> Det här <b>CNIL</b>-kravet uppfylls redan eftersom den relevanta inställningen har konfigurerats direkt i Matomo och inte tillämpas via den här tabellen.'],133:['<b>Uppfyller kraven (tillämpas):</b> Kravet har aktiverats direkt i den här tabellen.'],134:['<b>Manuellt:</b> Matomo kan inte styra eller verifiera statusen för det här <b>CNIL</b>-kravet. Det måste hanteras och kontrolleras utanför den här sidan.'],135:['<b>Uppfyller inte kraven:</b> Det här <b>CNIL</b>-kravet är inte uppfyllt. Om det finns ett reglage kan kravet aktiveras och sparas.'],326:['Vissa filer med utvecklardokumentation från en tidigare version av Matomo behövs inte längre.'],327:['Det rekommenderas att ta bort filerna. Det är säkert, men inte obligatoriskt.'],431:['Servern rapporterar PHP %1$s, en version med kritiska säkerhetsbrister. Kontakta omedelbart serveradministratören eller webbhotellet för att uppgradera PHP eller bekräfta att leverantörens säkerhetsfixar har installerats. Att bara uppdatera Matomo åtgärdar inte dessa sårbarheter. %2$sLäs Matomos meddelande%3$s eller %4$släs PHP:s säkerhetsråd%5$s.'],432:['Brådskande säkerhetsuppdatering av PHP krävs'],231:['Databaskontot har nått en resursgräns. Försök igen senare.'],237:['E-postmeddelandet kunde inte skickas. Kontakta Matomos administratör.'],238:['E-postmeddelandet kunde inte skickas. Aktivera filloggning eller kör %s för mer information.'],
138:['Ett gränssnitt för avanmäla från Matomo måste konfigureras manuellt och göras tillgängligt för besökarna. %1$sLäs mer%2$s.<br><br>Detta ger besökarna möjlighet att avstå från att delta i mätningen av målgrupper.'],530:['Tredjepartskakor inaktiverade'],499:['Se %1$sden här FAQ:n%2$s.'],634:['Matomos åtkomstadress']
}
# Weblate translator-note entry, already intentionally in Swedish
M[530]=['Tredjepartskakor inaktiverade']
# verify exact placeholder multiset and markup token counts before writing
for r in rows:
 p=r['position']
 if p not in M: continue
 src=r['source']; tgt=M[p]
 if len(src)!=len(tgt): raise ValueError(f'form mismatch {p}')
 for s,t in zip(src,tgt):
  ph=lambda v: sorted(re.findall(r'%(?:\d+\$)?[a-zA-Z]|%%',v))
  if ph(s)!=ph(t): raise ValueError(f'placeholder mismatch {p}: {ph(s)} != {ph(t)}')
  if sorted(re.findall(r'<[^>]+>',s))!=sorted(re.findall(r'<[^>]+>',t)): raise ValueError(f'markup mismatch {p}')
# authenticated api
cfg=Path('/home/yeager/.config/l10n/hosted-weblate.env').read_text().splitlines();token=next(x.split('=',1)[1].strip() for x in cfg if x.startswith('HOSTED_WEBLATE_TOKEN='))
def call(method,url,payload=None):
 data=None if payload is None else json.dumps(payload,ensure_ascii=False).encode()
 req=urllib.request.Request(url,data=data,method=method,headers={'Authorization':'Token '+token,'Accept':'application/json','Content-Type':'application/json'})
 with urllib.request.urlopen(req,timeout=60) as f:return json.loads(f.read())
changed=[]
for r in rows:
 p=r['position']
 if p not in M:continue
 t=M[p]
 # skip if unchanged and already translated, but include targeted rows in audit
 if r['target']!=t or r['state']!=20 or r['fuzzy']:
  changed.append({'position':p,'id':r['id'],'source':r['source'],'target_before':r['target'],'target_after':t,'context':r['context'],'reason':'Translated/corrected after source, context, placeholder and markup review.'})
for i,r in enumerate(changed,1):
 call('PATCH',f"https://hosted.weblate.org/api/units/{r['id']}/",{'target':r['target_after'],'state':20})
 if i%10==0:print('saved',i,flush=True)
# authoritative readback
fresh=[];url='https://hosted.weblate.org/api/translations/matomo/matomo-base/sv/units/?page_size=100'
while url:
 page=call('GET',url);fresh.extend(page['results']);url=page['next']
byid={x['id']:x for x in fresh}
for r in changed:
 u=byid[r['id']];r['target_readback']=u['target'];r['state_readback']=u['state'];r['api_readback']=u['target']==r['target_after'] and u['state']==20 and not u['fuzzy']
 if not r['api_readback']:raise RuntimeError(f"readback failed {r['position']}")
(D/'review.json').write_text(json.dumps({'project':'Matomo','component':'matomo-base','language':'sv','reviewed_rows':len(M),'changes':changed,'readback_rows':len(changed)},ensure_ascii=False,indent=2)+'\n')
(D/'live-units-final.json').write_text(json.dumps(fresh,ensure_ascii=False,indent=2)+'\n')
print('DONE',len(M),'reviewed',len(changed),'updated',sum(x['api_readback'] for x in changed),'live total',len(fresh),'translated',sum(x['translated'] for x in fresh),'fuzzy',sum(x['fuzzy'] for x in fresh),'failing',sum(x['has_failing_check'] for x in fresh))
