import json,re,urllib.request,urllib.error,concurrent.futures
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'forms-live.json').read_text())['rows']
fix={
20:'Delat av %s',
39:'📝 Enkla enkäter och frågeformulär på din egen server',
46:'Navigering i formulär',
61:'Det här formuläret finns inte',
68:'Skapande av formulär',
69:'Begränsa möjligheten att skapa formulär till valda grupper',
72:'Tillåt formulärägare att skicka ett bekräftelsemeddelande via e-post till de svarande när formuläret har skickats in.',
75:'Begränsning (e-postmeddelanden per mottagare och 24 timmar)',
79:'Tillåt anpassade länkkoder för offentliga delningar',
89:'Löpte ut {relativeDate}',
100:'Avarkivera formuläret',
120:'Kolumnnummer {index}',
121:'Radnummer {index}',
145:'Det lägsta värdet får inte vara större än det högsta',
161:'Avsnittsnummer {index}',
166:'Rubrik för avsnitt {index}',
167:'Rubrik för fråga {index}',
170:'Gå till utifrån svaret',
171:'Gå vidare efter den här frågan',
191:'”Ja”-röster per person',
192:'”Ja”-röster per alternativ',
193:{'one':'Du kan välja högst ett ”ja”','other':'Du kan välja högst %n ”ja”'},
194:'Tillåt ”kanske”',
195:'Begränsa antalet ”ja”-röster per person',
196:'Begränsa antalet ”ja”-röster per alternativ',
228:'Gå till för alternativet {value}',
235:'Den här videon finns hos {provider}. Om du spelar upp den här kan {provider} se din IP-adress och spara kakor.',
238:'Bild, video eller ljud för fråga {index}',
239:'Adress till en bild, en video eller ett ljudklipp',
240:'Bilder, videor och ljud som delas offentligt från den här Nextcloud-instansen visas i formuläret. YouTube- och Vimeo-videor visas först när den svarande har samtyckt. Andra adresser visas som länkar.',
249:'Begränsningar för svaret ”Annat”',
250:'Ange en text för ”Annat”',
255:'Lägg till ”annat”',
256:'Begränsa svaret ”Annat”',
264:'Ej rangordnade alternativ',
280:'{detractors} kritiker · {passives} passiva · {promoters} ambassadörer',
289:'Ambassadörspoäng',
291:'Rangordnas med Borda-metoden: varje förstaplats ger {n} poäng, andraplatsen {n1} poäng och så vidare. Högre poäng innebär att alternativet föredras framför andra.',
297:'Hej!\n\nTack för att du skickade in formuläret ”{formTitle}”.\n\nMed vänliga hälsningar',
301:'Löpte ut {date}',
304:'Öppnas den {date}',
306:'Låst av {lockedBy}, låset upphör: {lockedUntil}',
316:'Slutdatum',
328:'Meddelande som visas när en användare har skickat in formuläret (formatering med Markdown stöds)',
329:'Meddelande som visas när en användare har skickat in formuläret. Obs! Meddelandet översätts inte!',
334:'och fältetiketter.',
335:'Tack för att du skickade in ditt svar i {formTitle}',
348:'Det gick inte att uppdatera länkkoden',
349:'Det gick inte att skapa länkkoden',
353:'Länkkod för inbäddning',
354:'Delningslänkens kod',
355:'Ange en delningskod som är lätt att komma ihåg för den offentliga länken, eller generera en ny kod.',
356:'Genererar…',
368:'Det här formuläret ägs nu av',
388:'Avsnitt {sections} leder till ett avsnitt som har tagits bort. De svarande går nu till nästa avsnitt i stället.',
389:'Hoppet från fråga {questions} gick till ett avsnitt som har tagits bort, så de svarande går nu till nästa fråga i stället.',
390:'Hoppet från fråga {questions} gick till en fråga som har tagits bort, så de svarande går nu till nästa fråga i stället.',
393:'Det går nu att hoppa över fråga {questions} med ett hopp.',
394:'Det går nu att hoppa över frågorna {questions} med hopp.',
399:'Hopp går till början av ett avsnitt',
400:'Efter flytten skulle hoppet från fråga {questions} leda till mitten av ett annat avsnitt.',
403:'Efter flytten skulle avsnitt {sections} leda till ett tidigare avsnitt.',
404:'Avsnitt {sections} skulle också leda till ett tidigare avsnitt.',
405:'Efter flytten skulle hoppet från fråga {questions} gå till en tidigare fråga.',
408:'Hoppet från fråga {questions} gick till en del av ett avsnitt som nu har blivit ett eget avsnitt. Därför togs hoppet bort. Granska hoppen.',
411:{'one':'Ta bara bort avsnittet så att frågan förs till föregående del, eller ta bort avsnittet tillsammans med frågan?','other':'Ta bara bort avsnittet så att dess %n frågor förs till föregående del, eller ta bort avsnittet tillsammans med dess %n frågor?'},
412:{'one':'Ta bara bort avsnittet så att frågan förs till nästa avsnitt, eller ta bort avsnittet tillsammans med frågan?','other':'Ta bara bort avsnittet så att dess %n frågor förs till nästa avsnitt, eller ta bort avsnittet tillsammans med dess %n frågor?'},
413:{'one':'Ta bara bort avsnittet så att frågan blir kvar i ett formulär utan avsnitt, eller ta bort avsnittet tillsammans med frågan?','other':'Ta bara bort avsnittet så att dess %n frågor blir kvar i formuläret utan avsnitt, eller ta bort avsnittet tillsammans med dess %n frågor?'},
416:'Varje fråga måste tillhöra ett avsnitt',
420:'Formuläret ”{title}” är arkiverat och kan inte ändras.',
425:'Infoga en fråga efter frågan {index}',
447:'Den kopplade filen är inte tillgänglig. Vill du koppla en ny fil?',
457:'Inga svar hittades för ”{submissionSearch}”',
492:'Gå till efter avsnitt {number}',
500:'Gå till efter svaret ”{answer}”',
501:'Ta bort alla hopp från fråga {number}? Då går de svarande vidare till nästa fråga.',
503:'Hoppet efter det här avsnittet leder till ett avsnitt som har tagits bort eller som nu ligger före det. De svarande går i stället till nästa avsnitt.',
504:'Ett hopp från den här frågan leder till en fråga eller ett avsnitt som har tagits bort eller som nu ligger före det. De svarande går i stället till nästa fråga.',
505:'Även andra frågor i det här avsnittet leder vidare till andra avsnitt. De svarande följer det första hoppet de möter.',
506:'Ingen svarande når det här avsnittet, eftersom hopp från tidigare frågor alltid gör att det hoppas över.',
507:'Ingen svarande når den här frågan, eftersom hopp från tidigare frågor alltid gör att den hoppas över.',
545:'Rubrik för fråga med alternativknappar',
551:'Rubrik för filfråga',
562:'Rubrik för datumfråga',
572:'Rubrik för tidsfråga',
578:'Tal',
616:'Webbadress',
617:'Svaret är inte en giltig webbadress',
618:'Användare kan ange en webbadress',
619:'Ange en webbadress, till exempel https://exempel.se',
621:'Användare kan ange ett tal',
622:'Fyll i ett tal',
}
reason={}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  if set(after)!=set(src): raise ValueError((i,'plural form mismatch',set(src),set(after)))
  if isinstance(fix[i],dict):
   if set(fix[i])!=set(after):raise ValueError((i,'fix plural form mismatch'))
   after.update(fix[i])
  else:
   for form in after:after[form]=fix[i]
 for form,s in src.items():
  if ph(s)!=ph(after.get(form,'')):raise ValueError((i,form,'placeholder mismatch',ph(s),ph(after.get(form,''))))
 why=reason.get(i,'Radgranskad mot källtext, Forms-sammanhang, svensk terminologi, grammatik, typografi, markup, URL:er och platshållare; befintlig översättning behålls.')
 if i in fix:why={39:'Översätter self-hosted med en tydlig svensk formulering.',46:'Skriver appnamnet med svensk meningsversalisering.',69:'Gör inställningens innebörd tydlig.',72:'Gör tidpunkten och formulärets inskickning tydligare.',75:'Översätter frekvensbegränsning begripligt och anger dygn.',79:'Ersätter oidiomatiskt token med en tydlig svensk term för länkens kod.',89:'Använder idiomatisk svensk formulering för utgången tid.',100:'Använder svensk verbform för att ta bort arkiveringsstatus.',145:'Gör min/max-jämförelsen idiomatisk.',170:'Gör navigeringsvalet idiomatiskt.',171:'Förtydligar att valet går vidare från aktuell fråga.',228:'Rättar ordföljden i etiketten för villkorsgrenen.',235:'Översätter cookies med svensk term.',238:'Gör den tillgängliga beskrivningen kortare och naturligare.',239:'Rättar samordningen mellan bild, video och ljud.',240:'Rättar syftning, kommatering, instansnamn och samtyckesformulering.',264:'Översätter unranked utan att förväxla det med sortering.',280:'Använder etablerade svenska NPS-kategorier: kritiker, passiva och ambassadörer.',289:'Följer etablerad svensk NPS-term för promoters.',291:'Förtydligar Borda-metoden och poängens betydelse.',301:'Använder idiomatisk svensk formulering för utgången tid.',306:'Gör låsets utgångstid tydlig.',316:'Använder vanlig svensk term för formulärets slutdatum.',328:'Rättar syftningen till en användare och ett formulär.',329:'Rättar syftningen och gör översättningsstatusen tydlig.',335:'Gör inskickningsmeddelandet idiomatiskt.',348:'Ersätter token med svensk term för länkens kod.',349:'Ersätter token med svensk term för länkens kod.',353:'Ersätter token med en begriplig svensk etikett.',354:'Ersätter token med en begriplig svensk etikett.',355:'Översätter token begripligt som en anpassad delningskod.',356:'Tar bort felaktigt blanksteg före ellipsen.',368:'Gör den demonstrativa frasen idiomatisk.',388:'Förtydligar att avsnittets hoppmål har tagits bort.',389:'Flyttar handlingen från frågan till hoppet och rättar logiken.',390:'Flyttar handlingen från frågan till hoppet och rättar logiken.',393:'Gör hoppfunktionen idiomatisk.',394:'Gör hoppfunktionen idiomatisk i plural.',399:'Gör hoppbeskrivningen idiomatisk.',400:'Gör ordföljden naturlig och tydlig.',403:'Beskriver avsnittets hoppmål i stället för att avsnittet självt går.',404:'Beskriver avsnittets hoppmål i stället för att avsnittet självt går.',405:'Beskriver frågans hoppmål i stället för att frågan själv hoppar.',408:'Rättar att hoppet, inte frågan, leder till den omflyttade delen.',411:'Förtydligar vilken fråga som behålls när avsnittet tas bort.',412:'Förtydligar vilken fråga som behålls när avsnittet tas bort.',413:'Förtydligar vilken fråga som behålls när avsnittet tas bort.',416:'Använder naturlig svensk konstruktion för avsnittstillhörighet.',420:'Använder svenska citattecken.',425:'Gör ordföljden idiomatisk.',447:'Delar upp en kommaseparerad fråga i två meningar.',457:'Använder svenska citattecken.',492:'Gör kontrollens ordföljd tydlig.',500:'Gör kontrollens ordföljd tydlig.',501:'Klargör att hopp tas bort från frågan.',503:'Gör hoppets riktning och följd idiomatisk.',504:'Gör hoppets riktning och följd idiomatisk.',505:'Undviker att personifiera frågorna och förtydligar hoppmålen.',506:'Gör det tydligt att tidigare hopp gör avsnittet otillgängligt.',507:'Gör det tydligt att tidigare hopp gör frågan otillgänglig.',545:'Använder etablerad term och naturlig etikett för frågetypen.',551:'Förenhetligar frågerubrikerna.',562:'Förenhetligar frågerubrikerna.',572:'Förenhetligar frågerubrikerna.',578:'Översätter numbers i numerisk skala med tal.',616:'Använder svensk term för URL.',617:'Använder svensk term för URL.',618:'Använder svensk term för URL.',619:'Använder svensk term för URL och tillämpar godkänd exempel.se-domän.',621:'Förenhetligar number med tal.',622:'Förenhetligar number med tal.'}.get(i,why)
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if after!=before else 'keep','reason':why})
(b/'forms-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'forms','date':'2026-12-13','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Forms\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'nextcloud-forms-reviewed.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def send(r):
 if r['decision']!='change':return None
 url=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:cur=json.load(z)['data']['attributes'].get('strings')or{}
 if cur not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent change',r['position']))
 if cur!=r['target_after']:
  data=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  try:
   with urllib.request.urlopen(urllib.request.Request(url,data=data,headers=H,method='PATCH'),timeout=120) as z:z.read()
  except urllib.error.HTTPError as ex:
   if ex.code==403:return ('locked',r['position'])
   raise
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback',r['position']))
 return ('verified',r['position'])
changes=[r for r in rows if r['decision']=='change'];results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
 for result in ex.map(send,changes):
  if result:results.append(result)
print(json.dumps({'rows':len(rows),'changes_proposed':len(changes),'sent_readback':[i for status,i in results if status=='verified'],'locked':[i for status,i in results if status=='locked']}))
