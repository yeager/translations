import json
from pathlib import Path
import polib
D=Path(__file__).parent
rows=json.loads((D/'live.json').read_text())
translations={
1000:'MiB-bas',1001:'MiB:s aktiviteter',1002:'Män i svart',
1003:'Organisationen liknar X-Com på flera sätt: den har avancerad teknik och ingriper när händelser med koppling till utomjordingar inträffar. Den tycks dock vara mer inriktad på att dölja utomjordingarna än att bekämpa dem. Vi måste tillfångata en av ledarna för att få veta mer.',
1004:'MiB och X-Com är två sidor av samma mynt. Båda grundades av världens maktelit, men medan X-Com skapades för att bekämpa inkräktarna grundades MiB för att blidka dem. Det verkar som om världens ledare ville hålla sina handlingsalternativ öppna.',
1005:'Skadad personlig rustning',1006:'Reparation av personlig rustning',1007:'Skadad kraftdräkt',1008:'Reparation av kraftdräkt',1009:'Skadad flygdräkt',1010:'Reparation av flygdräkt',
1011:'En kombination av kraftdräkten och hopprustningen, försedd med en svävares antigravitationsenhet som ger full rörelsefrihet på slagfältet.',
1012:'X-Coms standardoverall ger bara grundläggande skydd men maximal rörlighet. Den delas automatiskt ut till alla X-Com-agenter som inte kvalificerar sig för avancerad rustning.',
1013:'Vanliga civila skyddas inte av någon rustning.',1014:'Juggernautdräkt',1015:'Skadad Juggernautdräkt',1016:'Reparation av Juggernautdräkt',1017:'JUGGERNAUTDRÄKT',1018:'Den här supertunga rustningen är utformad för att ge maximalt skydd mot utomjordingarnas kraftfullaste vapen.',
1019:'Hopprustning',1020:'HOPPRUSTNING',
1021:'Den här rustningen har en antigravitationsenhet som utvunnits ur en död svävare och ger X-Com-trupperna begränsad flygförmåga. Enheten har begränsad lyftkraft, så rustningen är inte lika tålig som den personliga rustningen. Den ökade rörligheten ger ändå X-Com ett taktiskt övertag utan motstycke.',
1022:'Skadad hopprustning',1023:'Reparation av hopprustning',1024:'Antigravitationsmodul',1025:'ANTIGRAVITATIONSMODUL',
1026:'Den här lilla utomjordiska antigravitationsenheten har utvunnits ur en död svävare. Den ger inget extra skydd, men låter en X-Com-agent flyga.',1027:'Skadad antigravitationsmodul',1028:'Reparation av antigravitationsmodul',1029:'CIVIL',
1030:'Mutonvakt',1031:'Mutonpretorian',1032:'Mutonbefälhavare',1033:'Mutonlik',1034:'Mutonskuggare',
1035:'Dessa mutonkvinnor har utvecklat hjärnstrukturer som ger dem psioniskt kamouflage. De är dessutom ännu snabbare och smidigare, men har något mindre muskelmassa. De här sällsynta enheterna används för spaning och understöd vid större utomjordiska operationer bakom fiendens linjer.',1036:'Mutonskuggarens lik',1037:'Stridsanalys av mutoner',
1038:'Cerebreal',1039:'Stridsanalys av Cerebreal',1040:'Cerebreal-larv',1041:'Stridsanalys av Cerebreal-larv',1042:'Cerebreal-larvterrorist',1043:'Cerebrealsoldat',1044:'Cerebrealläkare',1045:'Cerebrealtekniker',1046:'Cerebrealnavigator',1047:'Cerebrealledare',1048:'Cerebrealbefälhavare',1049:'Cerebreallik',1050:'Cerebreal-larvlik',1051:'Obduktion av Cerebreal',1052:'Obduktion av Cerebreal-larv',
1053:'Cerebrealerna är en ras som inte är helt integrerad i det utomjordiska, bikupeliknande samhället. De verkar snarare vara allierade som av outgrundliga skäl gått med på att tjäna inkräktarna. De besitter oerhört starka psioniska krafter som kan riktas som vapen: en våldsam plasmastöt som drivs enbart av viljekraft. Deras självständiga och helt främmande tankemönster gör dem oförutsägbara, men också mer benägna att gripas av panik än andra utomjordiska raser.',
1054:'Det här exemplaret tillhör inte någon vanlig utomjordisk ras: dess arvsmassa skiljer sig helt från människans och från de flesta utomjordiska arters, och det verkar ännu främmande än de flesta andra livsformer från rymden. Större delen av kroppen består av nervvävnad. Nästan allt annat är avancerad cybernetik som håller den väldiga ”hjärnan” i gång. Den verkar inte kunna använda handvapen och saknar betydande naturliga försvar. Det finns inte mycket mer att säga om den här skräckinjagande varelsen.',
1055:'Det här är ett ungt Cerebreal inneslutet i ett litet UFO-liknande fordon som skydd på slagfältet. Det är inte lika kraftfullt som ett vuxet Cerebreal, men är ändå en formidabel motståndare med hög intelligens och betydande psionisk motståndskraft. Farkosten är utrustad med ett dödligt plasmavapen.',
1056:'Den här varelsen består nästan helt av hjärnvävnad innesluten i en svävande kapsel. Kapseln är mycket tålig mot skador, särskilt kulor och laserstrålar. Den har även ett plasmavapen som liknar plasmageväret.',
1057:'Förföljare',1058:'Stridsanalys av förföljare',1059:'Förföljar­soldat',1060:'Förföljar­läkare',1061:'Förföljar­tekniker',1062:'Förföljar­navigator',1063:'Förföljar­ledare',1064:'Förföljar­befälhavare',1065:'Förföljarlik',1066:'Obduktion av förföljare',
1067:'Förföljaren är en lätt cybernetisk anfallsenhet byggd för snabbhet och smidighet. Den har en enkel men effektiv psykologisk drivkraft som bygger på instinkterna att slåss eller fly. Den tål kulor ganska väl, men kan stoppas med eld eller explosioner. Den korta svansen fungerar som motvikt och är användbar vid snabba språng.',
1068:'Den här varelsen är en cyborg med robusta robotben. Kroppen skyddas av ett tunt lager pansar, men den biologiska vävnaden är ganska känslig för skador. Kroppens biologiska delar fyller bara de grundläggande funktionerna; något egentligt matsmältningssystem finns inte. Hjärnan är välutvecklad och uppvisar alla typiska rovdjursdrag.',
1069:'Chtonit',1070:'Stridsanalys av chtonit',1071:'Chtonitsoldat',1072:'Chtonitläkare',1073:'Chtonittekniker',1074:'Chtonitnavigator',1075:'Chtonitledare',1076:'Chtonitbefälhavare',1077:'Chtonitlik',1078:'Obduktion av chtonit',
1079:'Chtoniterna är en robust utomjordisk ras som lämpar sig väl för enklare arbete och hårda miljöförhållanden. De föredrar att leva i underjordiska komplex och skulle skadas av solljus om det inte vore för deras ögonimplantat. De har genomsnittlig intelligens men är fullt kapabla att föra krig mot mänskligheten.',
1080:'Den här utomjordingen har en stark och tålig kropp men liknar oss i övrigt. Den tjocka huden skyddar väl mot både kulor och klingor. Ögonen skyddas av ett par cybernetiska ”glasögon” som verkar förbättra synen och samtidigt skydda dem.',
1081:'Gazer',1082:'Stridsanalys av Gazer',1083:'Gazersoldat',1084:'Gazerläkare',1085:'Gazer­tekniker',1086:'Gazernavigator',1087:'Gazerledare',1088:'Gazerbefälhavare',1089:'Gazerlik',1090:'Holodrönarlik',1091:'Obduktion av Gazer',1092:'Holodrönare',1093:'Stridsanalys av holodrönare',1094:'Holodrönarterrorist',1095:'Obduktion av holodrönare',
1096:'Gazers liknar sköldpaddor som går på bakbenen och är lika tåliga som de ser ut. Deras skrymmande, tunga rustning ger ett mycket starkt skydd mot alla slags skador, särskilt pansarbrytande ammunition och plasmavapen.',
1097:'Det stora, ensamma ögat är den här utomjordingens mest framträdande anatomiska drag. Den har kräftdjursliknande egenskaper men är betydligt mer utvecklad. Den mycket tjocka rustningen är en del av kroppen, inte något som bara bärs utanpå. Cybernetiska implantat utgår från den och är kopplade till organen. Rustningen fungerar som ett skal.',
1098:'Holodrönare är levande, svävande artillerivapen. De skyddas av en plasmabubbla som stör plasmaattacker och eld. Det kan vara så att de utvecklades särskilt för strid mot fiender som använder plasmavapen. Mekanismen blir för varm och radioaktiv för att kunna användas i mänsklig rustning.',
1099:'Den här mycket komplexa automaten drivs av en Eleriumkärna som är enorm i förhållande till dess storlek. Två stavar sträcker sig från kärnan och sprider plasmabubblan som omsluter varelsen. Kärnan kan uppenbarligen överladdas och lagra överskottsenergin för att alstra en kraftfull laserstråle.'
}
assert set(translations)==set(range(1000,1100))
proposal=[];batch=[]
for i in range(1000,1100):
 r=rows[i];source=(r.get('source') or {}).get('other','');assert source
 proposal.append({'i':i,'key':r['key'],'source':source,'string_id':r['string_id'],'translation_id':r['translation_id'],'previous_target':(r.get('target') or {}).get('other','')})
 batch.append({'i':i,'t':translations[i].replace('\u00ad','')})
