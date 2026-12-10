import json
from pathlib import Path
import polib
D=Path(__file__).parent
rows=json.loads((D/'live.json').read_text())
translations={
800:'Berg i tundraöken',801:'Berg i taigaskog',802:'Polär djungel',803:'Bergig djungel',804:'Djungeltempel',
805:'Machete',806:'En enkel och mångsidig klinga som används i många delar av världen både som redskap och närstridsvapen.{NEWLINE}>Styrkan ökar skadan',
807:'Mutonlik',808:'Mutonlik',809:'Mutonlik',810:'Sektoidlik',811:'Sektoidlik',812:'Svävarlik',813:'Attackhund',814:'Hundlik',815:'OBEPANSRAD (HUND)',816:'Bett',
817:'De här vältränade hundarna är fullt stridsdugliga. De är alltid lydiga och anfaller bara på order. För att inte röja deras position kan agenter kommunicera med hundarna med hjälp av ultraljudsvisselpipor.',
818:'Precisionsformning av legering',
819:'Genom att noggrant tillämpa kunskaperna från våra studier av utomjordiska kraftsystem har vi lärt oss att tillverka föremål av utomjordiska legeringar med betydligt större precision. Det gör att vi kan tillverka olika mekaniska delar helt av det här materialet.',
820:'Legeringsklingor',
821:'Upptäckten av utomjordiska legeringar gjorde det möjligt för våra forskare att tillverka nya verktyg med intressanta egenskaper, till exempel klingor av den legering som används i UFO:ernas ytterskal. De är i praktiken oförstörbara och behåller skärpan även efter lång tids användning.',
822:'Legeringskniv',823:'Den här stridskniven är tillverkad av utomjordiska legeringar, som gör eggen vassare än på knivar av alla andra material vi kan använda för ändamålet.',
824:'Legeringssvärd',825:'Det här specialtillverkade svärdet är ett effektivt närstridsvapen. Med soldatens styrka och skicklighet kan det fälla även tungt bepansrade fiender.{NEWLINE}>Styrkan ökar skadan',
826:'Stort bostadskvarter',827:'Den här anläggningen är avsedd för stora baser och är mer kostnadseffektiv än vanliga bostadskvarter. Den rymmer 200 personer med god komfort och erbjuder dessutom lagerutrymme för 50 enheter.',
828:'Stort förråd',829:'Anläggningen är betydligt dyrare än det vanliga förrådet, men erbjuder bättre organiserat förvaringsutrymme (kapacitet: 275 enheter).',
830:'Tung trupptransportör',831:'IRONFIST',832:'DEN HÄR TRUPPTRANSPORTÖREN DRIVS MED ELERIUM OCH ÄR SNABB OCH KRAFTFULL. DEN ÄR UTRUSTAD MED ETT DUBBELT RADARSYSTEM MED FÖRLÄNGD RÄCKVIDD.',
833:'Psionik',834:'STORMLANCE',835:'Stormlance-missil',836:'Stormlance-missiler',837:'Stormlance-missilkastare',838:'DEN HÄR RAKETEN HAR EN KRAFTFULL ELERIUMSTRIDSLADDNING.',
839:'Legeringsväst',840:'LEGERINGSVÄST',841:'Lik',842:'Den här ballistiska västen har förstärkts med utomjordiska legeringar för att bli betydligt tåligare.',
843:'Pansarväst',844:'PANSARVÄST',845:'Lik',846:'Den här keramiska skottsäkra västen skyddar mot projektiler och explosioner.',
847:'Hybrid/män i svart',848:'Hybridmöte med män i svart',
849:'En av de farligaste organisationerna bland de halvmänskliga hybridernas kontakter är de så kallade männen i svart, som driver sina egna intressen genom att söka kontakt med utomjordingar. Hybridnätverket träffar ibland representanter för Män i svart på sina uppdragsgivares vägnar för att förhandla, utbyta information och sannolikt smida planer mot mänskligheten. Sådana kontakter är förstås farliga för X-Com och bör hanteras snabbt.',
850:'Konvoj',
851:'För att infiltrera mänskliga institutioner behöver utomjordingarna förbereda sig noggrant, bland annat genom att transportera viktig last som dokument, föremål eller människor. Det arbetet utförs metodiskt av halvmänskliga hybrider, som använder sina kontakter och resurser för att flytta smuggelgods runtom i världen. Verksamheten är diskret, men utgör grunden för utomjordingarnas diplomati, som i sin tur kan leda till illavarslande överenskommelser med vissa människogrupper.',
852:'Hybridbas',
853:'Även om hybridnätverket saknar en samlad struktur behövs det oundvikligen vissa centra för data och förvaring. Hybridbaserna är mycket välförsvarade och utgör en stor utmaning för X-Coms trupper.',
854:'Möte mellan hybrider och utomjordingar',
855:'Även om de halvmänskliga hybriderna arbetar självständigt måste de då och då träffa sina uppdragsgivare för att få nya instruktioner och ny utrustning. Mötena hålls i avlägsna trakter, vanligtvis på platser som tillhör hybridnätverket. De utgör ett betydande hot mot X-Coms arbete eftersom de tydligt stärker utomjordingarnas inflytande på jorden.',
856:'Liten konvoj',857:'Medelstor konvoj',858:'Borg',859:'Atrium',860:'Herrgård',861:'Herrgård med män i svart',
862:'Raketgevär',863:'Raketgeväret är en klassisk raketkastare. Det är inte lika träffsäkert som X-Coms konstruktion, men utgör ändå ett stort hot mot både människor och tunga vapenfordon.',864:'Raket till RPG',
865:'Jaktgevär',866:'Den här typen av gevär används främst för jakt på vilt runtom i världen. Vid behov kan det användas som precisionsgevär, men presterar betydligt sämre än motsvarande X-Com-vapen.',867:'Magasin till jaktgevär',868:'Lätt pistol',869:'Magasin till lätt pistol',870:'Den här lilla och pålitliga pistolen är populär bland civilbefolkningen.',
871:'Kortpipig revolver',872:'Den här revolvern är populär bland poliskårer världen över. Jämfört med moderna militära konstruktioner har den måttliga prestanda, men är ändå ett farligt skjutvapen.',873:'Magasin till kortpipig revolver',
874:'Pumpactionhagelgevär',875:'Ett klassiskt hagelgevär som används av poliskårer och för självförsvar av privatpersoner i vissa länder.',876:'Hagelpatroner till pumpactionhagelgevär',877:'Dynamit',878:'Dynamit är långt ifrån modernt, men kan fortfarande vara ett mycket farligt vapen i händerna på en desperat stridande.',
879:'AK-47',880:'Världens mest spridda automatkarbin. AK-47 är ett pålitligt och kraftfullt vapen trots att det är betydligt föråldrat jämfört med X-Coms vapenteknik.',881:'Magasin till AK-47',882:'Uzi',883:'Uzi används av både specialstyrkor och upprorsgrupper världen över. Det är en ikonisk kulsprutepistol som trots sin ålder fortfarande kan utgöra ett hot mot X-Com.{NEWLINE}>Automatsalva: 6 skott',884:'Magasin till Uzi',
885:'Stridsanalys av chryssalider',886:'Hybridlik',887:'Utomjordiskt drönarlik',888:'Obduktion av utomjordisk hybrid',
889:'Som väntat är den här varelsen bara delvis mänsklig. Dess DNA innehåller många fragment som sannolikt har utomjordiskt ursprung. Det har gett den ovanliga drag, som onormalt stora ögon och vit, glåmig hud. Kroppens kemi verkar däremot vara tämligen normal för en jordisk primat, och dess fysiska förmågor tycks vara jämförbara med en människas.',
890:'Utomjordisk hybrid',891:'Stridsanalys av hybrider',892:'Hybridarbetare',893:'Hybridagent',894:'Hybridspecialist',895:'Hybridförman',
896:'Utomjordiska hybrider är korsningar mellan människor och sektoider, skapade för att infiltrera och övervaka jorden samt utföra olika uppgifter i samband med invasionen. Trots att de uppenbart ser omänskliga ut har de kamouflageteknik som låter dem röra sig obemärkta bland oss. De står under begränsad psionisk kontroll av sina uppdragsgivare, men lojaliteten upprätthålls främst genom hot och indoktrinering. Hybriderna arbetar ungefär som mänskliga underrättelsetjänster och använder nästan uteslutande utrustning som finns på jorden.',
897:'Utomjordisk drönare',898:'Utomjordiska drönare är inte egentligen utomjordiska, eftersom hybridernas specialister bygger dem på jorden enligt uppdragsgivarnas instruktioner. Drönarnas främsta uppgift är att vakta hybridernas gömställen och fästen. De är beväpnade med automatvapen, utgör ett stort hot mot våra trupper och sätts ofta in i stora antal.',899:'Drönarterrorist'
}
assert set(translations)==set(range(800,900))
proposal=[];batch=[]
for i in range(800,900):
 r=rows[i]; source=(r.get('source') or {}).get('other',''); assert source
 proposal.append({'i':i,'key':r['key'],'source':source,'string_id':r['string_id'],'translation_id':r['translation_id'],'previous_target':(r.get('target') or {}).get('other','')})
 batch.append({'i':i,'t':translations[i]})
