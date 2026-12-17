import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'veyon-5_0-unique-review.json').read_text())
translations={
1:'Markera alla',
2:'datorbehållare',
3:'är den lokala datorn',
4:'Exportera nyckel',
5:'Inbyggd katalog',
6:'Det gick inte att hitta några %1. Kontrollera parametrarna %2 och ange namnet på ett befintligt objekt.\n\n%3',
7:'Åtkomst till dator och lokal dator',
8:'Webbplatsens namn',
9:'Importera nyckel',
10:'Ogiltigt testvärde',
11:'LDAP-bindningen misslyckades',
12:'Det angivna användarnamnet eller lösenordet är fel. Ange giltiga inloggningsuppgifter eller byt till en annan autentiseringsmetod med Veyon Configurator.',
13:'inte finns på samma plats',
14:'Grupp %1',
15:'Baskatalog för filen med den offentliga nyckeln',
16:'Autentiseringsfel',
17:'Aktiverad',
18:'Ingen har ännu anslutit till den lokala datorn',
19:'inte är medlem i gruppen',
20:'Klicka på den här knappen för att överföra filer från din dator till alla datorer.',
21:'LDAP-testet misslyckades',
22:'Nyckelfiler (*.pem)',
23:'användare',
24:'Inloggningen misslyckades med det angivna användarnamnet och lösenordet. Försök igen!',
25:'Ange namnet på användargruppen eller rollen som autentiseringsnyckeln ska importeras för.\n\nKontrollera att namnen på tillhörande nycklar är identiska på alla datorer.',
26:'Ogiltigt värdnamn',
27:' sekunder',
28:'LDAP-anslutningen misslyckades',
29:'Datorer',
30:'Sökningen efter %1 %2 med det konfigurerade filtret lyckades.',
31:'TLS-konfiguration',
32:'Avmarkera alla',
33:'Veyon',
34:'LDAP-bindningen lyckades',
35:'Autentisering',
}
assert set(translations)==set(range(1,36))
review=[]
for i,t in translations.items():
 x=rows[i-1];review.append({**x,'target':{'other':t},'row_by_row_reviewed':True,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell granskning av betydelse, svensk UI-terminologi, platshållare och källkontext.'})
(P/'review-batch-130.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-130-strings.txt').write_text('\n'.join(x['target']['other'] for x in review)+'\n')
(P/'lint-130.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon 5.0 unique rows 1-35</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target']['other'])+'</translation></message>\n' for x in review)+'</context></TS>\n')
print('prepared',len(review))
