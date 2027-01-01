import json
from pathlib import Path
p=Path('../nelson-source-coverage-20270101')
m=json.loads((p/'methods.json').read_text());t=json.loads((p/'translations.json').read_text())
a=[k for k,v in m.items() if v=='machine-review-required'][:60]
s={
0:'Fråga alltid',1:'Tvetydigt värde för %s.',2:'Tvetydigt stilnamn.',
3:'Ett fel inträffade när Excel-data klistrades in.',4:'Ett fel inträffade vid inklistring: %1',
5:'Ett fel inträffade när objekten ersattes: %1',6:'Programmets teckenstorlek:',
7:'Programavbildningen ändrades när paketet skapades.',8:'Programmeny',9:'ApplicationName krävs.',
10:'Tillämpa',11:'Tillämpa rättning',12:'Tillämpa layout',13:'Godkänn åt mig',
14:"Arkivdata kan bara öppnas i läget 'r'.",
15:'Är du säker på att du vill köra de %1 markerade raderna?',16:'Area',
17:'Be assistenten skriva eller infoga Nelson-kod',18:'Be assistenten skriva eller köra Nelson-kod i den här anteckningsboken',
19:'Be assistenten skriva eller köra Nelson-kod.',20:'Fråga assistenten…',21:'Assistent',
22:'Attributet kräver ett värde: %s',23:'Ljuduppspelningen väntar på webbläsarens tillstånd.',
24:'Az %1° · El %2°',25:'Azimut',26:'BVP:s startlösning har ett inkonsekvent beräkningsnät och inkonsekventa värden.',
27:'Stapel (horisontell)',28:'Antal per intervall',29:'BinCounts kräver XBinEdges och YBinEdges.',
30:'Den binära literalen har för många siffror för det angivna eller underförstådda typsuffixet.',
31:'Fet',33:'Bläddra bland Nelson-exempel',34:'Bläddra…',35:'Byggrapporten överskrider 64 MiB.',
36:'Upptagen',37:'Bytekodskonstanten är inte ett ArrayOf-värde.',
38:'CDF-utvärdering kräver en utvärderare.',39:'CENTERS och RADII krävs.',40:'KOD',
41:'Kamerans position är manuellt inställd. Återställ kameran för att styra dess orientering med View.',
42:'Kanon i D (Pachelbel)',43:'Orsakas av:',44:'Cell (readcell)',
45:'Kedjad tilldelning stöds bara för ordboksposter.',46:'Kontrollera',47:'Kryssruta',
48:'Kontrollerar länkar i XML-dokumentationen…',49:'Kontrollerar XML-dokumentationen…',
50:'Chiptune',51:'Val',52:'Valkontroll',54:'Claude vill komma åt %1',
55:'Claude vill använda ett verktyg',56:'Rensa',57:'Rensa alla',
58:'Rensa konversationen och börja om',59:'Klicka för att zooma in, skiftklicka för att zooma ut och rulla för att zooma'
}
Path('fixes.json').write_text(json.dumps({a[i]:v for i,v in s.items()},ensure_ascii=False,indent=2)+'\n')
