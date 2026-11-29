from pathlib import Path
import polib, json, hashlib, re, html, subprocess, difflib
from collections import Counter

root = Path(__file__).parent
work = root / 'gimp-help.master.dialogs.sv.working-2026-11-28.po'
pot_path = root / 'latest-confirmed-2026-11-29.pot'
translations = {
    'Load Left [Right] Color From': 'Läs in vänster [höger] färg från',
    'These options give you a number of alternative ways of assigning colors to the endpoints. From the submenu you can choose (assuming we\'re dealing with the left endpoint):':
        'Alternativen ger dig flera sätt att tilldela färger till ändpunkterna. I undermenyn kan du välja följande (med vänster ändpunkt som exempel):',
    'Left Neighbor\'s Right Endpoint': 'Höger ändpunkt på vänster granne',
    'This choice will cause the color of the right endpoint of the segment neighboring on the left to be assigned to the left endpoint of the selected range.':
        'Valet hämtar färgen från den högra ändpunkten på segmentet till vänster om det valda intervallet och tilldelar den till intervallets vänstra ändpunkt.',
    'Right Endpoint': 'Höger ändpunkt',
    'This choice will cause the color of the right endpoint of the selected range to be assigned to the left endpoint.':
        'Valet tilldelar färgen från det valda intervallets högra ändpunkt till dess vänstra ändpunkt.',
    'FG/BG color': 'FG/BG-färg',
    'This choice causes GIMP\'s current foreground or background color, as shown in the Toolbox, to be assigned to the endpoint. Note that changing foreground or background color later will not change the endpoint\'s color.':
        'Valet tilldelar ändpunkten GIMP:s aktuella förgrundsfärg eller bakgrundsfärg, som visas i verktygslådan. Om du senare ändrar någon av färgerna för förgrund eller bakgrund påverkas inte ändpunktsfärgen.',
    'RGBA slots': 'RGBA-platser',
    'At the bottom of the menu are 10 <quote>memory slots</quote>. You can assign colors to them using the <quote>Save</quote> menu option described below. If you choose one of the slots, the color in it will be assigned to the endpoint.':
        'Längst ned på menyn finns 10 <quote>minnesplatser</quote>. Du kan spara färger på dem med menyalternativet <quote>Spara</quote>, som beskrivs nedan. Om du väljer en av platserna tilldelas ändpunkten färgen på den platsen.',
    'Save Left [Right] Color To': 'Spara vänster [höger] färg till',
    'These options cause the color of the endpoint in question to be assigned to the <quote>memory slot</quote> selected from the submenu.':
        'Alternativen tilldelar den aktuella ändpunktens färg till den <quote>minnesplats</quote> som väljs i undermenyn.',
    'Click and drag colors': 'Klicka och dra färger',
    'You can also click and drag a color from the toolbox FG-BG colors or from a palette <placeholder-1/>':
        'Du kan också klicka och dra en färg från verktygslådans färgrutor för förgrund och bakgrund eller från en palett <placeholder-1/>',
    'to an endpoint (a black triangle), to set left [right] colors,':
        'till en ändpunkt (en svart triangel) för att ange vänster [höger] färg,',
    'to the gradient display area, to add a new endpoint with this color on both sides.':
        'till visningsområdet för gradienten för att lägga till en ny ändpunkt med den här färgen på båda sidor.',
}

po = polib.pofile(str(work), encoding='utf-8')
pot = polib.pofile(str(pot_path), encoding='utf-8')
batch = polib.POFile(); batch.metadata = po.metadata.copy()
reference = polib.POFile(); reference.metadata = pot.metadata.copy()
for source, target in translations.items():
    entry = po.find(source); source_entry = pot.find(source)
    if entry is None or source_entry is None:
        raise SystemExit(f'Missing from work PO or current POT: {source[:100]!r}')
    entry.msgstr = target
    batch.append(entry); reference.append(source_entry)
po.save(str(work))
batch_path = root / 'gimp-help-master-dialogs-2026-11-29-batch-78.po'
batch.save(str(batch_path))
reference_path = root / 'batch-78-reference.pot'
reference.save(str(reference_path))

protected = re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
mismatches = [source for source, target in translations.items()
              if Counter(protected.findall(source)) != Counter(protected.findall(target))]
(root / 'structure-check-batch-78-2026-11-29.json').write_text(
    json.dumps({'entries': len(batch), 'mismatches': mismatches}, ensure_ascii=False, indent=2) + '\n')
if mismatches:
    raise SystemExit(f'Protected markup or placeholders differ: {mismatches!r}')

