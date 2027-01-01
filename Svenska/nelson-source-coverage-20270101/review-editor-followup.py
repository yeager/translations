from pathlib import Path
import json
p=Path(__file__).parent
m=json.loads((p/'methods.json').read_text())
o=json.loads((p/'reviewed-overrides.json').read_text())
rows="""  Breakpoint on line %s has conditional expression %s.|  Brytpunkten på rad %s har villkorsuttrycket %s.
&Command Window only|Endast &kommandofönstret
&Notebook|&Anteckningsbok
--dap-port requires --notebook-kernel.|--dap-port kräver --notebook-kernel.
A Notebook mixes formatted text, Nelson code and its output in one document. Press a cell’s ▶ button or Run all; the workspace is shared between cells.|En anteckningsbok samlar formaterad text, Nelson-kod och dess utdata i ett dokument. Tryck på ▶-knappen i en cell eller på Kör alla. Cellerna delar på arbetsytan.
Breakpoint expression '%s' resulted in an error. The error was %s|Brytpunktsuttrycket ”%s” gav ett fel. Felet var %s
Breakpoint for %s is on line %s.|Brytpunkten för %s finns på rad %s.
Breakpoint on line %1|Brytpunkt på rad %1
Breakpoint on line %1 (disabled)|Brytpunkt på rad %1 (inaktiverad)
Call Stack|Anropsstack
Cannot locate function for breakpoint at line |Det går inte att hitta funktionen för brytpunkten på rad 
Cannot set breakpoint inside multiline comment block|Det går inte att sätta en brytpunkt i ett flerradigt kommentarsblock
Cannot set breakpoint: no executable statement found.|Det går inte att sätta en brytpunkt. Inget körbart påstående hittades.
Caught-error breakpoint was hit in %s at line %d. The error was:|En brytpunkt för hanterade fel nåddes i %s på rad %d. Felet var:
Clear Breakpoint|Rensa brytpunkt
Clear Workspace|Rensa arbetsytan
Click to set or clear a breakpoint|Klicka för att sätta eller rensa en brytpunkt
Command Window|Kommandofönster
Command Window only layout|Layout med enbart kommandofönstret
Command window font size:|Teckenstorlek i kommandofönstret:
Copy to Command Window|Kopiera till kommandofönstret
Disable Breakpoint|Inaktivera brytpunkt
Dock the editor into the Nelson desktop|Docka redigeraren i Nelsons skrivbord
Editor|Redigerare
Editor font size:|Redigerarens teckenstorlek:
Editor font:|Redigerarens teckensnitt:
Editor settings apply to newly opened editor windows.|Redigerarens inställningar gäller för nyöppnade redigerarfönster.
Enable Breakpoint|Aktivera brytpunkt
Font size of the command window (overrides the application font size).|Teckenstorlek i kommandofönstret (åsidosätter programmets teckenstorlek).
Font used by the command window and the variables editor.|Teckensnitt som används i kommandofönstret och variabelredigeraren.
Invalid line number in breakpoint struct.|Ogiltigt radnummer i brytpunktsstrukturen.
Invalid parameters for breakpoint adjustment|Ogiltiga parametrar för justering av brytpunkter
Load Workspace|Läs in arbetsyta
Load workspace from file:|Läs in arbetsyta från fil:
Loading Notebook…|Läser in anteckningsbok …
Loading editor…|Läser in redigeraren …
NFlow block-diagram editor|Redigerare för NFlow-blockdiagram
Nelson command window|Nelsons kommandofönster
No active breakpoint.|Ingen aktiv brytpunkt.
Notebook Documentation|Dokumentation för anteckningsböcker
Notebook documents|Anteckningsboksdokument
Notebook editor|Redigerare för anteckningsböcker
Notebook menu|Meny för anteckningsböcker
Notebook toolbar|Verktygsfält för anteckningsböcker
Open a workspace variable|Öppna en variabel från arbetsytan
Open in Editor|Öppna i redigeraren
Open in Editor…|Öppna i redigeraren …
Pick a workspace variable|Välj en variabel från arbetsytan
Save Notebook|Spara anteckningsbok
Save Workspace|Spara arbetsyta
Save to workspace…|Spara till arbetsytan …
Set Breakpoint|Sätt brytpunkt
Set Conditional Breakpoint...|Sätt villkorlig brytpunkt ...
Set/Clear Breakpoint|Sätt eller rensa brytpunkt
Set/Clear Breakpoint (F12)|Sätt eller rensa brytpunkt (F12)
Show Call Stack|Visa anropsstack
Text Editor|Textredigerare
The NFlow graphical editor is not available in this runtime.|NFlows grafiska redigerare är inte tillgänglig i den här körmiljön.
The Notebook editor requires the Nelson desktop.|Redigeraren för anteckningsböcker kräver Nelsons skrivbord.
The compiler editor requires a graphical Nelson session.|Kompilatorredigeraren kräver en grafisk Nelson-session.
The text editor hook is unavailable.|Anslutningspunkten för textredigeraren är inte tillgänglig.
The web editor is unavailable.|Webbredigeraren är inte tillgänglig.
Undock the editor from the Nelson desktop|Frigör redigeraren från Nelsons skrivbord
Unknown editor action.|Okänd redigeraråtgärd.
Variables Editor|Variabelredigerare
Wrap lines that are wider than the command window.|Radbryt rader som är bredare än kommandofönstret.
Variable '%1' does not exist in the workspace.|Variabeln ”%1” finns inte på arbetsytan."""
fixes={}
for row in rows.splitlines():
 k,v=row.split('|',1)
 assert k in m,k
 fixes[k]=v;o[k]=v
(p/'reviewed-overrides.json').write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
(p/'editor-followup.json').write_text(json.dumps(fixes,ensure_ascii=False,indent=2)+'\n')
print('Reviewed',len(fixes))
