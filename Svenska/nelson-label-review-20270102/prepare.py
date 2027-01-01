import json
from pathlib import Path
p=Path('../nelson-source-coverage-20270101')
m=json.loads((p/'methods.json').read_text());t=json.loads((p/'translations.json').read_text())
a=[k for k,v in m.items() if v=='machine-review-required'][:65]
s=[
' (inaktiverad)',' (skrivskyddad)',t[a[2]],'%1 fel','%1 problem','%1 problem','%1 objekt','%1 ersatta','%1 ersättningar utförda.','%1× upplösning','%s – klart',
'%s överskrider MaxCompressionRatio: %s byte från %s komprimerade byte.',
'%s är inte definierat för dessa operander.','%s är inte installerat.','%s krävs.','%s är inte tillåtet.',
'%s kräver %s %s, installerade versioner: %s','%s kräver %s, installerade versioner: %s',
'%s-resurser kräver för närvarande Windows.','%s med egenskaper:',
'%s: inget variantval med namnet \'%s\'.','%s: inget av variantvillkoren är uppfyllt och inget (standard)val finns.',
'&Assistent','&Felsökning','&Docka','&Exempel','&NFlow','&Inställningar…','&Ta bort layout','&Spara aktuell layout…','&Terminal','&Tre kolumner','&Ordna dockade fönster sida vid sida','&Lossa från dockan','&Visa',
"'%s' kan inte ändras.","'SamplePoints'-värdet innehåller dubbletter.","'nostartup' och 'startup' utesluter varandra.",
'(HEAD frikopplad vid %s)','(inget svar)','(ingen titel)','(ingen)',
'(värden beräknade med alla interna fördröjningar satta till noll)','(variabel)','+ Öppna…','1 fel','2. En kurva','3. En yta',
"En URL kan bara öppnas för läsning (läge 'r').",'En destination krävs när källan inte slutar med .gz.','En destination krävs när källan inte slutar med .zst.',
"Ett nytt arkiv i minnet kräver läget 'w'.",'En ny version finns tillgänglig: %s','Ett värde krävs.',
t[a[54]],'Stöd för ARPACK saknas.',t[a[56]],'Om Nelson','Om Nelson.','Åtkomst nekad.','Lägg till & kör','Lägg till cell',
'Tillagda: %d, borttagna: %d, oförändrade: %d, skrivna: %d.\n','Alla avsnitt','Tillåt en gång'
]
assert len(a)==len(s),(len(a),len(s))
Path('fixes.json').write_text(json.dumps(dict(zip(a,s)),ensure_ascii=False,indent=2)+'\n')
