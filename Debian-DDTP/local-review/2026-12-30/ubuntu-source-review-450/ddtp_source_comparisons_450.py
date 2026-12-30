"""Locally compared puzzle collection, package proxy and streaming descriptions."""
import re
from ddtp_source_comparisons_446 import wrap,paras,bullets

PUZZLES=[
 ('Black Box','hitta kulor'),('Bridges','placera broar'),('Cube','rulla en kub'),
 ('Dominosa','lägg dominobrickor'),('Fifteen','skjut block'),('Filling','lägg polyominoer'),
 ('Flip','vänd brickor'),('Flood','fyll områden'),('Galaxies','symmetriska polyominoer'),
 ('Guess','gissa kombinationer'),('Inertia','samla ädelstenar'),('Keen','aritmetisk latinsk kvadrat'),
 ('Light Up','placera lampor'),('Loopy','rita slingor'),('Magnets','placera magneter'),
 ('Map','färglägg kartor'),('Mines','hitta minor'),('Mosaic','fyll rutnät'),
 ('Net','lägg nätverkspussel'),('Netslide','skjut nätverksbrickor på en torus'),
 ('Palisade','dela upp rutnät'),('Pattern','mönster'),('Pearl','rita slingor'),
 ('Pegs','pinnsolitär'),('Range','synligt avstånd'),('Rectangles','rektanglar'),
 ('Same Game','rensa block'),('Signpost','förbind rutor'),('Singles','ta bort tal'),
 ('Sixteen','skjut block på en torus'),('Slant','rita labyrinter'),('Solo','placera tal'),
 ('Tents','placera tält'),('Towers','latinsk kvadrat med torn'),('Tracks','hitta järnvägsspår'),
 ('Twiddle','rotera skjutbara block'),('Undead','placera monster'),('Unequal','latinsk kvadrat'),
 ('Unruly','svartvitt rutnät'),('Untangle','rita plana grafer')]
REVIEW={
 'sgt-puzzles':('Simon Tathams portabla pusselsamling – spel för 1 spelare',
  wrap('Simon Tathams portabla pusselsamling innehåller ett antal populära pusselspel för en spelare. Den består för närvarande av följande spel:')+
  '\n .\n'+bullets([name+', '+desc for name,desc in PUZZLES],'*')),
 'libnginx-mod-rtmp':('RTMP-stöd för Nginx',
  paras('Nginx-modulen för RTMP är en komplett lösning för strömning som körs i nginx.',
        'Den tillhandahåller följande funktioner:')+'\n'+bullets([
   'Direktströmning med RTMP, HLS och MPEG-DASH',
   'RTMP-video på begäran från lokala källor eller HTTP-källor',
   'Vidarebefordran av strömmar med push- eller pull-modell',
   'Integrerad inspelning av strömmar',
   'Med mera'])),
 'auto-apt-proxy':('Automatisk identifiering av vanliga APT-proxyinställningar',
  wrap('auto-apt-proxy installerar sig som automatisk identifierare av APT-proxyer och upptäcker vanliga konfigurationer genom att kontrollera vissa värdar i det lokala nätverket efter välkända APT-proxyer som apt-cacher-ng.')+
  '\n .\n'+wrap('Paketet är särskilt användbart i utvecklingsmiljöer och gör rätt åtminstone i följande fall:')+'\n .\n'+bullets([
   'Byggchrootmiljöer med en proxy på värdsystemet.',
   'Docker/lxc-behållare med en proxy på värdsystemet.',
   'Virtuella maskiner med NAT-nätverk och en proxy på värdsystemet.',
   'Andra system med en proxy på standardgatewayen.',
   'System där värdnamnet `apt-proxy` kan lösas till en giltig IP-adress och en proxy som stöds hittas på den adressen.'],'*')+
  '\n .\n'+wrap('Följande APT-proxyservrar stöds och identifieras automatiskt:')+'\n'+bullets([
   'apt-cacher-ng','approx','apt-cacher','squid-deb-proxy',
   'Alla proxyer som annonseras av en _apt_proxy._tcp SRV-post i din domän',
   'Alla proxyer som annonseras av en _apt_proxy._tcp SRV-post i mDNS (kräver att avahi-tools är installerat och att avahi-daemon är installerad och körs)'],'*')+
  '\n .\n'+wrap('Paketet har ett minimalt antal beroenden för att påverka systemen där det installeras så lite som möjligt. Om varken iproute2 eller busybox är installerat är funktionaliteten dock kraftigt begränsad.')),
}
