import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;rows=json.loads((P/'veyon-5_0-unique-review.json').read_text())
translations={
36:'LDAP-träd för datorer',
37:'är inte den lokala datorn',
38:'Programnamn',
39:'LDAP-bindning',
40:'Du har ställt in att datorns värdnamn ska lagras som ett fullständigt kvalificerat domännamn (FQDN), men du angav ett värdnamn utan domän.',
41:'Målkatalog',
42:'Du har ställt in att datorns värdnamn ska lagras som ett enkelt värdnamn utan domän, men du angav ett värdnamn med en domändel.',
43:'gruppmedlemmar',
44:'LDAP-träd för användare',
45:'Ange användarnamn och lösenord för ditt domän- eller LDAP-konto för att få åtkomst till datorerna.',
46:'användargrupper',
47:'LDAP-träd för grupper',
48:'Lösenord',
49:'Det gick inte att ta emot filen ”%1” eftersom den inte kunde öppnas för skrivning!',
50:'Den öppna sessionen är en användarsession',
51:'Filter för datorgrupper',
52:'Alternativ',
53:'Värddatorns fil med privat nyckel',
54:'Skapa nyckelpar',
55:'Datorn hittades inte',
56:'Ingen användare är inloggad lokalt',
57:'Det gick inte att konfigurera brandväggen för Veyon-tjänsten.',
58:'Attribut för datorns visningsnamn',
59:'Överför filer till fjärrdatorn',
60:'Det gick inte att hitta en dator med värdnamnet ”%1”. Kontrollera värdnamnet eller parametern för LDAP-trädet med datorer.',
61:'datorobjekt',
62:'Attribut för datorns värdnamn',
63:'Autentiseringen är korrekt konfigurerad på den här datorn.',
64:'LDAP-träd för användare',
65:'Välj vilken nyckels åtkomstgrupp som ska anges!',
66:'Attribut för datorns plats',
67:'Utför följande steg för att konfigurera autentisering med nyckelfil:',
68:'LDAP-träd för datorer',
69:'användarobjekt',
70:'Sökningen i LDAP-basens namnområde (DN) lyckades. Följande poster hittades:\n\n%1',
}
assert set(translations)==set(range(36,71))
review=[]
for i,t in translations.items():
 x=rows[i-1];review.append({**x,'target':{'other':t},'row_by_row_reviewed':True,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell granskning av betydelse, svensk UI-terminologi, platshållare och källkontext.'})
(P/'review-batch-131.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-131-strings.txt').write_text('\n'.join(x['target']['other'] for x in review)+'\n');(P/'lint-131.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon 5.0 unique rows 36-70</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target']['other'])+'</translation></message>\n' for x in review)+'</context></TS>\n');print('prepared',len(review))
