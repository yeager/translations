"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'nghttp2-proxy':('Omvänd proxy som implementerar HTTP/2-protokollet',
 wrap('Det här är en fristående server som implementerar HTTP/2-protokollet med återgång till HTTP/1.1 för klienter som inte stöder det. Den kan användas som gränssnittsserver framför webbservrar som inte stöder HTTP/2.')),
'oinkmaster':('Hanterare för Snort-regler',
 wrap('Ett enkelt skript för att hantera och uppdatera Snort-regler med möjlighet att inaktivera, ändra och aktivera specifika regler efter en uppdatering. Oinkmaster berättar exakt vad som har ändrats sedan din senaste uppdatering, vilket ger dig god kontroll över reglerna. Det kan också användas för att hantera uppdateringar från både den officiella leverantören (www.snort.org) och andra regeluppsättningar (www.emergingthreats.net)')),
'php-cas':('Klientbibliotek för Central Authentication Service i PHP',
 wrap('phpCAS är ett autentiseringsbibliotek som gör att PHP-program enkelt kan autentisera användare via en Central Authentication Service-server (CAS).')+P+
 wrap('Se phpCAS webbplats för mer information:')+P+wrap('https://wiki.jasig.org/display/CASC/phpCAS')),
'php-text-template':('Enkel mallmotor',
 wrap('Text_Template är en enkel mallmotor för PHP som används av PHPUnit. PHPUnit är en svit för enhetstestning av PHP, utformad efter testramverket xUnit som skapades av Kent Beck och Erich Gamma.')),
'python3-aioquic':('Python-implementation av QUIC och HTTP/3',
 wrap('Bibliotek för nätverksprotokollet QUIC i Python. Det har en minimal implementation av TLS 1.3, en QUIC-stack och en HTTP/3-stack.')+P+
 wrap('QUIC standardiserades i `RFC 9000`_ och HTTP/3 i `RFC 9114`_. ``aioquic`` testas regelbundet för samverkan med andra `QUIC implementations`_.')+P+
 wrap('Funktioner')+'\n --------\n'+bullets([
 'QUIC-stack som följer `RFC 9000`_','HTTP/3-stack som följer `RFC 9114`_','Minimal TLS 1.3-implementation som följer `RFC 8446`_','Stöd för IPv4 och IPv6','Anslutningsmigrering och NAT-omkoppling','Loggning av TLS-trafikhemligheter','Loggning av QUIC-händelser i QLOG-format','Stöd för HTTP/3-server push'])),
'python3-annexremote':('Abstraktion för implementationer av särskilda fjärrlagringar i git-annex',
 wrap('Hjälpmodul för att utveckla särskilda fjärrlagringar för git-annex. AnnexRemote hanterar alla protokollaspekter åt dig, så att du kan koncentrera dig på själva fjärrlagringen. Det implementerar hela protokollet för externa särskilda fjärrlagringar och uppfyller alla specifikationer för blanktecken och meddelandenas ordningsföljd. Detta säkerställs av en omfattande testsvit.')),
'python3-libcomps':('Python-bindningar för biblioteket libcomps (Python 3)',
 wrap('Libcomps är ett bibliotek för strukturerad bearbetning av innehåll i comps XML-filer. Det stöder läsning och skrivning av XML-filer och ändringar av strukturen.')+P+
 wrap('Det här paketet installerar biblioteket libcomps för Python 3.')),
}
