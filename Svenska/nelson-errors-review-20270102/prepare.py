import json
from pathlib import Path
p=Path('../nelson-source-coverage-20270101')
m=json.loads((p/'methods.json').read_text());t=json.loads((p/'translations.json').read_text())
a=[k for k,v in m.items() if v=='machine-review-required'][:65]
s={
5:'Menade du %s?',6:'Skillnad',7:'Inaktivera alla',8:'Visa alla %d rader och %d kolumner',
9:'Visa inte den här dialogrutan igen.',10:'Docka i skrivbordet',11:'Dokumentation: %s',
12:'Klart',13:'Ladda ner',14:'Ladda ner %1',
15:'Dra en ruta för att zooma in, klicka för att zooma in och skiftklicka för att zooma ut',
16:'Dra och släpp',17:'Dra för att panorera',18:'Rullgardinsmeny',
19:'Dubbletter av namn i %s är inte tillåtna.',20:'En duplicerad WEIGHT-tagg upptäcktes.',
24:'Redigera programmets inställningar',25:'Elpiano',
26:'Det elektriska ekvationssystemet har en ö utan jordanslutning. Lägg till en Ground-komponent (ön innehåller %d block).',
27:'Elevation',28:'Aktivera',29:'Aktivera alla',30:'Aktivera kodanalysatorn',31:'Aktivera kodanalysatorn',
32:'Aktivera ljud',33:'Aktiverad',34:'Aktiverar ljud…',35:'Kryptering kräver ett lösenord och ett skrivläge.',
36:'Ange nytt variabelnamn:',37:'Tryck på Retur för att köra och Skift+Retur för en ny rad',
38:'Ekvation',39:'Felaktig formatspecifikation %s',40:'Fel när XSLT-stilmallen tillämpades.',
41:'Fel när Delaunay-trianguleringen beräknades. Punkterna kan ligga på samma linje.',
42:'Fel när det konvexa höljet beräknades. Punkterna kan ligga på samma linje.',
43:'Fel i',44:'Fel i Julia: %s',45:'Fel: %1',46:'Fel',47:'Utvärdera',48:'Utvärdera markeringen',
49:'Utvärdera markeringen (F9)',50:'Utvärderaren har inte initierats.',51:'Utvärderaren är null.',
52:'Varje ton syntetiseras i realtid i ren Nelson-kod. Spela med musen eller datorns tangentbord',
53:'Exempel: %s',54:'Excel-formatering upptäcktes.',55:'Körbar Nelson-kod',56:'Kör',57:'Avsluta Nelson?',
58:'Förklara vad eig gör',59:'Exportera',60:'Exportera PNG, SVG eller PDF till datorn som en nedladdning utan skrivbordsgränssnittet',
61:'Export blir tillgänglig när körningen är klar.',62:'Exportera dokumentet',63:'Exportera till HTML…',64:'Exporterad:'
}
Path('fixes.json').write_text(json.dumps({a[i]:v for i,v in s.items()},ensure_ascii=False,indent=2)+'\n')
