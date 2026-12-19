import json,time
from pathlib import Path
import requests
from polib import POFile,POEntry
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());pre=json.loads((root/'preflight-7351-7400.json').read_text());start,end=7351,7400
replacement={
7359:'Välj samhällscentrumet och håll ned %(hotkey)s medan du klickar en gång på hoplitikonen för att börja träna en grupp hopliter.',
7360:'Håll ned snabbtangenten för gruppträning medan du klickar för att träna flera enheter.',
7361:'Klicka på hoplitikonen.',
7362:'Välj de två lediga medborgarna och bygg ett hus i närheten genom att välja husikonen. Placera huset genom att vänsterklicka på en ledig markyta.',
7364:'Markera de nytränade hopliterna och beordra dem att bygga ett förråd intill några träd. När det är färdigbyggt börjar de samla virke.',
7365:'Träna en grupp skärmytslare genom att hålla ned %(hotkey)s och klicka på ikonen för skärmytslare i samhällscentrumet.',
7366:'Klicka på ikonen för skärmytslare.',
7367:'Bygg en bondgård på en ledig yta intill samhällscentrumet med valfria lediga byggare.',
7368:'Vänta tills bondgården är färdigbyggd så att de kan använda den som avlämningsplats.',
7369:'Vänta tills bondgården är färdigbyggd.',
7370:'När bondgården är färdigbyggd börjar arbetarna automatiskt samla in mat från resurser i närheten. Markera sedan byggarna och beordra dem i stället att anlägga en åker intill bondgården.',
7371:'Arbetarna på åkern börjar nu automatiskt samla in mat därifrån. Använd den nytränade gruppen skärmytslare och beordra dem att bygga ytterligare ett hus i närheten.',
7372:'Träna en grupp hopliter i samhällscentrumet. Markera sedan samhällscentrumet och högerklicka på ett träd i närheten. Enheter som tränas där börjar nu automatiskt samla in virke.',
7373:'Markera samhällscentrumet. För markören över trädet och högerklicka när pekaren ändras till en virkesikon.',
7374:'Bygg en kasern i närheten. När du når befolkningsgränsen bygger du ett extra hus med de byggare som är lediga.',
7375:'Kasernen blir din femte byggnad i byfasen, vilket låter dig gå vidare till stadsfasen.',
7377:'Välj samhällscentrumet igen och gå vidare till stadsfasen genom att klicka på ikonen II (vänta först tills kasernen är färdigbyggd). Då kan du bygga byggnader som hör till stadsfasen.',
7378:'Medan du väntar på fasbytet kan du skicka dina lediga arbetare för att samla in de resurser du saknar.',
7380:'Beordra de lediga skärmytslarna att bygga en utpost nordost, vid territoriets gräns.',
7381:'Börja träna en grupp medborgare i samhällscentrumet och ställ in dess samlingsplats på åkern genom att högerklicka där.',
7382:'Klicka på medborgarikonen.',
7383:'Förbered dig på ett anfall från en fiendespelare. Träna fler soldater i kasernen och låt lediga soldater bygga ett torn nära din utpost.',
7384:'Bygg en smedja och forska om tekniken Infanteriträning (svärdsikonen) för att öka infanteriets huggskada.',
7385:'Fienden anfaller. Träna fler soldater och slå tillbaka anfallet.',
7387:'Fiendens angrepp har slagits tillbaka. Bygg nu en marknad och ett tempel medan du skickar nya enheter att samla in de resurser som behövs.',
7388:'När du uppfyller kraven för storstadsfasen markerar du samhällscentrumet och går vidare till storstadsfasen.',
7389:'Medan du väntar på fasbytet kan du träna fler soldater i kasernen.',
7391:'Nu när du har nått storstadsfasen bygger du en arsenal i närheten och använder den sedan för att bygga två murbräckor.',
7392:'Avbryt resursinsamlingen för alla dina soldater och skicka i stället små grupper för att hitta fiendens samhällscentrum på kartan. När fiendens bas har upptäckts skickar du dina belägringsvapen och alla återstående soldater för att förstöra den.\n',
7394:'Du har besegrat fienden genom att förstöra eller erövra samhällscentrumet. Uppgifterna i handledningen är nu slutförda.',
7395:'Det här är en grundläggande handledning som hjälper dig att komma igång med 0\u00a0A.D.',
7399:'Den här handledningen lär dig grunderna i att bygga upp ekonomin. Vanligen börjar du med ett samhällscentrum och ett par enheter i byfasen. Målet är att utveckla och utvidga ditt rike, ofta genom att gå vidare till stadsfasen och därefter storstadsfasen.'}
notes={7359:'Instruktionen uttrycker tydligt att snabbtangenten hålls ned medan hoplitikonen klickas.',7360:'Håll ned är den naturliga formuleringen för en tangent som ska vara aktiv medan man klickar.',7361:'Hoplit är ett substantiv; ikonens namn skrivs som ett sammansatt ord.',7362:'Idle betyder ledig, och piece of land återges som markyta.',7364:'Tar bort upprepningen nearby och använder den etablerade termen förråd.',7365:'Skirmisher betecknar en soldat, skärmytslare, inte en skärmytsling.',7366:'Rättar ikonnamnet till enhetstypen skärmytslare.',7367:'Farmstead är etablerat som bondgård; open space är en ledig yta.',7368:'Standardiserar Farmstead till bondgård och dropsite till avlämningsplats.',7369:'Standardiserar Farmstead till bondgård.',7370:'Rättar den oklara konstruktionen och uttrycker att arbetarna samlar mat från närliggande resurser.',7371:'Skärmytslare betecknar soldater. Förtydligar att gruppen ska beordras att bygga ett hus.',7372:'Gör instruktionen idiomatisk och knyter automatiskt insamlande till nya enheter som tränas där.',7373:'Sväva markören är en direktöversättning; för markören över är naturlig svenska.',7374:'Rättar formuleringen och tydliggör när och med vilka byggare ett extra hus byggs.',7375:'I byfasen anger att byggnaden uppförs under den fasen; fasnamnen följer spelets terminologi.',7377:'Källtexten säger barracks, alltså kasernen, inte utposten. Standardiserar Town Phase till stadsfas.',7378:'Fasbytet och skicka arbetare för att samla resurser är idiomatisk svenska.',7380:'Nordost anger riktning; frasen gör territoriets gräns tydlig.',7381:'Samlingsplats ställs in på åkern; högerklicket anges där.',7382:'Sammansatt ikonbenämning för enheten medborgare.',7383:'Rättar imperativkonstruktionen och uttrycker att lediga soldater ska bygga tornet.',7384:'Hack attack avser huggskada i spelets skadeindelning, inte en hackningsattack.',7385:'Slå tillbaka anfallet är naturligare än att försvara sig mot fienderna.',7387:'Rättar medans och klargör att nya enheter skickas för att samla in resurser.',7388:'Använder projektets etablerade storstadsfas och ett naturligt verb för fasövergången.',7389:'Fasbyte är kort och idiomatiskt i sammanhanget.',7391:'Skriver lågt räkneord med bokstäver och gör instruktionsföljden idiomatisk.',7392:'Förtydligar att soldaternas resursinsamling ska avbrytas och att små grupper ska leta efter fiendens centrum.',7394:'Rättar ordföljden och använder gemen för byggnadstypen i löptext.',7395:'Naturlig svensk formulering; icke-brytande blanksteg i spelnamnet bevaras.',7399:'Rättar couple till ett par, gör målsättningen tydlig och använder byfas, stadsfas och storstadsfas konsekvent.'}
review=[]
for j,i in enumerate(range(start,end+1)):
 r=rows[i-1];before=dict(pre[j]['live']);after=dict(before)
 if i in replacement:after['other']=replacement[i]
 review.append({'row':i,'translation_id':r['translation_id'],'source':r['source'],'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','rationale':notes.get(i,'Källtext och svensk måltext granskades rad för rad; korrekt befintlig formulering behålls.')})
