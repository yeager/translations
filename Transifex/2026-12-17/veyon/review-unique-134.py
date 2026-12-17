import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;rows=json.loads((P/'veyon-5_0-unique-review.json').read_text())
translations={
141:'Det angivna användarnamnet eller lösenordet är fel. Ange giltiga inloggningsuppgifter eller byt till en annan autentiseringsmetod i Veyon Configurator.',
142:'Katalognamn',
143:'Autentiseringsmetod',
144:'LDAP-träd för datorgrupper',
145:'Filter för datorgrupper',
146:'har inga gemensamma grupper med användaren på måldatorn',
147:'Testet av LDAP-namngivningskontexten lyckades',
148:'Mappning av användarnamn till bind-DN:',
149:'Identifiering av datorplatser',
150:'datorplatser',
151:'Användarnamn',
152:'Välj en nyckel att ta bort!',
153:'Allmänt',
154:'datorer',
155:'Autentiseringsfel',
156:'Använd ett anpassat strömschema med inaktiverad strömknapp',
157:'Aktiverad',
158:'Testet av LDAP-filtret lyckades',
159:'2) Ange en åtkomstgrupp vars medlemmar ska ha åtkomst till andra datorer.',
160:'LDAP-testet lyckades',
161:'Veyon Master',
162:'Ett tomt eller ogiltigt värde har angetts för det här testet.',
163:'Enkel lösenordsautentisering',
164:'Grundläggande stöd för LDAP/AD i Veyon',
165:'Testet av LDAP-namngivningskontexten misslyckades',
166:'Ingen användare är inloggad på distans',
167:'Det gick inte att slå upp ett värdnamn för IP-adressen %1. Kontrollera DNS-serverns inställningar.',
168:'är inloggad på distans',
169:'Veyon-inloggning',
170:'Skriv meddelandet som ska skickas till alla markerade användare.',
171:'Använd ett modernt användargränssnitt (experimentellt)',
172:'Autentiseringstest',
173:'Kataloger för nyckelfiler',
174:'Inledning',
175:'Använd en certifikatutfärdare för TLS-anslutningar',
}
assert set(translations)==set(range(141,176));review=[]
for i,t in translations.items():
 x=rows[i-1];review.append({**x,'target':{'other':t},'row_by_row_reviewed':True,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell granskning av betydelse, svensk UI-terminologi, platshållare och källkontext.'})
(P/'review-batch-134.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-134-strings.txt').write_text('\n'.join(x['target']['other'] for x in review)+'\n');(P/'lint-134.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon 5.0 unique rows 141-175</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target']['other'])+'</translation></message>\n' for x in review)+'</context></TS>\n');print('prepared',len(review))
