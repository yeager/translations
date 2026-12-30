"""Locally compared descriptions in Popcon order."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'elpa-fountain-mode': ('Emacs-huvudläge för manus i Fountain-markering',
  wrap('Fountain Mode är en manusmiljö för Fountain v1.1 i GNU Emacs. Mer information om Fountain-manus med klartextmarkering finns på https://fountain.io. Fountain-manus används också för att skriva serietidningar och grafiska romaner.')+
  P+wrap('Funktioner:')+N+bullets([
   'Konfigurerbar layout för filmmanus, scenmanus eller eget format',
   'Automatisk komplettering med TAB, till exempel för att skriva ett rollnamn med ENBART STORA BOKSTÄVER',
   'Automatisk fortsättning av en rollfigurs repliker och handlingar',
   'Sidnumrering på lägesraden längst ned på skärmen',
   'Navigering efter avsnitt, scen, rollnamn eller sida',
   'Växla synlighet för avsnitt, scener och anteckningar, även kallat ”vikning”',
   'Fokusera på ett mål genom att dölja text som saknar relevans för målet',
   'Valfri visning av scennummer i marginalen',
   'Automatisk infogning av sidbrytningar där det är lämpligt',
   'Syntaxfärgning av element på tre nivåer','Formaterad text i fetstil, kursiv och understruken',
   'Automatisk infogning av metadata på titelsidan',
   'Innehållsförteckning och disposition för avsnitt, scener och anteckningar, vanligen i en sidopanel',
   'Ett tema för ostört skrivande med förväntade marginaler och antal ord per rad samt ett något mörkare Courier-teckensnitt'],'*')+
  P+wrap('Stöder:')+N+bullets([
   'Integration med ett verktyg för att exportera manus till andra manusformat, PDF, HTML med mera',
   'Inkludering av externa filer','Emacs arbetsflödesoptimeringar, både ökända och berömda'],'*')),
 'kiwix-tools': ('Samling kommandoradsverktyg för Kiwix',
  wrap('kiwix-tools är en samling kommandoradsverktyg för att arbeta med och hantera ZIM-filer. Den omfattar:')+N+bullets([
   'kiwix-serve är en fristående HTTP-server som tillhandahåller ZIM-filer över nätverket',
   'kiwix-manage hanterar innehållet i Kiwix-biblioteket, en XML-fil med en lista över tillgängliga ZIM-filer',
   'kiwix-search söker efter artiklar i en ZIM-fil med fulltextsökning'],'*')),
 'python3-xmlsec': ('Python-bindningar för XML Security Library',
  wrap('XML Security Library (xmlsec) är ett C-bibliotek som implementerar följande XML-standarder:')+
  P+bullets(['XML Signature','XML Encryption'],'*')),
 'xdot': ('Interaktiv visare för Graphviz dot-filer',
  wrap('xdot är en interaktiv visare för grafer skrivna i Graphviz-språket dot. Internt använder det Graphviz-formatet xdot som mellanformat samt PyGTK och Cairo för rendering. xdot kan köras som ett fristående kommandoradsprogram eller som ett bibliotek inbäddat i ett Python 3-program.')+
  P+wrap('Funktioner:')+N+bullets([
   'Det använder inga punktbilder och är därför snabbt och minnessnålt',
   'Godtycklig zoomning','Navigering med tangentbord och mus',
   'Stöd för händelser på noder med URL:er','Animerade hopp mellan noder',
   'Markerar noden eller kanten under muspekaren'],'*')),
 'dupload': ('Verktyg för uppladdning av Debian-paket',
  wrap('dupload laddar automatiskt upp Debian-paket till en fjärrvärd med en Debian-uppladdningskö. Alla uppladdningar loggas i en särskild .upload-fil. Standardvärden kan konfigureras tillsammans med:')+N+bullets([
   'Uppladdningsmetod','Kö- och inkommande kataloger','Fillägen',
   'Nyckelringar för tillåtna signaturer',
   'Lista över distributioner i .changes som tillåts eller blockeras för uppladdning',
   'Om aviseringsbrev ska skickas eller om fjärrvärden ska sköta det',
   'Ytterligare utökning med krokar före och efter uppladdning'],'*')+
  P+wrap('Följande krokar är förkonfigurerade beroende på vilken fjärrvärd som används:')+N+bullets([
   'OpenPGP-kontroller','Kontroller av uppladdningar med enbart Debian-källkod',
   'Bekräftelse av uppladdning till Debians säkerhetskö','Kontroller av pågående Debian-övergångar',
   'Avisering om tidpunkten för nästa dinstall i Debian'],'*')+
  P+wrap('Verktyget är främst avsett för personer som underhåller Debian-paket, men behöver inte användas enbart för Debian-arkivet.')),
 'fonts-ancient-scripts': ('Unicode-teckensnitt för antika skriftsystem',
  wrap('Det här är fria Unicode-teckensnitt för egeiska och andra antika skriftsystem i det större egeiska området, egyptiska hieroglyfer, sumerisk-akkadisk kilskrift och musikaliska symboler i Unicode-standarden.')+
  P+wrap('Följande teckensnitt ingår:')+P+bullets([
   'Abydos','Aegean','Aegyptus','Akkadian','Alexander','Alfios','Anaktoria','Analecta',
   'Anatolian','Asea','Assyrian','Atavyros','Avdira','Cretan','Cypro','Gardiner','Maya','Musica','Nilus','Unidings'],'*')),
}
_s,_l=REVIEW['elpa-fountain-mode']
REVIEW['elpa-fountain-mode']=(_s,_l.replace('ENBART STORA BOKSTÄVER','ALL CAPS, det vill säga enbart stora bokstäver'))
_s,_l=REVIEW['dupload']
_l=_l.replace(N+'  * Uppladdningsmetod',P+'  * Uppladdningsmetod')
_l=_l.replace(N+'  * OpenPGP-kontroller',P+'  * OpenPGP-kontroller')
REVIEW['dupload']=(_s,_l)
_s,_l=REVIEW['fonts-ancient-scripts']
REVIEW['fonts-ancient-scripts']=(_s,_l.replace('  * Asea', '  * Aroania'+N+'  * Asea'))
REVIEW['meshlab']=('System för bearbetning och redigering av triangelgeometrier',
 wrap('Det här är ett portabelt och utbyggbart system med öppen källkod för att bearbeta och redigera ostrukturerad tredimensionell triangelgeometri. Systemet är avsett att underlätta bearbetning av de ofta stora ostrukturerade modeller som uppstår vid 3D-skanning. Det erbjuder verktyg för att redigera, rensa, reparera, inspektera, rendera och konvertera sådan geometri.')+
 P+wrap('MeshLab kan läsa och skriva filer i en mängd format. Följande nätformat stöds:')+
 P+bullets([
 '3DS, även kallat 3D-Studio File Format (läsning/skrivning)',
 'ASC, ASCII-triplett av punkter (läsning)',
 'BRE, Breuckmann File Format (läsning)',
 'CTM, komprimerat OpenCTM-format (läsning/skrivning)',
 'DAE, COLLADA (läsning/skrivning)', 'DXF (skrivning)',
 'E57-punktmoln (läsning/skrivning)', 'FBX, Autodesk Interchange Format (läsning)',
 'glTF/glb, GL Transmission Format 2.0 i binär- eller ASCII-format (läsning)',
 'JSON (skrivning)', 'OBJ, Alias Wavefront Object (läsning/skrivning)',
 'OFF, Object File Format (läsning/skrivning)', 'PDB, Protein Data Bank (läsning)',
 'PLY, Stanford Polygon File Format (läsning/skrivning)', 'PTX (läsning)',
 'QOBJ, Quad Object (läsning)', 'STL (läsning/skrivning)',
 'TRI, fotogrammetriska rekonstruktioner (läsning)',
 'TXT, allmän ASCII-punktlista eller bildlistfil (läsning)',
 'U3D/IDTF (skrivning)', 'VMI, VCG Dump File Format (läsning)',
 'WRL, VRML 2.0 (läsning/skrivning)', 'X3D, X3D i XML-kodning (läsning/skrivning)',
 'X3DV, X3D i VRML-kodning (läsning)', 'XYZ-punktmoln med eller utan normaler (läsning/skrivning)',
 'apts, Expe:s punktmängd i ASCII-format (läsning)',
 'pts, Expe:s punktmängd i binärformat (läsning)'],'-')+
 P+wrap('Projektformat omfattar:')+P+bullets([
 'MLP, MeshLab Project (läsning/skrivning)', 'MLB, MeshLab Binary Project (läsning/skrivning)',
 'ALN, Align Project (läsning)', 'OUT, Bundler Output (läsning)', 'NVM, VisualSFM Output (läsning)'])+
 P+wrap('En mängd bildformat stöds också.'))
REVIEW['fonts-linex']=('Teckensnitt för utbildning och institutionellt bruk',
 wrap('Dessa teckensnitt omfattar stilar som efterliknar handskrift, antika grekiska och romerska stilar, den regionala regeringen i Extremaduras institutionella teckensnitt och några andra eleganta stilar.')+
 N+wrap('Följande teckensnitt ingår:')+N+bullets([
 'Abecedario: efterliknar små barns handskrift',
 'Elegante: elegant handskriftsliknande teckensnitt',
 'BABEL Unicode: utformat för latin, antik grekiska, hebreiska, sanskrit, runor, ogham och fornengelska',
 'Alfa-Beta: antik grekisk stil',
 'Emerita Latina: romersk stil',
 'API PHONÉTIQUE: utformat för fonetisk transkription av franska texter',
 'IPA PHONETICS: utformat för fonetisk transkription av engelska texter',
 'Ellenike: klassisk grekisk kodning',
 'Jara: institutionellt teckensnitt som används av regionen Extremadura',
 'Quercus: institutionellt teckensnitt som används av regionen Extremadura'])+
 P+wrap('Teckensnitten har utvecklats och donerats av Juan José Marcos, som licensierat dem under GPL för användning i gnuLinEx-projektet.'))
