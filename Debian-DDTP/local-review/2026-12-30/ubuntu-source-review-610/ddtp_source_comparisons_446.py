"""Locally compared Debian descriptions for batch 446."""
import textwrap

def wrap(p):return textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def paras(*p):return '\n .\n'.join(map(wrap,p))
def bullets(lines,marker='-'):
 return '\n'.join(textwrap.fill(p,79,initial_indent='  '+marker+' ',subsequent_indent='    ',
           break_long_words=False,break_on_hyphens=False) for p in lines)
REVIEW={
 'libimobiledevice-utils':('Verktyg för kommunikation med iPhone och andra Apple-enheter',
  wrap('Det här paketet innehåller olika verktyg för att kommunicera med iPhone, iPad och iPod touch, till exempel:')+'\n .\n'+bullets([
   'idevice_id: Lista anslutna enheter eller skriv ut namnet på en angiven enhet',
   'idevicebackup: Skapa eller återställ säkerhetskopior för enheter (äldre version)',
   'idevicebackup2: Skapa eller återställ säkerhetskopior för enheter med iOS 4 eller senare',
   'idevicecrashreport: Hämta kraschrapporter från en enhet',
   'idevicedate: Visa eller ställ in enhetens aktuella datum',
   'idevicedebug: Kommunicera med enhetens debugserver-tjänst',
   'idevicedebugserverproxy: Vidarebefordra en debugserver-anslutning för fjärrfelsökning',
   'idevicediagnostics: Använd enhetens diagnosgränssnitt',
   'ideviceenterrecovery: Sätt enheten i återställningsläge',
   'ideviceimagemounter: Montera diskavbilder på enheten',
   'ideviceinfo: Visa information om en ansluten enhet',
   'idevicename: Visa eller ange enhetens namn',
   'idevicenotificationproxy: Skicka eller observera aviseringar på enheten',
   'idevicepair: Hantera parkopplingar mellan värddatorn och enheter samt usbmuxd',
   'ideviceprovision: Hantera provisioneringsprofiler på enheten',
   'idevicescreenshot: Hämta en skärmbild från den anslutna enheten',
   'idevicesetlocation: Simulera enhetens position',
   'idevicesyslog: Vidarebefordra systemloggen från en ansluten enhet'])),
 'libapache-dbi-perl':('Gränssnitt mellan Apache-servern och databaser via Perls DBI',
  wrap('Apache::DBI och Apache::AuthDBI är avsedda att användas med Apache-servern och en inbäddad Perltolk som mod_perl. De stöder grundläggande autentisering och auktorisering samt beständiga databasanslutningar via Perls Database Independent Interface (DBI).')+
  '\n .\n'+wrap('AuthDBI.pm tillhandahåller autentisering och auktorisering:')+'\n'+
  '  - en valfri delad cache för lösenord för att minska databasbelastningen\n'
  '  - en konfigurerbar rensningshanterare som tar bort inaktuella poster ur cachen\n .\n'+
  wrap('DBI.pm tillhandahåller beständiga databasanslutningar:')+'\n'+
  '  - anslutningar kan upprättas när servern startar\n'
  '  - konfigurerbar återställning för att säkerställa dataintegritet\n'
  '  - konfigurerbar kontroll av anslutningarna för att undvika tidsgränsfel'),
 'libqt-color-widgets2':('Qt-komponenter för färgval',
  wrap('Det här är en färgdialog som är mer användarvänlig än standarddialogen QColorDialog samt flera andra färgrelaterade komponenter.')+
  '\n .\n'+wrap('Följande komponenter ingår:')+'\n'+bullets([
   'ColorWheel, en analog komponent för att välja färg',
   'ColorPreview, en enkel komponent som visar en färg',
   'GradientSlider, ett skjutreglage med en färggradering',
   'HueSlider, en variant av GradientSlider med en regnbågsbakgrund',
   'ColorSelector, en ColorPreview som visar en ColorDialog när den klickas',
   'ColorDialog, en dialog som använder komponenterna ovan för att ge en bättre användarupplevelse än QColorDialog',
   'ColorListWidget, en komponent för att redigera en färglista',
   'Swatch, en komponent som visar en färgpalett',
   'ColorPaletteWidget, en komponent för att använda och hantera en lista med paletter',
   'Color2DSlider, en analog komponent för att välja 2 färgkomponenter',
   'ColorLineEdit, en komponent för att redigera en sträng som representerar en färg',
   'HarmonyColorWheel, ett ColorWheel som låter dig definiera flera färger åtskilda efter nyans',
   'GradientListModel, en QAbstractListModel som listar färggraderingar (användbar för kombinationsrutor, listvyer och liknande)'])+
  '\n .\n'+wrap('Det här paketet innehåller körningsbiblioteken.')),
 'lyx':('Dokumentprocessor',
  paras('LyX är ett nästan WYSIWYG-baserat gränssnitt för LaTeX. Det gör LaTeX:s kraft och typsättningskvalitet tillgängliga för dem som är vana vid ordbehandlare. Eftersom LyX stöder LaTeX:s princip med generella märkningar går det ännu enklare och snabbare att skapa dokument av professionell kvalitet med LyX än med vanliga ordbehandlare. Det går också att använda LaTeX-kommandon i LyX, så ingen av LaTeX:s kraft går förlorad.',
        'Du kan utöka funktionerna i LyX genom att installera följande paket:')+
  '\n'+bullets([
   'chktex: kontrollera typografiska fel','gnuhtml2latex: importera HTML-dokument',
   'groff: förbättrad tabellformatering i oformaterad textexport','gnumeric: importera kalkylblad',
   'librsvg2-bin, inkscape: använd SVG-bildformatet i LyX-dokument',
   'lilypond: stöd för notblad','maxima: integrerat CAS-stöd för att beräkna uttryck',
   'mythes-*: använd OpenOffice.org/LibreOffice-ordlistan',
   'noweb, r-cran-knitr: använd litterär programmering',
   'rcs, cvs, svn, git: integrerad versionshantering',
   'texlive-xetex/luatex: använd XeTeX/LuaTeX','wv: importera MS Word-dokument',
   'xsltproc (eller saxon med openjdk-17-jre), docbook-xsl: ePub-export'],'*')),
}
