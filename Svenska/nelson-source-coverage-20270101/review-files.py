from pathlib import Path
import json
p=Path(__file__).parent
m=json.loads((p/'methods.json').read_text())
o=json.loads((p/'reviewed-overrides.json').read_text())
rows="""(read-only)| (skrivskyddad)
#%d argument: package filename expected.|Argument nr %d: ett paketfilnamn förväntas.
%s must be "default", empty, or an existing file.|%s måste vara ”default”, tomt eller en befintlig fil.
%s must be a valid filename component.|%s måste vara en giltig del av ett filnamn.
'%s' (%s) can only be read or written whole.|”%s” (%s) kan endast läsas eller skrivas i sin helhet.
'%s' has %d dimensions in the file but %d indices were given.|”%s” har %d dimensioner i filen, men %d index angavs.
'%s' is not a library.json file nor a folder that holds one.|”%s” är varken en library.json-fil eller en mapp som innehåller en sådan fil.
A build report must be a regular file of at most 64 MiB.|En bygg­rapport måste vara en vanlig fil på högst 64 MiB.
A built application file changed after compilation: %s.|En av de byggda programfilerna ändrades efter kompileringen: %s.
A complete runtime file snapshot is required.|En fullständig ögonblicksbild av körningsfilerna krävs.
A module directory or name is expected.|En modulkatalog eller ett modulnamn förväntas.
An entry file is required.|En startfil krävs.
An unrelated file occupies an application output: %s.|En orelaterad fil upptar en av programmets utdatafiler: %s.
AppFile must name a .m source file.|AppFile måste ange en .m-källfil.
AppFile must name an existing .m source file.|AppFile måste ange en befintlig .m-källfil.
Application file count limit exceeded.|Gränsen för antalet programfiler har överskridits.
Application file path must not be empty.|Sökvägen till programfilen får inte vara tom.
Application help must be an existing UTF-8 file.|Programmets hjälp måste vara en befintlig UTF-8-fil.
Assistant permission|Assistentbehörighet
Assistant permission mode|Behörighetsläge för assistenten
AttributeSuffix not allowed for spreadsheet file type.|AttributeSuffix är inte tillåtet för den här kalkylbladsfiltypen.
Cannot create backup file passed to smartindent.|Det går inte att skapa säkerhetskopian som skickades till smartindent.
Cannot create temporary HTML renderer file.|Det går inte att skapa den tillfälliga filen för HTML-renderaren.
Cannot decode UTF-8 file passed to smartindent.|Det går inte att avkoda UTF-8-filen som skickades till smartindent.
Cannot encode UTF-8 file passed to smartindent.|Det går inte att koda UTF-8-filen som skickades till smartindent.
Cannot create output JS file: %s|Det går inte att skapa JS-utdatafilen: %s
Cannot create output JSON file: %s|Det går inte att skapa JSON-utdatafilen: %s
Cannot open application help file.|Det går inte att öppna programmets hjälpfiler.
Cannot open file for writing: %s|Det går inte att öppna filen för skrivning: %s
Cannot open output file for writing: %s|Det går inte att öppna utdatafilen för skrivning: %s
Cannot read HTML viewer content.|Det går inte att läsa innehållet i HTML-visaren.
Cannot read back GPU buffer.|Det går inte att läsa tillbaka GPU-bufferten.
Cannot read exported figure.|Det går inte att läsa den exporterade figuren.
Cannot read file passed to smartindent.|Det går inte att läsa filen som skickades till smartindent.
Cannot read tar data: %s|Det går inte att läsa tar-data: %s
Cannot write file passed to smartindent.|Det går inte att skriva filen som skickades till smartindent.
Cannot write installer icon.|Det går inte att skriva installationsprogrammets ikon.
Cannot write preferences store.|Det går inte att skriva till inställningslagret.
Cannot write tar archive: %s|Det går inte att skriva tar-arkivet: %s
Clear All Breakpoints in File|Rensa alla brytpunkter i filen
Click to change the line endings of the current file.|Klicka för att ändra radsluten i den aktuella filen.
Close the file identifier of tar entry %s first.|Stäng filidentifieraren för tar-posten %s först.
Cyclic or excessively deep runtime directory: %s.|Cyklisk eller alltför djupt nästlad körningskatalog: %s.
Debugging ended: the file was saved while paused.|Felsökningen avslutades eftersom filen sparades under pausen.
Delete Directory|Ta bort katalog
Delimiter not allowed for spreadsheet file type.|Avgränsare är inte tillåten för den här kalkylbladsfiltypen.
Destination directory for help json files not found: %s|Målkatalogen för hjälpens JSON-filer hittades inte: %s
Disable All Breakpoints in File|Inaktivera alla brytpunkter i filen
Empty filename.|Tomt filnamn.
Enable All Breakpoints in File|Aktivera alla brytpunkter i filen
Error writing output file: %s|Fel vid skrivning av utdatafilen: %s
Execute a Nelson file|Kör en Nelson-fil
XML help file is missing.|XML-hjälpfilen saknas.
Output filename expected.|Ett utdatafilnamn förväntas.
Parent folder|Överordnad mapp
Previous outputs must be ordinary files in the output directory.|Tidigare utdata måste vara vanliga filer i utdatamappen.
QuoteStrings not allowed for spreadsheet file type.|QuoteStrings är inte tillåtet för den här kalkylbladsfiltypen.
Registry checksum file is missing.|Kontrollsummefilen för registret saknas.
Registry file is missing: %s|Registerfilen saknas: %s
Report folder|Rapportmapp
Run to Here needs a saved Nelson file.|Körning till markören kräver en sparad Nelson-fil.
Runtime directory collides with installer recovery metadata.|Körningskatalogen krockar med installationsprogrammets återställningsmetadata.
Runtime file collides with installer metadata.|Körningsfilen krockar med installationsprogrammets metadata.
Runtime file count limit exceeded.|Gränsen för antalet körningsfiler har överskridits.
Save the current figure to a local file on this computer|Spara den aktuella figuren i en lokal fil på datorn
Search path not saved, cannot write the file: %s|Sökvägen sparades inte eftersom filen inte kunde skrivas: %s
Set as Current Folder|Ange som aktuell mapp
Shortcut must identify a file or folder included in the installer.|Gen vägen måste ange en fil eller mapp som ingår i installationsprogrammet.
The path is a folder.|Sökvägen pekar på en mapp.
The report does not describe a standalone output directory.|Rapporten beskriver ingen fristående utdatakatalog.
The written SSP file is not valid:
Trailing commas are not allowed in the JSON file (AllowTrailingCommas is false).|Avslutande kommatecken är inte tillåtna i JSON-filen (AllowTrailingCommas är falsk).
XML help file is missing.|XML-hjälpfilen saknas.
etc directory is missing.|etc-katalogen saknas.
help directory is missing.|help-katalogen saknas.
library must be a library.json file, the folder that holds it, or a structure.|library måste vara en library.json-fil, mappen som innehåller den eller en struktur.
model must be a name, a handle or a .nflow file path.|model måste vara ett namn, en referens eller sökvägen till en .nflow-fil.
opening associated files requires GUI mode.|Det krävs GUI-läge för att öppna associerade filer."""
fixes={}
for row in rows.splitlines():
 if '|' not in row:continue
 k,v=row.split('|',1)
 assert k in m,k
 fixes[k]=v.replace('bygg\u00adrapport','byggrapport').replace('Gen vägen','Genvägen')