env={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if '=' in x and not x.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/resource_translations/'
for x in review:
 q=s.get(base+x['translation_id'],timeout=60);q.raise_for_status();a=q.json()['data']['attributes']
 if (a.get('strings') or {})!=x['target_before']:raise RuntimeError('Live changed before patch at row '+str(x['row']))
 time.sleep(.06)
for x in review:
 if x['target_after']!=x['target_before']:
  q=s.patch(base+x['translation_id'],json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['target_after'],'reviewed':True}}},timeout=60);q.raise_for_status();time.sleep(.12)
read=[]
for x in review:
 q=s.get(base+x['translation_id'],timeout=60);q.raise_for_status();a=q.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['target_after'] or a.get('reviewed') is not True:raise RuntimeError('Readback mismatch row '+str(x['row']))
 rows[x['row']-1]['target']=got;rows[x['row']-1]['reviewed_flag']=True;read.append({'row':x['row'],'translation_id':x['translation_id'],'live_forms':got,'target_matches_review':True,'reviewed':True});time.sleep(.06)
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(root/'line-review-7351-7400.json').write_text(json.dumps({'project':'0 A.D.','project_id':'o:wildfire-games:p:0ad','source_order':[start,end],'rows_reviewed':50,'previous_work_check':'Compared against archived reviewed PO, previous translation backup, and the 0 A.D. project terminology decisions. Tutorial terms checked against the project UI glossary and prior reviewed strings.','changes_proposed':sum(x['target_after']!=x['target_before'] for x in review),'rows':review},ensure_ascii=False,indent=2)+'\n')
po=POFile();po.metadata={'Project-Id-Version':'0 A.D.','PO-Revision-Date':'2026-12-19 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in review:
 r=rows[x['row']-1];po.append(POEntry(msgctxt=x['translation_id'].split(':l:')[0],msgid=r['source'].get('other',''),msgstr=x['target_after'].get('other','')))
po.save(str(root/'batch-7351-7400.sv.po'));(root/'batch-7351-7400-targets.txt').write_text('\n'.join(e.msgstr for e in po)+'\n');(root/'batch-7351-7400-live-verification.json').write_text(json.dumps({'project':'0 A.D.','rows_checked':50,'live_translation_matches_review':50,'reviewed_true':50,'patched_rows':[x['row'] for x in review if x['target_after']!=x['target_before']],'rows':read},ensure_ascii=False,indent=2)+'\n')
p=json.loads((root/'review-progress.json').read_text());p['rows_reviewed_line_by_line']=end;p['rows_remaining']=p['total_rows']-end
if [start,end] not in p['completed_ranges']:p['completed_ranges'].append([start,end])
n=sum(x['target_after']!=x['target_before'] for x in review);p['unique_corrections_submitted_and_readback_verified']+=n;p['api_patch_requests_including_punctuation_restore']+=n;p['reviewed_status_verified_for_changed_translations']+=n;(root/'review-progress.json').write_text(json.dumps(p,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'reviewed':50,'patched':[x['row'] for x in review if x['target_after']!=x['target_before']],'corrections':n},ensure_ascii=False))
