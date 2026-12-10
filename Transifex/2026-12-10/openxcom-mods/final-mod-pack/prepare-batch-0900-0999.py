import json
from pathlib import Path
import polib
D=Path(__file__).parent
rows=json.loads((D/'live.json').read_text())
translations={
900:'Obduktion av utomjordisk drönare',
901:'Den här lilla roboten rör sig med hjälp av någon sorts antigravitationsmotor. Den styrs av ett elektroniskt system byggt av vanliga komponenter som är lätta att få tag på, men som har kombinerats på ett ovanligt sätt. Drönaren är beväpnad med ett automatvapen som kan jämföras med automatkarbiner.',
902:'Stridsanalys av utomjordisk drönare',903:'Antropodlik',904:'Antropod',905:'Antropod (terrorist)',906:'Stridsanalys av antropoder',907:'Antropodinfanterist',908:'Antropodsoldat',909:'Antropodflockledare',910:'Spottarlik',911:'Spottarlik',912:'Spottarskal',913:'Spottarlik',914:'Spottare',915:'Spottare',916:'Spottare',917:'Spottare',918:'Stridsanalys av spottare',919:'Spottarterrorist',920:'Spottarterrorist',921:'Spottarterrorist',922:'Spottarterrorist',923:'Obduktion av antropod',924:'Obduktion av spottare',
925:'Antropoder är aggressiva varelser som sannolikt fungerar som tungt infanteri i de utomjordiska styrkorna. De är starka och betydligt tåligare än människor. Nu när vi har ett levande exemplar blir deras ineffektiva andningssystem tydligt: syre är giftigt för dem och dödar dem inom en vecka. Vi tror att de här varelserna är helt konstgjorda – biologiska robotar.',
926:'Trots sin människoliknande form har varelsen en mycket främmande anatomi. Skelettet består till största delen av brosk och har bara några få kraftiga ben som stomme. Organen är diffust fördelade, och alla organsystem ligger utspridda bland inälvorna. Hjärnan är något större än en människas, men består av flera ganglier med färre kopplingar mellan sig. Andningssystemet är outvecklat och ineffektivt, och vi ser även tecken på inflammation.',
927:'Spottare har ett mycket enkelt beteende: de sprutar sin upplösande vätska på allt som rör sig. Utomjordingarna verkar hindra dem från att angripa fel mål med hjälp av psi-krafter. När de drar sig in i sitt pansarskal blir de mycket motståndskraftiga mot alla slags skador, särskilt kinetiska. De här varelserna är levande vapen avsedda för strid på nära håll.',
928:'Varelsens bål rymmer en stor körtel som utsöndrar stora mängder nedbrytande enzym. Enzymet lagras sedan i en kammare vid trattarnas bas, där högt tryck sannolikt byggs upp snabbt och till slut pressar ut ämnet mot målet. Enzymet är en mycket komplex polymer som nästan omedelbart kan lösa upp vilket material som helst. Vi kan ännu inte framställa det syntetiskt. Varelsen har också ett mycket tåligt pansarskal.',
929:'Den här robotstridsvagnen av utomjordisk konstruktion har tagits till fånga av X-Com och utrustats med en laserkanon för att härja bland de utomjordiska horderna.',
930:'Den här robotstridsvagnen av utomjordisk konstruktion har tagits till fånga av X-Com och programmerats om så att den riktar sitt kraftfulla plasmavapen mot sina forna herrar.',
931:'Första hjälpen-väskan innehåller läkande medel, smärtstillande medel och stimulantia. För att använda den måste du vända dig mot soldaten som behöver vård. Om soldaten är bedövad måste du stå över kroppen. Klicka på ikonen för första hjälpen-väskan och välj ”Använd medicinväska” i menyn.{NEWLINE}LÄKNING> Röda kroppsdelar visar dödliga sår. Klicka på en skadad kroppsdel och sedan på knappen ”Läk”. Ett dödligt sår läks och en del hälsa återställs.{NEWLINE}STIMULANTIA> Återställer energi och väcker medvetslösa (bedövade) soldater. För att väcka en medvetslös soldat måste du stå precis över kroppen.{NEWLINE}SMÄRTSTILLANDE> Höjer sårade soldaters moral med upp till den mängd hälsa de har förlorat.',
932:'Laserhagelgevär',933:'Det här laservapnet med flera strålutsändare avfyrar sex svaga strålar samtidigt.',934:'Laserprickskyttegevär',935:'Den här versionen av prickskyttegeväret saknar automateld, men kompenserar mer än väl med sin precision och eldkraft.',
936:'Antigravitationsmodul',937:'Antigravitationsmodulen är en liten antigravitationsgenerator som kan hålla en människostor enhet svävande nästan hur länge som helst.',938:'Utvinn antigravitationsmodul (Waspite)',939:'Utvinn antigravitationsmodul (Floater)',940:'Grundkomponent',941:'Eleriumbomb',942:'Eleriumbomben används främst av utomjordiska terrorister och är en kraftfull och dödlig ammunitionstyp för den lilla raketkastaren.',
943:'Avancerade laservapen',944:'Med teknik från antimaterieinneslutningskammaren kan vi övervinna begränsningarna hos batterier till laservapen. Våra nya laservapen är inte bara kraftfullare, de behöver inte heller fyllas på med energi under strid.',945:'Nukleär laserpistol',946:'Nukleärt lasergevär',947:'Tung nukleär laser',948:'Magasin till laserpistol',949:'Magasin till lasergevär',950:'Magasin till tung laser',951:'Laserpistol',952:'Lasergevär',953:'Tung laser',
954:'Den här laserpistolen är ett avancerat sidovapen. Magasinet räcker till 24 skott.',955:'Det här lasergeväret drivs av ett avancerat batteri som räcker till 36 skott.',956:'Den här tunga lasern är en variant avsedd mot pansar. Den kan avfyra 20 skott per magasin.',
957:'Skyddsdräkt',958:'SKYDDSDRÄKT',959:'Den här skyddsutrustningen gör bäraren så gott som immun mot eld och motståndskraftig mot kemiska ämnen på slagfältet, men försämrar sikten och rörligheten.',
960:'X-Coms cyberdisk/plasma',961:'X-Coms cyberdisk/laser',962:'X-Coms cyberdisk',963:'Tack vare våra framsteg inom utomjordisk elektronik och konstruktion kan vi reparera skadade cyberdiskar och använda dem själva. De här små UFO:na är kraftfulla, men har fortfarande en tendens att explodera våldsamt när de skadas kritiskt. Var därför försiktig.',
964:'Utomjordisk dataplatta',965:'Utomjordiska dataplattor är bärbara enheter för lagring av specialiserad teknisk information. De finns bara hos utomjordingar av högsta rang och bör undersökas så snart som möjligt.',
966:'Utomjordisk överflygning',967:'Uppdraget går ut på att utomjordiska farkoster ska skrämma jordens regeringar. Det leder till vågor av UFO-aktivitet över större befolkningscentra, som en uppvisning av utomjordingarnas makt.',968:'Blandade',969:'Blandade',970:'Blandade',971:'Blandade',972:'Blandade',
973:'Män i svart',974:'MiB-tungt vapenfordon',975:'MiB-agent',976:'MiB-torped',977:'MiB-forskare',978:'MiB-verkställare',979:'MiB-samordnare',980:'MiB-befälhavare',981:'MiB-psioperatör',982:'MiB-terrorist i stridsvagn',
983:'MiB-agentlik',984:'MiB-torpedlik',985:'MiB-forskarlik',986:'MiB-elitsoldatlik',987:'Lik av tung MiB-stormtruppssoldat',988:'MiB-stormtruppslik',989:'MiB-psioperatörslik',990:'MiB-befälhavarlik',991:'Vrak av MiB-stridsvagn',992:'MiB-transportör',993:'MiB-transportör II',994:'Smygbombare',995:'MiB-terroruppdrag',996:'MiB-basuppdrag',997:'Angrepp mot MiB-bas',998:'MiB-mörkläggning',999:'Terrorisera'
}
assert set(translations)==set(range(900,1000))
proposal=[];batch=[]
for i in range(900,1000):
 r=rows[i];source=(r.get('source') or {}).get('other','');assert source
 proposal.append({'i':i,'key':r['key'],'source':source,'string_id':r['string_id'],'translation_id':r['translation_id'],'previous_target':(r.get('target') or {}).get('other','')})
 batch.append({'i':i,'t':translations[i]})
