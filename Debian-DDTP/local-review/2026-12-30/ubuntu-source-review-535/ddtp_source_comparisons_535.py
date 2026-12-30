"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap,bullets
P='\n .\n'
REVIEW={
'emacs-libvterm':('Fullfjädrad terminalemulator i GNU Emacs baserad på libvterm, modul',
 wrap('Emacs-libvterm (vterm) är en fullfjädrad terminalemulator i GNU Emacs som bygger på libvterm, ett C-bibliotek. Tack vare kompilerad kod i stället för elisp är emacs-libvterm fullfjädrat, snabbt och kan hantera stora utmatningar utan problem.')+P+
 wrap('Det här paketet innehåller den laddningsbara modulen.')),
'erlang-ftp':('Erlang/OTP FTP-klient',
 wrap('Programmet ftp implementerar en klient för filöverföring enligt en delmängd av File Transfer Protocol (FTP).')),
'erlang-tftp':('Erlang/OTP TFTP-klient och -server',
 wrap('Programmet tftp implementerar en klient och en server för filöverföring enligt Trivial File Transfer Protocol (TFTP).')),
'gnome-decoder':('QR-kodsläsare och -generator för GNOME Desktop',
 wrap('Decoder är en GTK4-baserad läsare och generator för QR-koder med följande funktioner:')+'\n'+
 bullets(['Enkelt gränssnitt för att skapa QR-koder för både Wi-Fi-inloggningsuppgifter och valfri text','Avkodning av QR-koder med en kamera eller lokal fil','Anpassningsbart gränssnitt som passar mobila enheter'])+P+
 wrap('Decoder är ett program i GNOME Circle.')),
'google-compute-engine-oslogin':('OS Login för Google Compute Engine',
 wrap('Innehåller bibliotek, program och konfigurationer för att använda OS Login på virtuella maskiner i Google Compute Engine.')),
'ifmetric':('Ställ in routningsmetriker för ett nätverksgränssnitt',
 wrap('ifmetric är ett Linux-verktyg för att på en gång ställa in metrikerna för alla IPv4-rutter som hör till ett visst nätverksgränssnitt. Detta kan användas för att ändra prioriteten för routning av IPv4-trafik över gränssnittet. Lägre metrikvärden motsvarar högre prioritet.')),
'ktls-utils':('Stöd för TLS-handskakningar för NFS och andra TLS-användare i kärnan',
 wrap('TLS-användare i kärnan behöver en mekanism för att utföra TLS-handskakningar på en ansluten sockel för att förhandla om TLS-sessionsparametrar som sedan kan ställas in i kärnans TLS-motor för postprotokollet.')+P+
 wrap('Det här programpaketet tillhandahåller en användaragent för TLS-handskakningar som lyssnar efter kärnans begäranden och sedan skapar en sockel i användarrymden där handskakningarna kan utföras. De förhandlade sessionsparametrarna skickas tillbaka till kärnan via standardalternativen för kTLS-socklar.')),
'libb-keywords-perl':('Listor över interna Perl-nyckelord',
 wrap('Perl-modulen B::Keywords tillhandahåller listor över programspråket Perls interna nyckelord. Den kan användas som komplement till B-modulen av program som tolkar och analyserar Perl-kod.')),
}
