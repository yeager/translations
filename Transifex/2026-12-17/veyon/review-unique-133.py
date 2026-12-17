import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;rows=json.loads((P/'veyon-5_0-unique-review.json').read_text())
translations={
106:'Lösenord',
107:'En eller flera användare är inloggade på distans',
108:'Det gick inte att hitta en grupp med namnet ”%1”. Kontrollera gruppnamnet eller parametern för LDAP-trädet för grupper.',
109:'Sökningen efter %1 %2 lyckades:\n\n%3',
110:'Attribut för användarens inloggningsnamn',
111:'Ta bort nyckel',
112:'LDAP-testet %1 misslyckades',
113:'1) Skapa ett nyckelpar på huvuddatorn.',
114:'En eller flera användare är inloggade lokalt',
115:'Använd den globala LDAP-konfigurationssidan för att konfigurera hur platser och datorer ska hämtas från LDAP-katalogtjänsten.',
116:'Autentisering vid inloggning',
117:'är redan ansluten',
118:'Sökningen efter värdnamnet misslyckades',
119:'Sökningen efter %1 lyckades och %2 poster hittades.',
120:'LDAP-katalog',
121:'är inloggad lokalt',
122:'Gruppen hittades inte',
123:'Ett autentiseringsnyckelpar består av två sammankopplade kryptografiska nycklar: en privat och en offentlig.\nDen privata nyckeln ger användare på huvuddatorn åtkomst till klientdatorer.\nDet är viktigt att endast behöriga användare har läsbehörighet till filen med den privata nyckeln.\nDen offentliga nyckeln används på klientdatorer för att autentisera inkommande anslutningsbegäranden.',
124:'CSV-filer kan importeras via kommandoradsgränssnittet. Mer information finns i <a href="https://docs.veyon.io/en/latest/admin/cli.html#network-object-directory">onlinedokumentationen</a>.',
125:'Inloggning',
126:'Inloggningen misslyckades med det angivna användarnamnet och lösenordet. Försök igen!',
127:'Datorn som nås',
128:'Sessionen på måldatorn visar en inloggningsskärm',
129:'datorernas MAC-adresser',
130:'Ange namnet på den användargrupp eller roll som autentiseringsnyckelparet ska skapas för:',
131:'Inloggningen misslyckades med det angivna lösenordet. Försök igen!',
132:'tillhör en eller flera av samma grupper som användaren på måldatorn',
133:'Välj en eller flera filer att överföra',
134:'datorns grupper',
135:'Välj en användargrupp som ska få åtkomst till nyckeln ”%1”: ',
136:'Testet av LDAP-filtret misslyckades',
137:'Det gick inte att ta emot filen ”%1” eftersom den redan finns.',
138:'Sök användare och datorer',
139:'Alla kataloger',
140:'platsposter',
}
# Trim intentional UI trailing spacing; preserve source-required text only.
translations[135]=translations[135].rstrip()
assert set(translations)==set(range(106,141));review=[]
for i,t in translations.items():
 x=rows[i-1];review.append({**x,'target':{'other':t},'row_by_row_reviewed':True,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell granskning av betydelse, svensk UI-terminologi, platshållare och källkontext.'})
(P/'review-batch-133.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-133-strings.txt').write_text('\n'.join(x['target']['other'] for x in review)+'\n');(P/'lint-133.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon 5.0 unique rows 106-140</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target']['other'])+'</translation></message>\n' for x in review)+'</context></TS>\n');print('prepared',len(review))
