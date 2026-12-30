"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
'plasma-dialer':('Telefonuppringare för Plasma Mobile',
 wrap('Det här programmet syftar till att möjliggöra röstsamtal i en Plasma Mobile-miljö.')+P+wrap('Det bygger på Qt:s grafiska bibliotek och använder vissa delar av KDE Frameworks. Det är beroende av ModemManager för att kommunicera med radioenheten och av Callaudio för att hantera ljudprofiler under röstsamtal.')),
'python3-hatchling':('Byggbakände för Python-paket som används av Hatch',
 wrap('Det här är den utbyggbara, standardenliga byggbakände som används av Hatch.')+P+wrap('Den kan behövas för att bygga en Python-modul från källkod.')),
'python3-libtmux':('Python-skriptbibliotek och ORM för tmux (python3)',
 wrap('libtmux är verktyget bakom tmuxp, en arbetsytehanterare för tmux i Python.')+P+wrap('Det bygger vidare på tmux mål och format för att skapa en objektmappning som gör det möjligt att gå igenom, undersöka och interagera med aktiva tmux-sessioner.')+P+wrap('Det här är Python 3-paketet')),
'python3-pyds9':('Kommunikation med bildvisningsprogrammet ds9 från Python',
 wrap('Meddelandesystemet XPA ger sömlös kommunikation mellan många slags Unix-program, däribland Tcl/Tk-program som ds9. Modulen pyds9 använder ett Python-gränssnitt till XPA för att kommunicera med ds9. Den stöder kommunikation med alla ds9:s XPA-åtkomstpunkter.')),
'python3-pyroute2':('Netlink-bibliotek för Python 3, komplett paket',
 wrap('Pyroute2 är ett bibliotek för netlink och konfiguration av Linux-nätverk, skrivet helt i Python. Det kräver bara Pythons standardbibliotek och inga tredjepartsbibliotek. Det kan ändras senare, men beroendeträdet kommer att förbli så enkelt som möjligt.')+P+wrap('Det här paketet beror på alla paket som utgör Pyroute 2. Installera det om du vill ha hela distributionen av Pyroute 2.')),
'python3-spython':('Python-verktyg för kommandoraden för Singularity',
 wrap('Singularity Python (spython) är Python-API:et för arbete med programvarucontainrar i Singularity.')+P+wrap('Biblioteket stöder inte Singularity 2.x! Det fungerar inte med den versionen och den stöds inte längre.')),
}
