from pathlib import Path
import polib

root = Path(__file__).parent
pot = polib.pofile(str(root / 'source/osinfo-db-tools-main.pot'))
translations = {
    'Verbose progress information': 'Utförlig information om förloppet',
    'Export the osinfo-db user directory': 'Exportera användarkatalogen för osinfo-db',
    'Export the osinfo-db local directory': 'Exportera den lokala katalogen för osinfo-db',
    'Export the osinfo-db system directory': 'Exportera systemkatalogen för osinfo-db',
    'Export an osinfo-db custom directory': 'Exportera en anpassad katalog för osinfo-db',
    'Set version number of archive': 'Ange arkivets versionsnummer',
    'Export the osinfo-db root directory': 'Exportera rotkatalogen för osinfo-db',
    'License file': 'Licensfil',
    '- Export database archive ': '- Exportera databasarkiv ',
    '%s: error while parsing commandline options: %s\n\n': '%s: fel vid tolkning av kommandoradsalternativ: %s\n\n',
    '%s: expected path to one archive file to export\n': '%s: en sökväg till ett arkiv att exportera förväntades\n',
    'Only one of --user, --local, --system & --dir can be used\n': 'Endast ett av --user, --local, --system och --dir kan användas\n',
    'Import into user directory': 'Importera till användarkatalogen',
    'Import into local directory': 'Importera till den lokala katalogen',
    'Import into system directory': 'Importera till systemkatalogen',
    'Import into custom directory': 'Importera till en anpassad katalog',
    'Installation root directory': 'Installationens rotkatalog',
    "Import the latest osinfo-db from osinfo-db's website": 'Importera den senaste versionen av osinfo-db från projektets webbplats',
    '- Import database archive ': '- Importera databasarkiv ',
    '%s: expected path to one archive file to import\n': '%s: en sökväg till ett arkiv att importera förväntades\n',
    'Report the user directory': 'Rapportera användarkatalogen',
    'Report the local directory': 'Rapportera den lokala katalogen',
    'Report the system directory': 'Rapportera systemkatalogen',
    'Report the custom directory': 'Rapportera den anpassade katalogen',
    'Report against root directory': 'Rapportera mot rotkatalogen',
    '- Report database locations ': '- Rapportera databasernas platser ',
    '%s: unexpected extra arguments\n': '%s: oväntade extra argument\n',
    "Unable to locate '%s' in any database location": 'Det gick inte att hitta ”%s” på någon databasplats',
    'Schema validity error %s': 'Fel i schemats giltighet: %s',
    'Unable to create libxml parser': 'Det går inte att skapa en libxml-tolk',
    "Unable to parse XML document '%s'": 'Det går inte att tolka XML-dokumentet ”%s”',
    "Unable to validate XML document '%s'": 'Det går inte att validera XML-dokumentet ”%s”',
    "Processing '%s'...\n": 'Bearbetar ”%s”…\n',
    'Unable to create RNG parser for %s': 'Det går inte att skapa en RNG-tolk för %s',
    'Unable to parse RNG %s': 'Det går inte att tolka RNG %s',
    'Unable to create RNG validation context %s': 'Det går inte att skapa en kontext för RNG-validering: %s',
    'Validate files in user directory': 'Validera filer i användarkatalogen',
    'Validate files in local directory': 'Validera filer i den lokala katalogen',
    'Validate files in system directory': 'Validera filer i systemkatalogen',
    'Validate files in custom directory': 'Validera filer i den anpassade katalogen',
    '- Validate XML documents ': '- Validera XML-dokument ',
    'Error while parsing commandline options: %s\n': 'Fel vid tolkning av kommandoradsalternativ: %s\n',
    'Only one of --user, --local, --system, --dir or positional filenames can be used\n': 'Endast ett av --user, --local, --system, --dir eller filnamn som argument kan användas\n',
}
missing = sorted({e.msgid for e in pot if e.msgid and e.msgid not in translations})
extra = sorted(set(translations) - {e.msgid for e in pot})
if missing or extra:
    raise SystemExit(f'coverage mismatch: missing={missing!r} extra={extra!r}')
pot.fuzzy = False
pot.metadata.update({
    'Language': 'sv',
    'Last-Translator': 'Daniel Nylander <gnome@danielnylander.se>',
    'Language-Team': 'Swedish',
    'Plural-Forms': 'nplurals=2; plural=(n != 1);',
    'PO-Revision-Date': '2026-11-28 00:00+0100',
    'Content-Type': 'text/plain; charset=UTF-8',
})
for e in pot:
    if e.msgid:
        e.msgstr = translations[e.msgid]
out = root / 'osinfo-db-tools.sv.po'
pot.save(str(out))
print(f'Wrote {out}: {len(pot)} entries, all translated')