(D/'review-proposal-1000-1099.json').write_text(json.dumps(proposal,ensure_ascii=False,indent=2)+'\n')
(D/'batch-1000-1099.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'OpenXcom Mods / Final Mod Pack','Report-Msgid-Bugs-To':'https://explore.transifex.com/openxcom/openxcom/','PO-Revision-Date':'2026-12-10 00:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for i in range(1000,1100):
 r=rows[i];po.append(polib.POEntry(msgid=r['source']['other'],msgstr=translations[i].replace('\u00ad',''),msgctxt=r['key'],comment=f'Transifex row {i}'))
po.save(str(D/'final-mod-pack-reviewed-1000-1099.sv.po'))
tm=polib.pofile('tools/swedish-tm/sv-transifex.po'); by={}
for e in tm:
 if e.msgstr:by.setdefault(e.msgid.casefold(),[]).append((e.msgid,e.msgstr))
m=[]
for i in range(1000,1100):
 src=rows[i]['source']['other']
 for ms,mt in by.get(src.casefold(),[]):
  if translations[i].casefold()==mt.casefold():m.append({'i':i,'source':src,'tm_source':ms,'tm_target':mt,'target':translations[i],'context_check':'Reviewed in OpenXcom item/lore context.'})
(D/'tm-exact-matches-1000-1099.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print('prepared',len(batch),'rows, context-matching exact TM matches',len(m))