fixes.update({
'"#%d argument: \'-file\' expected."':'Argument nr %d: ”-file” förväntas.',
'"#%d argument: \'-file\' or \'-string\' expected."':'Argument nr %d: ”-file” eller ”-string” förväntas.',
"Usage: NFlow.ssp.read(filename, 'Variant', name).":"Användning: NFlow.ssp.read(filename, 'Variant', name).",
"'%s' is not a version 7.3 MAT-file: variable '%s' is loaded whole. Save with -v7.3 for partial access.":"”%s” är inte en MAT-fil av version 7.3. Variabeln ”%s” läses in i sin helhet. Spara med -v7.3 för partiell åtkomst.",
"The archive would ship no help/ directory: the compiled help (help/*.nhz) is missing. Build the help before packaging.":"Arkivet skulle sakna katalogen help/ eftersom den kompilerade hjälpen (help/*.nhz) saknas. Bygg hjälpen innan du paketerar.",
})
fixes={k[1:-1] if k.startswith(chr(34)+'#') else k:v for k,v in fixes.items()}
for k,v in fixes.items():
 assert k in m,k
 o[k]=v
(p/'reviewed-overrides.json').write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
(p/'file-followup.json').write_text(json.dumps(fixes,ensure_ascii=False,indent=2)+'\n')
print('Reviewed',len(fixes))
