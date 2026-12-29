import json,yaml,re,collections,pathlib,shutil,polib
P=pathlib.Path
a=json.loads(P('false-friends-458.json').read_text())
t={
0:'Makro för värmeutjämning i kammaren och byggplattan',
1:'Makro för mekanisk nivåjustering av byggplattan (QGL/Z-Tilt)',
2:'Manuell nivåjustering av byggplattan',
3:'Inget makro för utskriftsstart hittades',
4:'Inget att spara.',
5:'Inget sparades',
6:'Inget sparades och värmarna är avstängda.',
7:'Inget sparades.',
8:'Meddela när utskriften är klar',
9:'Förskjutningarna sparades',
11:'Stäng av och kontrollera byggplattans kabelanslutning.',
12:'Kommandot före utskrift misslyckades: {}',
13:'Förvärmning: alla {} verktyg och byggplattan inställda',
14:'Förvärmning: {} och byggplattan inställda',
15:'Förbereder utskrift...',
16:'Skriv ut',
17:'Utskriftsinformation',
18:'Utskriften återupptogs inte',
19:'Utskriften misslyckades',
20:'Utskriftstimmar',
21:'Utskriftsbibliotek',
22:'Utskriften avbröts',
23:'Utskriften avbruten',
24:'Utskriften är klar',
25:'Utskriften slutförd',
26:'Skriv ut kopior',
27:'Utskriftsinformation',
28:'Utskriften startade inte',
29:'Utskriften startade inte – skrivaren kan vara upptagen eller frånkopplad (B3-avläsningar={}, status=0x{:02X}, fel=0x{:02X})',
30:'Utskriften misslyckades',
31:'Utskriftsfilen kunde inte öppnas',
32:'Utskriftsfilen kunde inte läsas',
33:'Skriv ut foton',
34:'Utskriftsförberedelsen misslyckades: {}',
35:'Utskriften återupptagen',
36:'Utskriftsinställningen misslyckades',
37:'Utskriftsinställningen misslyckades: internt fel',
38:'Tidsgränsen för att invänta slutförd utskrift överskreds',
39:'Starta om den fasta programvaran och kontrollera kabeln till byggplattans värmare.',
40:'Återupptar utskriften...',
41:'Sparat för {}. Varje {}-utskrift börjar med det.',
42:'Ställ in och övervaka byggplattans temperatur',
43:'Visa utskriftsförlopp',
44:'Spolen sparades',
45:'Starta utskrift',
46:'Startar utskrift...',
47:'Insticksprogrammet HelixPrint gör det möjligt att snabbt ändra G-kod direkt på skrivaren, till exempel genom att hoppa över höjdkartan för byggplattan vid snabba omutskrifter.',
48:'Kontrollen visade att byggplattan är smutsig eller täcks av ett föremål.',
49:'Byggplattans värmare. Ställ in temperaturen och följ grafen på skärmen för byggplattans temperatur.',
50:'Den begärda temperaturen för byggplattan ligger utanför det tillåtna intervallet.',
51:'Den uppmätta temperaturen för byggplattan ligger utanför intervallet. Givaren är lös eller skadad.',
52:'Skrivaren ändrade inte kontrollen av byggplattan',
53:'Skrivaren ändrade inte kontrollen av byggplattan: {}',
54:'Resultatet är borta. Klipper startades om innan det sparades. Kör kalibreringen igen.',
55:'Stegen före utskrift som du stängde av kan inte tillämpas på den här .3mf-filen. Aktivera dem igen för att skriva ut den.',
56:'Det här insticksprogrammet låter HelixScreen styra alternativ vid utskriftsstart, som höjdkarta för byggplattan och QGL.',
57:'Utskriften kan inte återupptas. Starta om den eller stäng av kontrollen av byggplattan om problemet återkommer.',
58:'Skrivaren har inget {}-kommando, så Z-förskjutningen kan inte sparas.',
59:'Konfigurationen för {0} anger {1}, men den verkar vara i originalskick (säkerhet {2} %). En felaktig profil tillämpar fel alternativ och förinställningar före utskrift.',
60:'Tornen skrivs ut vid max_accel, {:.0f} mm/s². Ställ in det på det högsta värde du skriver ut med.',
61:'Stäng av kontrollen av byggplattan',
62:'Matar ut efter utskrift',
63:'Väntar på byggplattans temperatur...',
64:'Z-givare för nivåjustering av byggplattan och skapande av höjdkarta',
65:'Z-förskjutningen sparades',
66:'Kalibreringsresultaten väntar fortfarande på att sparas. Om du sparar ditt val nu startas Klipper om och resultaten försvinner.',
67:'Ändringen sparades inte och {} kunde inte återställas. Säkerhetskopian finns i {}.',
68:'Ändringen sparades inte. Din konfiguration återställdes.',
69:'Allt blev inte sparat: {}',
70:'Temperaturen på byggplattan kunde inte ändras, så inget startades.',
73:'Filamentsystemet rapporterar fortfarande ett fel: {}. Vill du skriva ut ändå?',
74:'Skrivaren har ännu inte rapporterat byggplattans storlek. Försök igen om en stund.',
75:'Dina ändringar i {} kommer inte att sparas.',
76:'{} innehåller nu {}; dina ändringar i {} sparades inte.',
77:'Skriv ut etikett',
78:'Utskriften är klar',
79:'HelixScreen kan inte ändra den här filen. {0} kan ange en egen temperatur för byggplattan.',
80:'HelixScreen kan inte ändra den här filen. Filamenten behöver olika temperaturer på byggplattan.',
81:'Utskriften sitter fortfarande fast på byggplattan',
82:'MENY FÖR PAUSAD UTSKRIFT',
}
rx=re.compile(r'\{[^{}]*\}|%(?:\([^)]+\))?(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.\d+)?[diuoxXfFeEgGaAcspn%]')
root=P('aligned-candidates-459')
if root.exists():shutil.rmtree(root)
shutil.copytree('aligned-candidates-457',root)
f=root/'helixscreen--helixscreen.jsonl'
rows=[json.loads(l) for l in f.read_text().splitlines()]
h=yaml.safe_load(P('helixscreen-sv-context-457.yml').read_text())
d=polib.POFile();d.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
log=[]
for i,new in t.items():
 x=a[i];assert x['project']=='helixscreen--helixscreen'
 src=x['source'];assert collections.Counter(rx.findall(src))==collections.Counter(rx.findall(new)),(i,src,new)
 m=[r for r in rows if r['context']==x['context'] and r['source']==[src]]
 assert len(m)==1 and m[0]['candidate']==x['target'],i
 m[0]['candidate']=new;m[0]['status']='locally_reviewed'
 h['translations'][src]=new;d.append(polib.POEntry(msgid=src,msgstr=new))
 log.append({'source':src,'before':x['target'],'after':new})
f.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
yaml.safe_dump(h,open('helixscreen-sv-context-459.yml','w'),allow_unicode=True,sort_keys=False,width=100000)
d.save('helixscreen-delta-459.po')
P('helixscreen-review-459.json').write_text(json.dumps(log,ensure_ascii=False,indent=2))
P('helixscreen-459-text.txt').write_text('\n'.join(x['after'] for x in log)+'\n')
print('rättade',len(log))
