"""Source-bound Swedish rendering of the Prosody module catalogue."""
import json,re
from pathlib import Path
from ddtp_source_comparisons_446 import wrap
source=json.loads(Path(__file__).with_name('DDTP-ubuntu-source-review-528.json').read_text())[0]
assert source['source_sha256']=='21659b9d9b96b23100ccc371f775783fb2bceaf4b217fde9fb7022f79895a983'
blocks=re.split(r'\n   - ',source['original_long'])
names=[ ' '.join(b.split()).split(':',1)[0].replace('/ ','/') for b in blocks[1:] ]
descriptions="""XEP-0133: redigering av spärrlistan för tjänsteadministration
Gränssnitt för ad hoc-kommandon till dynamisk OAuth2
Tillhandahåller ett grundläggande webbgränssnitt för administration
Olika sätt att blockera skräppost
Gör användarnas mikrobloggar tillgängliga via HTTP
Autentisering med klientcertifikat av PKI-typ
Cyrus SASL
Autentisering med dovecot
Autentisering baserad på HA1
Ett annat sätt att använda LDAP-autentisering
Autentisering med SASL-mekanismen OAUTHBEARER
Autentiseringsmodul för SQL-databaser
XEP-0191: blockeringskommando
Blockera meddelanden från JID:er som inte finns i kontaktlistan
Cacha Bits of Binary i MUC-tjänster
Sänd ett meddelande till alla inloggade användare, likt mod_announce
Begränsning av c2s-anslutningar
XEP-0280: ad hoc-kommando för Message Carbons
XEP-0280: stöd för kopior av meddelanden enligt version 0 av Message Carbons
XEP-0257: hantering av klientcertifikat för SASL EXTERNAL
XEP-0357: pushaviseringar
XEP-0352: indikering av klienttillstånd
Standardbokmärken för användare
XEP-0355: delegering av namnrymder
Blockera, avvisa, kasta, vidarebefordra, kopiera och omdirigera stanzor
Insticksmodul för detaljerad spärrlistning av fjärrvärdar
Tillhandahåll vanliga JavaScript-bibliotek
Webbgränssnitt till lagrade chattrumsloggar
Tillhandahåll avatarer från lokala användare som publicerat dem via PEP, XEP-0084
OAuth2/OpenID Connect (OIDC), auktoriseringsserver ovanpå Prosodys interna autentiseringsbakände
XEP-0363: ladda upp filer via HTTP åt klienter till en extern webbserver
Autentiserat HTTP-API för att skapa inbjudningar
Skapa en användarvänlig webbsida för inbjudningar
Registrera konton via webben med inbjudningstoken
Lagra vem som skapade en inbjudan som användes för att skapa användarens konto
XEP-0279: kontroll av serverns IP-adress
Lagra tidsstämpeln för användarens inloggning
Registrera tidsstämplar för olika händelser
LDAP-bibliotek
Lista användare som inte använt sina konton under en angiven tidsperiod
Logga misslyckade autentiseringsförsök med deras IP-adress
XEP-0313: ad hoc-kommando för hantering av meddelandearkiv
Beräkna antalet dagliga, veckovisa och månatliga aktiva användare (DAU, WAU, MAU)
Migrera från mod_http_upload till mod_http_file_share
XEP-0502: indikator för MUC-aktivitet
Cacha medier (OOB, SIMS) i en MUC för att skydda integriteten
Skicka inbjudningar till användare efter omstart av servern
Styr högsta frekvens för händelser i ett MUC-rum
XEP-0463: versionering av MUC-tillhörigheter
XEP-0425: meddelandemoderering
Skicka aviseringar till MUC-medlemmar som inte är närvarande
Lägg till ett rumsalternativ för att dölja avatarer för andra än medlemmar
Lägg till ett rumsalternativ för att dölja inbäddade medier och visa länkar i stället
Kräv att MUC-deltagares smeknamn följer ett visst mönster
Rumsbegränsningar baserade på reguljära uttryck
Prenumerera på en spärrlista i realtid via pubsub
Implementerar https://search.jabber.network/docs/api#xmpp
Serverimplementation av Dovecots autentiseringsprotokoll. Låter dig exempelvis autentisera Postfix mot din Prosody-installation
Implementation av PROXY-protokoll version 1 och 2
Tillåt federation (s2s) med Tor-dolda tjänster
Tillämpa lösenordspolicy för Prosody
Låt användare återställa lösenord via en webbsida
Omdirigera långa meddelanden till inbyggd pastebin
Reagera när server-till-server-anslutningar stängs
Skicka meddelanden via ett enkelt HTTP-API
XEP-0016: integritetslistor
Hämta privata XML-data via ad hoc-kommando
XEP-0356: ge en entitet eller komponent privilegierad åtkomst
Ange processnamnet till ’prosody’
Hämta Atom- och RSS-flöden och skicka dem till pubsub-prenumeranter
Ta emot Forgejo-webbändpunktsanrop och publicera dem till en lokal pubsub-komponent
Låt MQTT-klienter publicera till pubsub-noder
Exponera serverinformation via Pub/Sub
Prenumerera programmatiskt på uppdateringar från en pubsub-nod
Låt användare hantera prenumerationer på pubsub-noder med enkla chattmeddelanden
Hantera listan över kompatibla klientprogram
Tokenbaserad servlet för JSON-registrering och verifiering
XEP-077: omdirigering vid IBR-registrering
Webbgränssnitt för registrering av användarkonton
Läs automatiskt om modulerna när konfigurationen läses om
Vidarebefordra skräppost- och missbruksrapporter till ett eller flera JID:er
RESTful API för att skicka och ta emot stanzor via Prosody
Stäng inaktiva server-till-server-anslutningar
Stäng s2s-anslutningar när anslutningen brutits eller fjärrservern inte svarar
XEP-0388: utbyggbar SASL-profil och XEP-0484: effektivare snabbautentisering med token
RFC-7628: SASL-mekanismen OAUTHBEARER
XEP-0474: skydd mot nedgraderingar av SASL SCRAM
XEP-0258: säkerhetsetiketter i XMPP
Insticksprogram för serverstatus
Grundläggande implementation av XEP-0377: rapportering av skräppost
LDAP-lagring (skrivskyddad) för kontaktlistor och vCards
Lägg till en supportkontakt vid nya registreringar
Håll reda på vilka chattrum som har anslutits till
XEP-0215: implementation av tidsbegränsade TURN-uppgifter
Implementerar en Unified Push Provider som använder XMPP för att kommunicera med en Push Distributor
XEP-0055: Jabber-sökning
Hantera inkommande XEP-0377-rapporter om skräppost
Visa din onlinestatus på webbsidor""".splitlines()
assert len(names)==len(descriptions)==98
header=wrap('Det här paketet innehåller tillägg till XMPP-servern Prosody. Det är ett urval ur det gemenskapsdrivna arkivet på http://hg.prosody.im/prosody-modules/')
lines=['  - '+(name.replace('/', '/\n    ') if len(name)>70 else name)+': '+desc for name,desc in zip(names,descriptions)]
import textwrap
lines=[textwrap.fill(line,79,initial_indent='',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False) for line in lines]
REVIEW={'prosody-modules':('Urval av gemenskapsmoduler för Prosody',header+'\n .\n'+wrap('Moduler som ingår:')+'\n'+'\n'.join(lines))}
