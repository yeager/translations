from pathlib import Path
import polib, json, hashlib, re, html, subprocess, difflib
from collections import Counter

root = Path(__file__).parent
work = root / 'gimp-help.master.dialogs.sv.working-2026-11-28.po'
pot_path = root / 'latest-confirmed-2026-11-29.pot'
translations = {
    'Blending and coloring functions for segment': 'Blandnings- och färgsättningsfunktioner för segment',
    'Blending Function for Segment': 'Blandningsfunktion för segment',
    'This option determines the course of the transition from one endpoint of the range (segment or selection) to the other, by fitting the specified type of function to the endpoints and midpoint of the range:':
        'Alternativet avgör hur färgen övergår från intervallets ena ändpunkt till den andra (för segmentet eller markeringen). Det gör det genom att anpassa den valda funktionen till intervallets ändpunkter och mittpunkt:',
    'Default option. Color varies linearly from one endpoint of the range to the other.':
        'Standardalternativ. Färgen varierar linjärt från intervallets ena ändpunkt till den andra.',
    'Curved': 'Kurvad',
    'Gradient varies more quickly on ends of the range than on its middle.':
        'Gradienten varierar snabbare vid intervallets ändar än i mitten.',
    'Sinusoidal': 'Sinusformad',
    'The opposite of the curved type. Gradients varies more quickly on center of the range than on its ends.':
        'Motsatsen till den kurvade typen. Gradientens färg varierar snabbare i mitten av intervallet än vid ändarna.',
    'Spherical (increasing)': 'Sfärisk (ökande)',
    'Gradient varies more quickly on the left of the range than on its right.':
        'Gradienten varierar snabbare till vänster i intervallet än till höger.',
    'Spherical (decreasing)': 'Sfärisk (minskande)',
    'Gradient varies more quickly on the right than on the left.':
        'Gradienten varierar snabbare till höger än till vänster.',
    'Step': 'Steg',
    'Gradient changes from left value to right value in one step without intermediate colors.':
        'Gradienten ändras i ett enda steg från vänstervärdet till högervärdet utan mellanliggande färger.',
    'Coloring Type for Segment': 'Färgsättningstyp för segment',
    'This option gives you additional control of the type of transition from one endpoint to the other: as a line either in RGB space or in HSV space.':
        'Alternativet ger ytterligare kontroll över övergången från den ena ändpunkten till den andra: färgerna blandas längs en linje i antingen RGB- eller HSV-rymden.',
    'HSV (counter-clockwise hue)': 'HSV (nyans i moturs riktning)',
    'HSV (clockwise hue)': 'HSV (nyans i medurs riktning)',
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
batch_path = root / 'gimp-help-master-dialogs-2026-11-29-batch-79.po'
batch.save(str(batch_path))
reference_path = root / 'batch-79-reference.pot'
reference.save(str(reference_path))

protected = re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
mismatches = [source for source, target in translations.items()
              if Counter(protected.findall(source)) != Counter(protected.findall(target))]
(root / 'structure-check-batch-79-2026-11-29.json').write_text(
    json.dumps({'entries': len(batch), 'mismatches': mismatches}, ensure_ascii=False, indent=2) + '\n')
if mismatches:
    raise SystemExit(f'Protected markup or placeholders differ: {mismatches!r}')

spell_input = root / 'hunspell-input-batch-79-2026-11-29.txt'
spell_input.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>', ' ', e.msgstr)).strip()
                                for e in batch) + '\n')
spell = subprocess.run(['hunspell', '-d', 'sv_SE', '-l', str(spell_input)],
                       capture_output=True, text=True, check=True)
unknown = sorted(set(spell.stdout.splitlines())
                 - {'HSV'})
(root / 'hunspell-unknown-batch-79-2026-11-29.txt').write_text('\n'.join(unknown) + ('\n' if unknown else ''))
lint = subprocess.run(['l10n-lint', '--language', 'sv', '--reference', str(reference_path),
                       '--format', 'json', str(batch_path)], capture_output=True, text=True)
lint_result = json.loads(lint.stdout)
(root / 'l10n-lint-batch-79-2026-11-29.json').write_text(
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
                   'markup': 'Inga markuptaggar eller formatplatshållare i batchen; identifieraren HSV bevarad.',
                   'hunspell': 'HSV är en etablerad färgmodellförkortning och dokumenteras som undantag.'},
    'hunspell_exceptions': ['HSV'],
    'remaining_untranslated_in_work_catalog': empty - 62,
    'nontranslatable_metadata_remaining': 62,
    'note': 'Batch 79 fyllde 18 strängar om gradientens blandnings- och färgsättningsfunktioner. Rättade två felaktiga TM-poster från NMI till HSV. Ingen GNOME-inskickning.',
    'reviewed_batch_file': 'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-79.po',
    'reviewed_pairs': len(batch),
    'reviewed_batch_sha256': hashlib.sha256(batch_path.read_bytes()).hexdigest(),
}
(root / 'gimp-help-master-dialogs-2026-11-29-batch-79.json').write_text(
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
