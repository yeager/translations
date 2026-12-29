import json,yaml,re,collections,pathlib,shutil,polib
P=pathlib.Path
a=json.loads(P('helix-terms-461.json').read_text())
t={
0:'Rensa alla säkerhetskopior i Endless Spool',
1:'Maximal hastighet för skrivhuvudet (mm/s)',
2:'Ny spole',3:'Inget paket för Endless Spool är installerat',4:'Ingen spole',
5:'Ingen aktiv spole i Spoolman.',6:'Ingen spole tilldelad',7:'Ingen spole länkad',
8:'Munstycke',9:'Munstycket rör sig',10:'Munstyckstemperatur',11:'Munstyckstemperaturer',
12:'Munstycksrengöring klar',13:'Stopp i munstycket upptäckt',
14:'Munstycket nådde inte {} – {} avbröts',15:'Munstyckets värmare kalibrerad',
16:'Munstycksintervall',17:'Munstyckets minvärde får inte överstiga maxvärdet',
18:'Munstycket ändrades inte. Skrivaren bekräftade inte ändringen.',
19:'Munstycket ändrades inte: {}',20:'Ingen information om munstycket rapporterades',
21:'Munstyckets målvärde sattes till {}',22:'Munstyckets temperatur måste vara %d–%s',
23:'Munstycket är för kallt för extrudering',24:'Munstycke:',
25:'Öppna kanalredigeraren när du laddar en ny spole',
26:'OpenAMS lagrar den här spolen i Spoolman, som här bara tar emot material, färg, varumärke och vikt',
27:'Pausar när filamentet tar slut om ingen matchande spole finns',
28:'Väntande spole',29:'Rikta kameran mot QR-koden på spolen',
30:'Mätningen stoppades på grund av skrivhuvudets tillstånd',
31:'Kom ihåg spolinformationen för kanalen efter utmatning',
32:'Ta först bort bypass-spolen från skrivhuvudet',
33:'Ta för hand bort kvarvarande filament från skrivhuvudet innan du laddar en annan spole.',
34:'Återställ Endless Spool',35:'Det gick inte att återställa Endless Spool',36:'Återställ Endless Spool?',
37:'Samma filament, ny spole',38:'Samma spole i {}? Tryck på Rensa om det är en ny.',
39:'Spara ändringarna för den här spolen?',40:'Spara till spole',
41:'Sparar till spole #{} i Spoolman',42:'Skanna spolens QR-kod',
43:'Skanna spolens etikett med streckkodsläsaren',44:'Välj spole',45:'Från sensor till munstycke',
46:'Spole',47:'Spole nr',48:'Spole #{}',49:'Spolen hittades inte',50:'Spolstorlek',
51:'Spolen arkiverad',52:'Spolen skapades',53:'Spolen raderad',
54:'Spolen är tom. Arkivera den i Spoolman.',55:'Spolmeny',
56:'Spolbyte per verktyg och kanal',57:'Spolvikt (g)',58:'Sparar fortfarande den här spolen…',
59:'Stopp mellan hubben och skrivhuvudet',60:'Stopp mellan spolen och kanalen',
61:'Byt till en matchande spole när filamentet tar slut',
62:'Byter till en annan spole när filamentet tar slut',
63:'IFS-rörelsesensorn såg ingen filamentrörelse under utskriften. Spolen kan vara trasslad, röret vikt, fel kanal registrerad som laddad eller gammalt filament kvar i skrivhuvudet.',
64:'Spolen i Spoolman som är laddad nu',
65:'Munstycket svalnade under pausen, så den fasta programvaran tillät inte att utskriften återupptogs.',
66:'Skrivaren extruderar några korta testlinjer med munstycket i ett hörn utanför utskriftsområdet och upprepar detta tills resultaten stämmer överens.',
67:'Munstycket värms till {} medan kylfläkten för detaljen går igenom sina hastigheter. För en exakt anpassning, montera kanalen som du använder vid utskrift. Det tar flera minuter.',
68:'Munstycket träffade utskriften eller byggplattan',
69:'Munstycket är under den lägsta temperatur som tillåts för extrudering.',
70:'Munstycket är varmt. Rengör det med trådborsten som följde med skrivaren och håll dockningsläget rent. Tryck sedan på Nästa.',
71:'Den begärda munstyckstemperaturen ligger utanför det tillåtna intervallet.',
72:'Väntetiden för munstycket överskreds. Börja om.',
73:'Den här CFS-programvaran visar ingen extern spolplats',
74:'Detta rensar alla säkerhetskopior i Endless Spool. Utskriften stannar när filamentet tar slut tills du konfigurerar Endless Spool igen.',
75:'Det här stämmer inte med den länkade spolen i Spoolman. Lägg till den som en ny spole eller uppdatera den länkade så att den stämmer?',
76:'Filamentet på den här spolen tog slut, så CFS kan inte dra tillbaka det kvarvarande filamentet.',
77:'Uppgifterna om den här spolen har ännu inte lästs in från Spoolman. Försök spara igen.',
78:'Växla förbikoppling av extern spole',
79:'Växla lysdioden på skrivhuvudet för en extruder',
80:'Skrivhuvud',81:'Kalibrering av skrivhuvudet pågår',
82:'Kalibrering av skrivhuvudets förskjutning',83:'Skrivhuvud X',84:'Skrivhuvud Y',
85:'Byte av skrivhuvud stoppades vid {}',
86:'Skrivhuvudet återvände inte till parkeringsläget: {}',
87:'Skrivhuvudet behöver underhåll',88:'Skrivhuvudet hittades inte',
89:'Kalibrering av skrivhuvudets förskjutning',90:'Skrivhuvudets förskjutningar ligger utanför intervallet',
91:'Skrivhuvudets position är okänd',92:'Filamentet matat ur skrivhuvudet',
93:'Aktivera Endless Spool och ange sedan reservporten',
94:'Slå på lysdioden på skrivhuvudet',95:'Okänd spole',
96:'Mata först ut från skrivhuvudet',97:'Red ut eller spola om spolen och återuppta sedan utskriften.',
98:'Uppdaterar skrivhuvud {}',99:'När filamentet på den här spolen tar slut fortsätter utskriften från {}.',
100:'När filamentet på den här spolen tar slut pausas utskriften.',
101:'munstycke',102:'{} är installerat men inställningen för Endless Spool är avstängd, så inget byte sker när filamentet tar slut.',
103:'{} är installerat, men inställningen för Endless Spool kunde inte läsas. Räkna inte med att funktionen är aktiv.',
104:'{} länkades till spole #{} i Spoolman via etiketten',
105:'{} spole rensad',106:'{}: etiketten anger spole #{} i Spoolman, som inte finns',
107:'Munstycket ändrat',108:'Munstycksstorlek',109:'Inställningar för skrivhuvudet',
110:'{} munstycke',111:'Makrot som kontrollpanelens knapp för munstycksförskjutning kör. Knappen är dold tills ett makro har angetts',
112:'Kalibrering av munstycksförskjutning',113:'Kalibreringen av munstycksförskjutning klar',
114:'Kalibreringen av munstycksförskjutning misslyckades: {}',
115:'Kalibreringen av munstycksförskjutning kanske fortfarande pågår. Tidsgränsen för svar överskreds.',
116:'Kalibreringen av munstycksförskjutning startade...',
117:'Tidsgränsen för kalibrering av munstycksförskjutning överskreds',
118:'Från munstyckets spets till blockets ovansida',
119:'Kanalen är tom och redo för en ny spole.',
120:'Munstyckets givare hittar Z-nollpunkten',
121:'Skrivaren känner inte igen materialet, så Endless Spool kan inte para ihop det.',
122:'Koppla om verktyg och reservspolar i Endless Spool',
123:'Spole #{} går till nästa laddade kanal',
124:'Aktivera Endless Spool och redigera sedan säkerhetskopiorna',
125:'Spole upptäckt: {}',126:'Spolen skannad',127:'Spolens etikett läst: {}',
128:'Spolen är tom. Arkivera den.',129:'Antal spolar: %zu',130:'Spolar: %zu/%zu',
131:'Uppdatera spole',132:'Sparat, men {} kunde inte rensas och visar fortfarande den här spolen.',
133:'Spolens post sparades, men en annan spole finns här nu.',
134:'Uppgifterna om den här spolen har ännu inte lästs in från Spoolman.',
135:'{} lämnades utan sin spole.',
136:'Skötsel av munstycke och länk',137:'Skötsel av munstycket',
138:'Anger standardvärdet för varje filament på den här extrudern. Spolens eller kanalens sparade värde ersätter det medan spolen är laddad.',
139:'Etiketten på {} tillhör spole #{}. Flytta den till spole #{}?',
140:'Förinställningar för skrivhuvudet',141:'Spara eller kassera ändringarna innan du skannar en spole',
142:'Kanalen glömmer den här spolen. Inget matas ut.',
143:'Den här spolen finns inte längre här. Kassera ändringarna, sätt tillbaka den och redigera den sedan.',
144:'Ny spole',145:'Använd en befintlig spole?',146:'Spolen finns på en annan kanal nu',
147:'Munstycket är fritt från utskriften',
}
assert len(t)==len(a),(len(t),len(a))
rx=re.compile(r'\{[^{}]*\}|%(?:\([^)]+\))?(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.\d+)?[diuoxXfFeEgGaAcspn%]')
root=P('aligned-candidates-462')
if root.exists():shutil.rmtree(root)
shutil.copytree('aligned-candidates-459',root)
f=root/'helixscreen--helixscreen.jsonl';rows=[json.loads(l) for l in f.read_text().splitlines()]
h=yaml.safe_load(P('helixscreen-sv-context-459.yml').read_text())
d=polib.POFile();d.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
log=[]
for i,new in t.items():
 x=a[i];s=x['source'][0]
 assert collections.Counter(rx.findall(s))==collections.Counter(rx.findall(new)),(i,s,new)
 m=[r for r in rows if r['context']==x['context'] and r['source']==x['source']]
 assert len(m)==1 and m[0]['candidate']==x['candidate'],i
 r=m[0];r['candidate']=new;r['status']='locally_reviewed';h['translations'][s]=new
 d.append(polib.POEntry(msgid=s,msgstr=new));log.append({'source':s,'before':x['candidate'],'after':new})
f.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
yaml.safe_dump(h,open('helixscreen-sv-context-462.yml','w'),allow_unicode=True,sort_keys=False,width=100000)
d.save('helixscreen-delta-462.po')
P('helixscreen-review-462.json').write_text(json.dumps(log,ensure_ascii=False,indent=2))
P('helixscreen-462-text.txt').write_text('\n'.join(x['after'] for x in log)+'\n')
print('rättade',len(log))
