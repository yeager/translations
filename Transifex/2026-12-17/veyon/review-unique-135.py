import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;rows=json.loads((P/'veyon-5_0-unique-review.json').read_text())
translations={
176:'Det gick inte att hitta en användare med namnet ”%1”. Kontrollera användarnamnet eller parametern för LDAP-trädet för användare.',
177:'LDAP-träd för grupper',
178:'LDAP-bas-DN-testet lyckades',
179:'Tillgängliga autentiseringsnycklar',
180:'Attribut för datorns MAC-adress',
181:'Namn på autentiseringsnyckel',
182:'Autentiseringsfel',
183:'LDAP-bas-DN-testet misslyckades',
184:'autentiseras inte med',
185:'Baskatalog för filen med den privata nyckeln',
186:'Det gick inte att öppna filen ”%1” för läsning! Kontrollera behörigheterna!',
187:'Välj en nyckel att exportera!',
188:'inte finns på',
189:'Autentisering med nyckelfil',
190:'Det gick inte att ansluta till LDAP-servern. Kontrollera serverparametrarna.\n\n%1',
191:'toolBar',
192:'Det gick inte att binda till LDAP-servern. Kontrollera serverparametrarna och inloggningsuppgifterna för bindningen.\n\n%1',
193:'Vill du verkligen ta bort autentiseringsnyckeln ”%1/%2”?',
194:'Sökningen efter LDAP-namngivningskontexten lyckades. Följande bas-DN hittades:\n%1',
195:'Filen ”%1” togs emot.',
196:'är samma som användaren på måldatorn',
197:'Skärmbilder',
198:'t.ex. %username%@DOMAIN eller cn=%username%,ou=users,dc=example,dc=org',
199:'Lägg till datorer genom att klicka med den mellersta musknappen eller på den första knappen nedan.\nDen andra knappen tar bort den markerade datorn eller den senast tillagda.',
200:'Det gick inte att söka efter några poster i %1 enligt konfigurationen. Kontrollera parametern ”%2”.\n\n%3',
201:'finns på samma plats',
202:'och',
203:'Det angivna lösenordet är fel. Ange rätt lösenord eller byt autentiseringsmetod i Veyon Configurator.',
204:'grupper som användaren tillhör',
205:'Certifikatfil för värddatorn',
206:'Användaren på måldatorn',
207:'Ange åtkomstgrupp',
208:'Attribut för platsens namn',
209:'Kataloger',
}
assert set(translations)==set(range(176,210));review=[]
for i,t in translations.items():
 x=rows[i-1];note='Källtexten är en camelCase-identifierare och behålls oförändrad eftersom källkoden använder den som QToolBar-widgetens interna namn.' if i==191 else 'Individuell granskning av betydelse, svensk UI-terminologi, platshållare och källkontext.'
 review.append({**x,'target':{'other':t},'row_by_row_reviewed':True,'review_status':'reviewed-pending-api-readback','review_basis':note})
(P/'review-batch-135.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-135-strings.txt').write_text('\n'.join(x['target']['other'] for x in review)+'\n');(P/'lint-135.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon 5.0 unique rows 176-209</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target']['other'])+'</translation></message>\n' for x in review)+'</context></TS>\n');print('prepared',len(review))
