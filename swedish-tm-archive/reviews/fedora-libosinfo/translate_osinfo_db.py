from pathlib import Path
import re
import polib

root = Path(__file__).parent
pot = polib.pofile(str(root / 'source/osinfo-db-main.pot'))

exact = {
    'keyboard': 'tangentbord',
    'mouse': 'mus',
    'tablet': 'ritplatta',
    'Alpine Linux Project': 'Alpine Linux-projektet',
    'Fedora Project': 'Fedoraprojektet',
    'Arch Linux (basic)': 'Arch Linux (grundläggande)',
    'Arch Linux (cloud)': 'Arch Linux (moln)',
}

def translate(source: str) -> tuple[str, str]:
    if source in exact:
        return exact[source], 'term'
    text = source
    if text.startswith('Alpinelinux ') and text.endswith(' Extended'):
        text = text[:-len('Extended')] + 'Utökad'
        return text, 'variant'
    if text.startswith('Alpinelinux ') and text.endswith(' Virtual'):
        text = text[:-len('Virtual')] + 'Virtuell'
        return text, 'variant'
    if '(Generic Cloud)' in text:
        return text.replace('(Generic Cloud)', '(Generiskt moln)'), 'variant'
    if '(Generic)' in text:
        return text.replace('(Generic)', '(Generisk)'), 'variant'
    if '(No Cloud)' in text:
        return text.replace('(No Cloud)', '(Utan moln)'), 'variant'
    if 'Network Install' in text:
        text = text.replace('Network Install', 'Nätverksinstallation')
        text = text.replace('(Serial Console)', '(seriekonsol)')
        return text, 'variant'
    if text.startswith('NixOS ') and ' installation CD)' in text:
        text = text.replace('minimal installation CD', 'minimal installations-CD')
        text = text.replace('GNOME installation CD', 'installations-CD med GNOME')
        text = text.replace('Plasma 5 installation CD', 'installations-CD med Plasma 5')
        text = text.replace('Plasma 6 installation CD', 'installations-CD med Plasma 6')
        return text, 'variant'
    if re.search(r'\bunknown\b', text, re.IGNORECASE):
        text = re.sub(r'\bunknown\b', lambda m: 'Okänd' if m.group(0)[0].isupper() else 'okänd', text, flags=re.I)
        return text, 'unknown'
    # Product, vendor, architecture, driver, protocol and branded edition names
    # are intentionally retained in their upstream form.
    return source, 'proper-name'

counts = {'term': 0, 'variant': 0, 'unknown': 0, 'proper-name': 0}
pot.fuzzy = False
pot.metadata.update({
    'Language': 'sv',
    'Last-Translator': 'Daniel Nylander <gnome@danielnylander.se>',
    'Language-Team': 'Swedish',
    'Plural-Forms': 'nplurals=2; plural=(n != 1);',
    'PO-Revision-Date': '2026-11-28 00:00+0100',
    'Content-Type': 'text/plain; charset=UTF-8',
})
for entry in pot:
    if entry.msgid:
        entry.msgstr, category = translate(entry.msgid)
        counts[category] += 1
        if category == 'proper-name':
            entry.comment = (entry.comment + '\n' if entry.comment else '') + 'Produktnamn, varumärke, teknisk identifierare eller officiellt namn på utgåva; behålls enligt källan.'

out = root / 'osinfo-db.sv.po'
pot.save(str(out))
print(f'Wrote {out}: {len(pot)} entries; categories={counts}')