(D/'review-proposal-0900-0999.json').write_text(json.dumps(proposal,ensure_ascii=False,indent=2)+'\n')
(D/'batch-0900-0999.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenXcom Mods / Final Mod Pack','Report-Msgid-Bugs-To':'https://explore.transifex.com/openxcom/openxcom/','PO-Revision-Date':'2026-12-10 00:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i in range(900,1000):
 r=rows[i];po.append(polib.POEntry(msgid=r['source']['other'],msgstr=translations[i],msgctxt=r['key'],comment=f'Transifex row {i}'))
po.save(str(D/'final-mod-pack-reviewed-0900-0999.sv.po'))
tm=polib.pofile('tools/swedish-tm/sv-transifex.po'); by={}
for e in tm:
 if e.msgstr:by.setdefault(e.msgid.casefold(),[]).append((e.msgid,e.msgstr))
m=[]
for i in range(900,1000):
 src=rows[i]['source']['other']
 for ms,mt in by.get(src.casefold(),[]):
  if translations[i].casefold()==mt.casefold():m.append({'i':i,'source':src,'tm_source':ms,'tm_target':mt,'target':translations[i],'context_check':'Reviewed in OpenXcom item/lore context.'})
(D/'tm-exact-matches-0900-0999.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print('prepared',len(batch),'rows, context-matching exact TM matches',len(m))