(D/'review-proposal-0800-0899.json').write_text(json.dumps(proposal,ensure_ascii=False,indent=2)+'\n')
(D/'batch-0800-0899.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile(); po.metadata={'Project-Id-Version':'OpenXcom Mods / Final Mod Pack','Report-Msgid-Bugs-To':'https://explore.transifex.com/openxcom/openxcom/','PO-Revision-Date':'2026-12-10 00:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i in range(800,900):
 r=rows[i];po.append(polib.POEntry(msgid=r['source']['other'],msgstr=translations[i],msgctxt=r['key'],comment=f'Transifex row {i}'))
po.save(str(D/'final-mod-pack-reviewed-0800-0899.sv.po'))
# Exact TM data are retained as evidence; each candidate still requires contextual approval.
tm=polib.pofile('tools/swedish-tm/sv-transifex.po'); by={}
for e in tm:
 if e.msgstr: by.setdefault(e.msgid.casefold(),[]).append((e.msgid,e.msgstr))
m=[]
for i in range(800,900):
 src=rows[i]['source']['other']
 for ms,mt in by.get(src.casefold(),[]):
  if translations[i].casefold()==mt.casefold():m.append({'i':i,'source':src,'tm_source':ms,'tm_target':mt,'target':translations[i],'context_check':'Reviewed in OpenXcom item/map context.'})
(D/'tm-exact-matches-0800-0899.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print('prepared',len(batch),'rows, context-matching exact TM matches',len(m))
