"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'python3-axolotl-curve25519':('Python 3-omslag för curve25519-biblioteket med ed25519-signaturer',
 wrap('Det här omslaget är avsett för python3-axolotl. För närvarande ingår bara följande funktioner:')+'\n'+bullets(['generatePrivateKey','generatePublicKey','calculateAgreement','calculateSignature','verifySignature'])),
 'bmaptool':('Verktyg för att skriva avbildningsfiler till blockenheter med blockkartan',
 wrap('bmaptool är ett allmänt verktyg för att skapa en blockkarta (bmap) för en fil och kopiera filer med hjälp av blockkartan. Tanken är att stora filer som innehåller oanvända block, exempelvis råa systemavbildningar, kan kopieras eller skrivas till enheten mycket snabbare med bmaptool än med traditionella verktyg som ”dd” eller ”cp”.')),
 'dsda-doom':('Doom-variant med fokus på demoinspelning och speedrunning',
 wrap('Det här är en avknoppning av prboom+ med många nya funktioner, bland annat:')+P+bullets(['Stöd för Heretic, Hexen, MBF21 och Doom-in-Hexen','Konsol och skript i spelet','Fullständigt stöd för handkontroller','Palettbaserat ljusläge för opengl','Felsökningsfunktioner för testning','Strikt läge för speedrunning','Flera användbarhetsförbättringar','Avancerade verktyg för TAS-spelande','Tillbakaspolning'],'*')+P+wrap('DSDA-Doom kräver speldata för att köras. Fria speldata finns i paketet freedoom. Kommersiella speldata kan paketeras med game-data-packager. DSDA-Doom stöder alla varianter av Doom, inklusive The Ultimate Doom, Doom 2 och Final Doom samt Chex(R) Quest, HacX, Freedoom: Phase 1 och Phase 2 och FreeDM.')+P+wrap('Dessutom stöder DSDA-Doom Heretic och Hexen.')),
 'fonts-tlwg-norasi-ttf':('Thailändskt TrueType-typsnitt Norasi',
 wrap('Det här paketet tillhandahåller det thailändska typsnittet Norasi, med kodnamnet ”NF3”, från National Font Project i TrueType-format.')+P+wrap('Typsnittet har Times-kompatibla thailändska glyfer med en rik uppsättning latinska glyfer för sättning av böcker. Det skapades ursprungligen för projektet Omega (en Unicode-baserad TeX-kärna).')),
 'libayatana-ido3-dev':('Komponenter och andra objekt för Ayatana Indicators – utvecklingsfiler',
 wrap('Delat bibliotek som tillhandahåller extra GTK-menyposter för visning i systemets Ayatana Indicators.')+P+wrap('Det här paketet innehåller filer som behövs för att bygga GTK+ 3-program med stöd för Ayatana Indicators.')),
 'libayatana-indicator3-dev':('Panelindikatorprogram – utvecklingsfiler för biblioteket (GTK-3+)',
 wrap('Biblioteket Ayatana Indicators innehåller information för att bygga indikatorer till indikatorprogrammen på moderna skrivbord.')+P+wrap('Det här paketet innehåller filer som behövs för att bygga GTK-3+-program med stöd för Ayatana Indicator.')),
 'libcrypt-smbhash-perl':('Generera LM-/NT-hashvärden för ett lösenord åt Samba',
 wrap('Crypt::SmbHash tillhandahåller funktioner för att generera LM-/NT-hashvärden som används i Sambas ”smbpasswd”-fil.')+P+wrap('Modulen är en direkt portering av kod från Samba och är helt skriven i Perl. Den är därför långsammare än en C-implementation men lätt att portera och installera.')),
 'libdatetime-event-ical-perl':('Perl-tillägg till DateTime för beräkning av RFC2445-återkomster',
 wrap('DateTime::Event::ICal är en Perl-modul som tillhandahåller hjälpmetoder för att enkelt skapa DateTime::Set-objekt för återkomster enligt RFC2445, exempelvis ”sista fredagen i mars”.')),
}
