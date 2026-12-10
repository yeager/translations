import json
from pathlib import Path
import polib

base=Path(__file__).parent
inv=json.loads((base/'current-inventory-2026-12-10.json').read_text())
fixes={
'Unknown SBI record format %u in %s, ignoring the rest of the file.\n':'Okänt format för SBI-post %u i %s; resten av filen ignoreras.\n',
'In 480i, draw every row. With drawing to the displayed area off, the console skips the rows of the field being displayed, which makes moving images comb. Timing is unchanged.':'I 480i ritas alla rader. När ritning till visningsområdet är avstängd hoppar konsolen över raderna i det fält som visas. Därmed uppstår kamning i rörliga bilder. Tidsförloppet påverkas inte.',
'GDB server: reverse execution needs the debugger (use -debugger)\n':'GDB-server: omvänd körning kräver felsökaren (använd -debugger)\n',
'GDB server: reverse execution needs the interpreter (use -interpreter)\n':'GDB-server: omvänd körning kräver tolken (använd -interpreter)\n',
'GDB server: reverse execution replays from the rewind ring, which is off (RewindInterval is 0)\n':'GDB-server: omvänd körning spelas upp från återspolningsbufferten, som är avstängd (RewindInterval är 0)\n',
'GDB server: replay from snapshot %zu (cycle %llu) paused early at pc %08x\n':'GDB-server: uppspelningen från ögonblicksbild %zu (cykel %llu) pausades i förtid vid PC %08x\n',
'GDB server: replay diverged, expected to stop at cycle %llu, stopped at %llu\n':'GDB-server: uppspelningen avvek. Den förväntades stanna vid cykel %llu men stannade vid %llu\n',
'No host entropy for a guest random request: %s\n':'Värden saknar entropi för gästens begäran om slumptal: %s\n',
'PocketStation: the savestate has a device in slot %i, but that slot has none.\n':'PocketStation: tillståndsfilen anger en enhet i kortplats %i, men där finns ingen.\n',
'Memory card %s failed to load: short read (%zu of %zu bytes)\n':'Det gick inte att läsa in minneskortet %s: ofullständig läsning (%zu av %zu byte)\n',
'Stack %s: instruction at 0x%08x moved $sp to 0x%08x, outside [0x%08x, 0x%08x]\n':'Stacken %s: instruktionen vid 0x%08x flyttade $sp till 0x%08x, utanför [0x%08x, 0x%08x]\n',
'overflow':'stacköverspill',
'underflow':'stackunderspill',
'Heap over stack: memory at [0x%08x, 0x%08x] is allocated, inside stack bounds [0x%08x, 0x%08x], seen when the instruction at 0x%08x moved $sp\n':'Heapminne överlappar stacken: minnet vid [0x%08x, 0x%08x] har allokerats inom stackens gränser [0x%08x, 0x%08x]; upptäcktes när instruktionen vid 0x%08x flyttade $sp\n',
'Controller connected: {} (port {})':'Handkontroll ansluten: {} (port {})',
'Controller disconnected: {} (port {})':'Handkontroll frånkopplad: {} (port {})',
'Controller connected: {}':'Handkontroll ansluten: {}',
'Controller disconnected: {}':'Handkontroll frånkopplad: {}',
'Go to in Parallel Port Editor':'Gå till redigeraren för parallellporten',
'Go to in Scratchpad Editor':'Gå till snabbminnesredigeraren',
'Go to in Hardware Registers Editor':'Gå till redigeraren för maskinvaruregister',
'Go to in BIOS Editor':'Gå till BIOS-redigeraren',
'The profiler needs the interpreter. Disable the dynarec in Configuration->Emulation and restart.':'Profileraren kräver tolken. Stäng av dynarec under Konfiguration → Emulering och starta om.',
'Save pprof':'Spara pprof-data',
'Main RAM and sound RAM will be filled with\nthis value at startup and on a hard reset.\nOn real hardware, RAM decays over time,\nand its contents may not be 0 on cold boot.\nThis setting is useful for debugging purposes,\nto detect uninitialized memory reads that may\ncause issues in some cases.\n':'Huvudminnet och ljudminnet fylls med\ndet här värdet vid start och vid en hård återställning.\nPå riktig maskinvara avtar minnesinnehållet med tiden,\noch det behöver inte vara 0 vid kallstart.\nInställningen kan användas vid felsökning för att upptäcka\nläsningar från oinitierat minne, vilket i vissa fall\nkan orsaka problem.\n',
'Emulates a console fitted with 2MB of VRAM\ninstead of the stock 1MB, exposing the upper bank through\nGP1(09h). Found on a handful of modded consoles and on\nsome arcade boards. Requires a restart when changing\nthis setting.':'Emulerar en konsol med 2 MB VRAM\ni stället för standardmässiga 1 MB och gör den övre minnesbanken tillgänglig via\nGP1(09h). Funktionen finns i vissa modifierade konsoler och\npå vissa arkadkort. En ändring av den här inställningen\nkräver omstart.',
'CD-ROM read error rate (1 in N sectors; 0 = off)':'Frekvens för läsfel från CD-ROM (1 av N sektorer; 0 = av)',
'Treats each data sector the drive reads as\nunreadable with a probability of 1 in N, like a\nscratched or badly burned disc. 0 disables it.':'Simulerar att varje datasektor som enheten läser\när oläsbar med sannolikheten 1 på N, som om skivan vore repad eller dåligt bränd.\n0 stänger av funktionen.',
'The same seed and the same sequence of reads\npick the same sectors, so a failing run replays.':'Samma startvärde och samma lässekvens\nväljer samma sektorer, så en felaktig körning kan upprepas.',
'Free Camera':'Frikamera',
'Applies an extra camera transform to every RTPS and RTPT. The game still culls and sorts from its own camera, so large moves can make objects pop or draw out of order.':'Lägger till en extra kameratransformation för varje RTPS och RTPT. Spelet filtrerar fortfarande bort och sorterar objekt med sin egen kamera, så stora förflyttningar kan få objekt att dyka upp eller försvinna tvärt, eller ritas i fel ordning.',
'Orbit depth':'Omloppsavstånd',
'When enabled, only the commands that are related to the specified pixel will be shown. The pixel location is specified in the next input fields. The [Probe VRAM] button can be used to set the pixel location by hovering and clicking inside the VRAM viewer or the Output window.':'När alternativet är aktiverat visas bara kommandon som berör den angivna pixeln. Ange pixelns position i fälten nedan. Du kan ställa in positionen med knappen [VRAM-sond] genom att hålla pekaren över pixeln och klicka i VRAM-visaren eller utdatafönstret.',
'Draws the edges of the logged commands over the Output window. Listed draws every command shown in the logger view below, in yellow when highlighted, Highlighted only the selected ones and the one under the mouse when highlight on hover is enabled. Busy frames can have thousands of commands.':'Ritar konturerna för de loggade kommandona ovanpå utdatafönstret. Läget Listade ritar konturer runt alla kommandon som visas i loggarvyn nedan; markerade kommandon visas i gult. Läget Markerade ritar bara konturer runt de valda kommandona och, om hovringsmarkering är aktiverad, kommandot under pekaren. Intensiva bildrutor kan innehålla tusentals kommandon.',
'Listed':'Listade',
'Which part of VRAM the Output window stands for, for the probe and the outlines. Display area is the buffer being displayed. A double buffered game displays one buffer while it draws the next frame into the other one, so the logged frame is usually not the one on screen: Drawing area maps the Output window onto the same spot of the buffer the frame was drawn into. Auto picks Drawing area when it does not overlap the displayed buffer.':'Vilken del av VRAM som utdatafönstret representerar vid sondering och konturvisning. Visningsområdet är bufferten som visas. Ett dubbelbuffrat spel visar en buffert medan nästa bildruta ritas i den andra, så den loggade bildrutan är vanligtvis inte den som syns på skärmen: ritområdet placerar utdatafönstret över samma del av bufferten som bildrutan ritades i. Automatiskt väljer ritområdet om det inte överlappar bufferten som visas.',
'Counts how many times each VRAM pixel was touched during the previous frame, from the same buffers as the overdraw heatmap. Reading them back costs a GPU stall per frame.':'Räknar hur många gånger varje VRAM-pixel skrevs till under föregående bildruta, med samma buffertar som värmekartan för överritning. Att läsa tillbaka värdena får GPU:n att stanna en gång per bildruta.',
'%u pixels, %llu touches, mean %.2f, max %u':'%u pixlar, %llu skrivningar, medelvärde %.2f, max %u',
'Record:':'Inspelning:',
'Repair: failed while writing destination file.\n':'Reparation: det gick inte att skriva till målfilen.\n',
'Repair: destination file is the same as the source file.\n':'Reparation: målfilen är samma som källfilen.\n',
'Enables PocketStation emulation for this card. With a BIOS dump set below, the emulator boots a real PocketStation kernel and runs it behind the card link; without one, it falls back to canned command responses. Set the BIOS before enabling. Experimental.':'Aktiverar PocketStation-emulering för det här minneskortet. Om en BIOS-avbildning anges nedan startar emulatorn en PocketStation med originalkärnan och kommunicerar med den via kortanslutningen. Annars används fördefinierade kommandosvar. Ange BIOS-filen innan du aktiverar emuleringen. Experimentell funktion.',
'A 16 KiB PocketStation BIOS (kernel) dump. Required to boot a real PocketStation; the card uses canned responses without it.':'En avbildning på 16 KiB av PocketStations BIOS (kärna). Krävs för att starta en PocketStation med originalkärnan; utan den använder minneskortet fördefinierade svar.',
'Results were scanned as {}, and Next keeps using that type. The Value type above applies to the next New scan.':'Sökningen gjordes som {}, och Nästa fortsätter att använda samma typ. Värdetypen ovan används vid nästa sökning från början.',
'docked in the PlayStation':'ansluten till PlayStation',
'undocked':'bortkopplad',
'Undock':'Koppla loss',
'(manual)':'(manuell)',
'VSyncs shown':'Visade VSync-signaler',
'%zu scopes held, %llu lost to buffer overruns, %u cycles per 16 lines':'%zu mätningar sparade, %llu förlorades vid buffertöverspill, %u cykler per 16 rader',
'Waiting for vsyncs...':'Väntar på VSync-signaler...',
'Per vsync':'Per VSync-signal',
'The samples at {:05x} ({}) and {:05x} ({}) have the same signature, {:016x}, but different loops; a SoundFont can only replace both with one.':'Samplingarna vid {:05x} ({}) och {:05x} ({}) har samma signatur, {:016x}, men olika loopar. En SoundFont kan bara ersätta dem båda med en och samma sampling.',
"Root keys come from each sample's fundamental at pitch 1000h (44100 Hz), with note 69 = 440 Hz = A4. The check column compares it with the pitches the game keyed the sample on with; a disagreement needs a human ear.":'Grundtonen för varje sampel hämtas från dess grundfrekvens vid tonhöjden 1000h (44 100 Hz), där ton 69 = 440 Hz = A4. Kontrollkolumnen jämför den med tonhöjden som spelet använder för sampeln. Om värdena skiljer sig åt behöver du lyssna och bedöma.',
'Root':'Grundton',
'Check':'Kontroll',
'unpitched':'utan tonhöjd',
'key-ons dropped, content changed':'key-on-händelser tappades, innehållet ändrades',
'SPU Voice Scopes':'SPU-röstoscilloskop',
'Show PSYQo scope profiler':'Visa PSYQo-profileraren för kodavsnitt',
'PSYQo Scope Profiler':'PSYQo-profilerare för kodavsnitt',
'Decoded, before envelope':'Avkodat före amplitudenveloppen',
'%d samples':'%d sampel',
}
# Re-review also the 13 strings whose live translation drifted from the last reviewed PO.
fixes.update({
'Display vertical range: %d-%d':'Vertikalt visningsintervall: %d-%d',
'Vertex %i':'Hörnpunkt %i',
'Vertex Shader':'Hörnskuggprogram',
'Vertex Shader compilation error: {}\n':'Kompileringsfel i hörnskuggprogrammet: {}\n',
'Plugs a multitap into this port, with this pad in its slot A. The other three slots only take input from a host application, through the shared display memory.':'Ansluter en multitap till den här porten med den här handkontrollen i plats A. De övriga tre platserna tar bara emot indata från ett värdprogram via det delade bildskärmsminnet.',
'Disable textures for sprites':'Inaktivera texturer för 2D-bilder',
'Drawing offset: %d, %d':'Förskjutning av ritområdet: %d, %d',
'480i row skip':'Överhoppning av rader i 480i',
'Skip parity at the last draw: none, every row drawn':'Överhopp vid senaste ritningen: inget, alla rader ritades',
'Skip parity at the last draw: no draw since the last reset or threading change':'Överhopp vid senaste ritningen: ingen ritning sedan senaste återställningen eller ändring av tråddelning',
'Skip parity at the last draw: %s rows skipped':'Överhopp vid senaste ritningen: %s rader hoppades över',
'Show Shader Editor':'Visa skuggprogramsredigeraren',
'%i sprites':'%i 2D-bilder',
'Vertex Shader compilation error: {}\n':'Kompileringsfel i hörnskuggprogrammet: {}\n',
'Vertex Shader':'Hörnskuggprogram',
})

