from pathlib import Path
import polib, json, hashlib, re, html, subprocess, difflib
from collections import Counter

root = Path(__file__).parent
work = root / 'gimp-help.master.dialogs.sv.working-2026-11-28.po'
pot_path = root / 'latest-confirmed-2026-11-29.pot'
translations = {
    'Modifying segments': 'Ändra segment',
    'Flip Segment': 'Vänd segment',
    'This option does a right-to-left flip of the selected range (segment or selection), flipping all colors and endpoint locations.':
        'Alternativet spegelvänder det valda intervallet (segmentet eller markeringen) från höger till vänster och vänder på alla färger och ändpunkternas positioner.',
    'Replicate Segment': 'Replikera segment',
    'This option splits the selected range (segment or selection) into two parts, each of which is a perfect compressed copy of the original range.':
        'Alternativet delar det valda intervallet (segmentet eller markeringen) i två delar som båda är identiska, hoptryckta kopior av ursprungsintervallet.',
    'Split Segment at Midpoint': 'Dela segment vid mittpunkten',
    'This option splits each segment in the selected range in into two segments, splitting at the location of the white triangle.':
        'Alternativet delar varje segment i det valda intervallet i två segment vid den vita triangelns position.',
    'Split Segment Uniformly': 'Dela segment likformigt',
    'This option is similar to the previous one, but it splits each segment halfway between the endpoints, instead of at the white triangle.':
        'Alternativet liknar det föregående, men delar varje segment halvvägs mellan ändpunkterna i stället för vid den vita triangeln.',
    'Delete Segment': 'Ta bort segment',
    'This option deletes all segments in the selected range, (segment or selection) replacing them with a single black triangle at the center, and enlarging the segments on both sides to fill the void.':
        'Alternativet tar bort alla segment i det valda intervallet (segmentet eller markeringen), ersätter dem med en enda svart triangel i mitten och förstorar segmenten på båda sidor så att de fyller tomrummet.',
    "Re-center Segment's midpoint": 'Centrera om segmentets mittpunkt',
    'This option moves the white triangle for each segment in the selected range to a point halfway between the neighboring black triangles.':
        'Alternativet flyttar den vita triangeln i varje segment i det valda intervallet till mittpunkten mellan de angränsande svarta trianglarna.',
    'Re-distribute Handles in Segment': 'Omfördela handtag i segment',
    'This option causes the black and white triangles in the selected range to be shifted so that the distances from one to the next are all equal.':
        'Alternativet flyttar de svarta och vita trianglarna i det valda intervallet så att avståndet mellan varje triangel blir detsamma.',
    'Blending colors': 'Blanda färger',
    'These options are available only if more than one segment are selected.':
        'Alternativen är bara tillgängliga när flera segment är markerade.',
}

po = polib.pofile(str(work), encoding='utf-8')
pot = polib.pofile(str(pot_path), encoding='utf-8')
batch = polib.POFile(); batch.metadata = po.metadata.copy()
reference = polib.POFile(); reference.metadata = pot.metadata.copy()
for source, target in translations.items():
    entry = po.find(source); source_entry = pot.find(source)
    if entry is None or source_entry is None:
        raise SystemExit(f'Missing from work PO or current POT: {source[:100]!r}')
    if entry.msgstr and not entry.fuzzy:
        raise SystemExit(f'Entry is already translated; refusing overwrite: {source[:100]!r}')
    entry.msgstr = target
    entry.flags = [flag for flag in entry.flags if flag != 'fuzzy']
    batch.append(entry); reference.append(source_entry)
po.save(str(work))
batch_path = root / 'gimp-help-master-dialogs-2026-11-29-batch-80.po'
batch.save(str(batch_path))
reference_path = root / 'batch-80-reference.pot'
reference.save(str(reference_path))

protected = re.compile(r'<[^>]+>|%([^)]+)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
mismatches = [source for source, target in translations.items()
              if Counter(protected.findall(source)) != Counter(protected.findall(target))]
(root / 'structure-check-batch-80-2026-11-29.json').write_text(
    json.dumps({'entries': len(batch), 'mismatches': mismatches}, ensure_ascii=False, indent=2) + '\n')
if mismatches:
    raise SystemExit(f'Protected markup or placeholders differ: {mismatches!r}')

spell_input = root / 'hunspell-input-batch-80-2026-11-29.txt'
spell_input.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>', ' ', e.msgstr)).strip()
                                for e in batch) + '\n')
spell = subprocess.run(['hunspell', '-d', 'sv_SE', '-l', str(spell_input)],
                       capture_output=True, text=True, check=True)
unknown = sorted(set(spell.stdout.splitlines()))
(root / 'hunspell-unknown-batch-80-2026-11-29.txt').write_text('\n'.join(unknown) + ('\n' if unknown else ''))
lint = subprocess.run(['l10n-lint', '--language', 'sv', '--reference', str(reference_path),
                       '--format', 'json', str(batch_path)], capture_output=True, text=True)
lint_result = json.loads(lint.stdout)
(root / 'l10n-lint-batch-80-2026-11-29.json').write_text(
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
                          'checked_at': '2026-11-29',
                          'activity_page_sha256': 'b8c24a4eeada69a5e6e0d93dac8327f0148bd7ed8a3f1ebe474a75ea66e850b4'},
    'local_work_catalog': {'active': len(active), 'translated': translated,
                           'fuzzy': fuzzy, 'empty': empty,
                           'visible_untranslated': empty - 62,
                           'nontranslatable_image_metadata': 62},
    'validation': {'format_mismatches': 0, 'l10n_lint_errors': lint_result.get('errors', 0),
                   'l10n_lint_warnings': lint_result.get('warnings', 0),
                   'hunspell_unknown_terms': unknown,
                   'markup': 'Inga markup-taggar eller formatplatshållare förekommer i batchen.'},
    'hunspell_exceptions': unknown,
    'remaining_untranslated_in_work_catalog': empty - 62,
    'nontranslatable_metadata_remaining': 62,
    'note': 'Batch 80 fyllde 17 strängar om segmentåtgärder och färgblandning i gradientredigeraren. Ingen GNOME-inskickning.',
    'reviewed_batch_file': 'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-80.po',
    'reviewed_pairs': len(batch),
    'reviewed_batch_sha256': hashlib.sha256(batch_path.read_bytes()).hexdigest(),
}
(root / 'gimp-help-master-dialogs-2026-11-29-batch-80.json').write_text(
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
    'upstream_activity': {'translated': 271, 'fuzzy': 834, 'untranslated': 2302}
}, ensure_ascii=False, indent=2) + '\n')
print(f'reviewed={len(batch)} translated={translated} fuzzy={fuzzy} '
      f'empty={empty} visible_remaining={empty - 62} '
      f'lint_errors={lint_result.get("errors", 0)} lint_warnings={lint_result.get("warnings", 0)} '
      f'hunspell={unknown}')