spell_input = root / 'hunspell-input-batch-78-2026-11-29.txt'
spell_input.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>', ' ', e.msgstr)).strip()
                                for e in batch) + '\n')
spell = subprocess.run(['hunspell', '-d', 'sv_SE', '-l', str(spell_input)],
                       capture_output=True, text=True, check=True)
unknown = sorted(set(spell.stdout.splitlines()))
(root / 'hunspell-unknown-batch-78-2026-11-29.txt').write_text(spell.stdout)
lint = subprocess.run(['l10n-lint', '--language', 'sv', '--reference', str(reference_path),
                       '--format', 'json', str(batch_path)], capture_output=True, text=True)
lint_result = json.loads(lint.stdout)
(root / 'l10n-lint-batch-78-2026-11-29.json').write_text(
    json.dumps({'returncode': lint.returncode, 'stdout': lint.stdout, 'stderr': lint.stderr},
               ensure_ascii=False, indent=2) + '\n')
if lint.returncode or lint_result.get('errors') or lint_result.get('warnings'):
    raise SystemExit(lint.stdout)

active = [e for e in po if e.msgid and not e.obsolete]
translated = sum(bool(e.msgstr) and not e.fuzzy for e in active)
fuzzy = sum(e.fuzzy for e in active)
empty = sum(not e.msgstr for e in active)
pot_sha = hashlib.sha256(pot_path.read_bytes()).hexdigest()
metadata = {
    'created_at': '2026-11-29', 'project': 'GNOME', 'module': 'gimp-help',
    'branch': 'master', 'component': 'dialogs',
    'status': 'progress batch; component not complete',
    'latest_pot_url': 'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot',
    'latest_pot_sha256': pot_sha,
    'reviewed_entries_included_in_tm': len(batch),
    'new_translations_in_batch': len(batch), 'corrected_existing_translations': 0,
    'fuzzy_entries_reviewed': 0,
    'upstream_activity': {'translated': 271, 'fuzzy': 834, 'untranslated': 2302,
                          'checked_at': '2026-11-29'},
    'local_work_catalog': {'active': len(active), 'translated': translated,
                           'fuzzy': fuzzy, 'empty': empty,
                           'visible_untranslated': empty - 62,
                           'nontranslatable_image_metadata': 62},
    'validation': {'format_mismatches': 0, 'l10n_lint_errors': lint_result.get('errors', 0),
                   'l10n_lint_warnings': lint_result.get('warnings', 0),
                   'hunspell_unknown_terms': unknown,
                   'markup': 'DocBook-taggar och palettreferens bevarade; inga avvikelser.',
                   'hunspell': 'Se dokumenterade undantag.'},
    'hunspell_exceptions': unknown,
    'remaining_untranslated_in_work_catalog': empty - 62,
    'nontranslatable_metadata_remaining': 62,
    'note': 'Batch 78 fyllde 16 strängar om att hämta och spara gradientändpunkters färger. Ingen GNOME-inskickning.',
    'reviewed_batch_file': 'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-78.po',
    'reviewed_pairs': len(batch),
    'reviewed_batch_sha256': hashlib.sha256(batch_path.read_bytes()).hexdigest(),
}
(root / 'gimp-help-master-dialogs-2026-11-29-batch-78.json').write_text(
    json.dumps(metadata, ensure_ascii=False, indent=2) + '\n')
(root / 'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po').write_text(
    work.read_text(encoding='utf-8'))
original = (root / 'upstream-current-2026-11-29.sv.po').read_text(encoding='utf-8').splitlines(True)
reviewed = work.read_text(encoding='utf-8').splitlines(True)
(root / 'progress.diff').write_text(''.join(difflib.unified_diff(
    original, reviewed, fromfile='GNOME aktuell 2026-11-29', tofile='sv granskad 2026-11-29')))
(root / 'stats-current-2026-11-29.json').write_text(json.dumps({
    'active': len(active), 'translated': translated, 'fuzzy': fuzzy,
    'untranslated': empty, 'visible_untranslated': empty - 62,
    'nontranslatable_image_metadata': 62, 'latest_pot_sha256': pot_sha,
}, ensure_ascii=False, indent=2) + '\n')
print(f'reviewed={len(batch)} translated={translated} fuzzy={fuzzy} '
      f'empty={empty} visible_remaining={empty - 62} '
      f'lint_errors={lint_result.get("errors", 0)} lint_warnings={lint_result.get("warnings", 0)} '
      f'hunspell={unknown}')
