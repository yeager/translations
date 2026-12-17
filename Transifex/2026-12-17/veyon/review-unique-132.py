import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;rows=json.loads((P/'veyon-5_0-unique-review.json').read_text())
translations={
71:'är en annan än användaren som har loggat in på måldatorn',
72:'Ange Veyon-lösenordet:',
73:'Katalognamn',
74:'3) Exportera den offentliga nyckeln och importera den på alla klientdatorer med samma namn.',
75:'autentiseras med',
76:'Mer information finns i <a href="https://veyon.readthedocs.io/en/latest/admin/index.html">Veyons administratörshandbok</a>.',
77:'Det gick inte att söka i det konfigurerade bas-DN:et. Kontrollera parametern för bas-DN.\n\n%1',
78:'LDAP-träd för datorgrupper',
79:'Lägg till i grupp',
80:'Testa bindning till en LDAP-server',
81:'Enkelt lösenord',
82:'LDAP',
83:'Standardkällkatalog',
84:'Användarnamn',
85:'Det gick inte att hitta några %1 med det konfigurerade filtret. Kontrollera LDAP-filtret för %1.\n\n%2',
86:'Användaren hittades inte',
87:'Det gick inte att söka efter bas-DN via namngivningskontexter. Kontrollera parametern för attributet för namngivningskontext.\n\n%1',
88:'Testa',
89:'datorgrupper',
90:'Platser och datorer',
91:'LDAP-testet %1 lyckades',
92:'är inte ansluten',
93:'Ta bort från grupp',
94:'Särskiljande namn (Samba/AD)',
95:'Veyon-inloggning',
96:'Attribut för gruppmedlemskap',
97:'Fjärråtkomst: %1',
98:'Autentiseringsnyckelfilerna är inte korrekt konfigurerade på den här datorn. Skapa nya nyckelfiler eller byt till en annan autentiseringsmetod i Veyon Configurator.',
99:'Veyon-inloggning',
100:'...',
101:'CA-certifikatfil',
102:'Nyckelfil',
103:'Uppdateringsintervall:',
104:'Anslutningen till LDAP-servern och LDAP-bindningen lyckades. De grundläggande LDAP-inställningarna är korrekt konfigurerade.',
105:'Ange användarnamn och lösenord för att få åtkomst till datorerna.',
}
assert set(translations)==set(range(71,106));review=[]
for i,t in translations.items():
 x=rows[i-1];review.append({**x,'target':{'other':t},'row_by_row_reviewed':True,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell granskning av betydelse, svensk UI-terminologi, platshållare och källkontext.'})
(P/'review-batch-132.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-132-strings.txt').write_text('\n'.join(x['target']['other'] for x in review)+'\n');(P/'lint-132.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon 5.0 unique rows 71-105</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target']['other'])+'</translation></message>\n' for x in review)+'</context></TS>\n');print('prepared',len(review))