p=polib.POFile();p.encoding='utf-8';p.metadata={
'Project-Id-Version':'PCSX-Redux main','PO-Revision-Date':'2026-12-10 00:00+0100','Last-Translator':'Svenska översättningsgruppen','Language-Team':'Swedish (https://app.transifex.com/grumpycoders/teams/99251/sv/)','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'
}
changes=[]; missing=[]
for tr in inv['translations']:
    sid=tr['relationships']['resource_string']['data']['id']; s=inv['strings'][sid]['attributes']['strings'].get('other',''); attrs=tr['attributes']; old=(attrs.get('strings') or {}).get('other',''); new=fixes.get(s,old)
    if not new: missing.append((tr['id'],s));continue
    if new!=old: changes.append({'id':tr['id'],'source':s,'before':old,'translation':new,'reviewed':True})
    p.append(polib.POEntry(msgctxt=tr['id'],msgid=s,msgstr=new))
if missing: raise SystemExit(f'{len(missing)} blank strings remain')
p.save(str(base/'pcsx-redux-sv-reviewed-20261210.po'))
(base/'reviewed-changes-2026-12-10.json').write_text(json.dumps({'resource':inv['resource'],'reviewed_new_and_changed':196+13,'changed_count':len(changes),'changes':changes},ensure_ascii=False,indent=2)+'\n')
(base/'qa-input-2026-12-10.txt').write_text('\n'.join(e.msgstr for e in p if e.msgstr)+'\n')
print('entries',len(p),'reviewed corrections',len(changes),'all nonblank')
for x in changes: print(repr(x['source']),'=>',repr(x['translation']))
