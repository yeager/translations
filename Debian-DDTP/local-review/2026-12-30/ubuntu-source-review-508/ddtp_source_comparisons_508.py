"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
import json
from pathlib import Path
P='\n .\n'
def font_names():
 rows=json.loads(Path('DDTP-review-workbench-ubuntu-current-signed.json').read_text())
 source=next(r['original_long'] for r in rows if r['package']=='fonts-aenigma')
 return 'Typsnitt som ingår i paketet:'+source[source.index(P):]
REVIEW={
 'fonts-aenigma':('465 fria TrueType-typsnitt av Brian Kent',font_names()),
 'kweather':('Väderprogram för Plasma',
 wrap('Ett väderprogram för Plasma med ett gränssnitt som anpassar sig till olika enheter. Det har statiska och dynamiska eller animerade vyer för att visa dagliga eller timvisa prognoser och annan information.')),
 'libax25':('AX.25-bibliotek för radioamatörprogram',
 wrap('Det här biblioteket är avsett för radioamatörprogram som använder AX.25-protokollet. Det innehåller bland annat rutiner för att tolka AX.25-adresser och vanliga konfigurationsfiler för AX.25-program.')),
 'libccd2':('Bibliotek för kollisionsdetektering mellan konvexa former – delat bibliotek',
 wrap('libccd implementerar en variant av Gilbert-Johnson-Keerthi-algoritmen (GJK) och Expanding Polytope Algorithm (EPA). Det implementerar också Minkowski Portal Refinement-algoritmen (MPR), även kallad XenoCollide, som publicerats i Game Programming Gems 7. libccd är ett av mycket få bibliotek med öppen källkod som innehåller MPR-algoritmen för 3-D-rymden. Det finns dock ett bibliotek som heter mpr2d, implementerat i språket D, som fungerar i 2-D-rymden.')+P+wrap('Det här paketet innehåller det delade biblioteket.')),
 'libnet-oauth2-authorizationserver-perl':('Implementation av en OAuth2-auktoriseringsserver',
 wrap('Net::OAuth2::AuthorizationServer är ingången till de olika OAuth2-anslagsflödena som dokumenteras på https://tools.ietf.org/html/rfc6749. Varje modul implementerar ett specifikt anslagsflöde och är utformad för att fungera direkt med minimalt behov av detaljer och arbete.')),
 'libunicode-map8-perl':('Modul för att avbilda 8-bitars teckenuppsättningar till Unicode',
 wrap('Unicode::Map8 är en Perl-modul som implementerar effektiva avbildningstabeller för konvertering mellan 8-bitars teckenuppsättningar och 16-bitars Unicode. Det finns omkring 170 avbildningstabeller mellan olika teckenuppsättningar, baserade på leverantörernas avbildningstabeller från Unicode, Inc. och kodtabeller i RFC1345.')),
 'libxine2-misc-plugins':('Insticksmoduler för indata, ljudutdata och efterbearbetning för libxine2',
 wrap('Det här paketet innehåller insticksmoduler för xines motor för video- och medieuppspelning. De används för indata, ljudutdata och efterbearbetning.')+P+wrap('Du vill troligen installera det här paketet. Det innehåller olika insticksmoduler som du normalt skulle förvänta dig att hitta i en xine-installation.')),
}
