from pathlib import Path
import polib, json, hashlib, re, html, subprocess, difflib
from collections import Counter

root = Path(__file__).parent
work = root / 'gimp-help.master.dialogs.sv.working-2026-11-28.po'
pot_path = root / 'latest-confirmed-2026-11-29.pot'
translations = {
    'These two buttons determine whether the histogram will be displayed using a linear or logarithmic Y axis. For images taken from photographs, the linear mode is most commonly useful. For images that contain substantial areas of constant color, though, a linear histogram will often be dominated by a single bar, and a logarithmic histogram will often be more useful.':
        'De här två knapparna väljer om histogrammets Y-axel ska vara linjär eller logaritmisk. Linjärt läge är oftast mest användbart för fotografier. Om bilden innehåller stora ytor med samma färg domineras det linjära histogrammet ofta av en enda stapel. Då är ett logaritmiskt histogram ofta mer användbart.',
    'Range Setting': 'Intervallinställning',
    'Dialog aspect after range fixing.': 'Histogramdialogrutan efter att intervallet har angetts.',
    'You can restrict the analysis, for the statistics shown at the bottom of the dialog, to a limited range of values if you wish. You can set the range in one of three ways:':
        'Du kan vid behov begränsa analysen till ett avgränsat värdeintervall för statistiken som visas längst ned i dialogrutan. Du kan ange intervallet på ett av tre sätt:',
    'Click and drag the pointer across the histogram display area, from the lowest level to the highest level of the range you want.':
        'Klicka i histogrammets visningsområde och dra pekaren från den lägsta till den högsta nivån i det intervall du vill använda.',
    'Click and drag the black or white triangles on the slider below the histogram.':
        'Klicka på och dra i de svarta eller vita trianglarna på reglaget under histogrammet.',
    'Use the spinbutton entries below the slider (left entry: bottom of range; right entry: top of range).':
        'Ange intervallet med snurrknapparna under reglaget (vänster: intervallets nedre gräns; höger: intervallets övre gräns).',
    'At the bottom of the dialog some basic statistics are shown describing the distribution of channel values, restricted to the selected range:':
        'Längst ned i dialogrutan visas grundläggande statistik över kanalvärdenas fördelning inom det valda intervallet:',
    '<guilabel>Mean</guilabel>: the mean value of the interval in the selected channel.':
        '<guilabel>Medelvärde</guilabel>: medelvärdet för intervallet i den valda kanalen.',
    '<guilabel>Median</guilabel>: For example, the value of the fiftieth peak in a 100 peaks interval.':
        '<guilabel>Median</guilabel>: till exempel värdet för den femtionde toppen i ett intervall med 100 toppar.',
    '<guilabel>Pixels</guilabel>: The number of pixels in the active layer or selection.':
        '<guilabel>Bildpunkter</guilabel>: antalet bildpunkter i det aktiva lagret eller markeringen.',
    '<guilabel>Count</guilabel>: The number of pixels in a peak (when you click on the histogram) or in the interval.':
        '<guilabel>Antal</guilabel>: antalet bildpunkter i en topp (när du klickar på histogrammet) eller i intervallet.',
    '<guilabel>Percentile</guilabel>: The ratio between the number of pixels in the interval and the total number of pixels in the active layer or selection.':
        '<guilabel>Percentil</guilabel>: förhållandet mellan antalet bildpunkter i intervallet och det totala antalet bildpunkter i det aktiva lagret eller markeringen.',
    'Compute unique colors': 'Beräkna unika färger',
    'When enabled, this computes and shows the amount of unique colors or grayscale values present in your image. When there is a selection, it will only count the colors inside the selection.':
        'När alternativet är aktiverat beräknas och visas antalet unika färger eller gråskalevärden i bilden. Om det finns en markering räknas bara färgerna inom markeringen.',
    'This setting does not adjust for a selected range like the statistics above do.':
        'Inställningen tar inte hänsyn till det valda intervallet, vilket statistiken ovan gör.',
}

po = polib.pofile(str(work), encoding='utf-8')
pot = polib.pofile(str(pot_path), encoding='utf-8')
batch = polib.POFile()
batch.metadata = po.metadata.copy()
reference = polib.POFile()
reference.metadata = pot.metadata.copy()
for source, target in translations.items():
    entry = po.find(source)
    source_entry = pot.find(source)
    if entry is None or source_entry is None:
        raise SystemExit(f'Missing from work PO or current POT: {source[:100]}')
    entry.msgstr = target
    batch.append(entry)
    reference.append(source_entry)
po.save(str(work))
batch_path = root / 'gimp-help-master-dialogs-2026-11-29-batch-73.po'
batch.save(str(batch_path))
reference_path = root / 'batch-73-reference.pot'
reference.save(str(reference_path))

protected = re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
mismatches = [source for source, target in translations.items()
              if Counter(protected.findall(source)) != Counter(protected.findall(target))]
(root / 'structure-check-batch-73-2026-11-29.json').write_text(
    json.dumps({'entries': len(batch), 'mismatches': mismatches}, ensure_ascii=False, indent=2) + '\n')
if mismatches:
    raise SystemExit(f'Protected markup or placeholders differ: {mismatches!r}')

spell_input = root / 'hunspell-input-batch-73-2026-11-29.txt'
spell_input.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>', ' ', e.msgstr)).strip()
                                for e in batch) + '\n')
spell = subprocess.run(['hunspell', '-d', 'sv_SE', '-l', str(spell_input)],
                       capture_output=True, text=True, check=True)
unknown = sorted(set(spell.stdout.splitlines()))
(root / 'hunspell-unknown-batch-73-2026-11-29.txt').write_text(spell.stdout)
lint = subprocess.run(['l10n-lint', '--language', 'sv', '--reference', str(reference_path),
                       '--format', 'json', str(batch_path)], capture_output=True, text=True)
lint_result = json.loads(lint.stdout)
(root / 'l10n-lint-batch-73-2026-11-29.json').write_text(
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
                   'markup': 'DocBook-taggar och guilabel-etiketter bevarade; inga avvikelser.',
                   'hunspell': 'Se dokumenterade undantag.'},
    'hunspell_exceptions': unknown,
    'remaining_untranslated_in_work_catalog': empty - 62,
    'nontranslatable_metadata_remaining': 62,
    'note': 'Batch 73 fyllde 16 strängar om histogrammets intervall och statistik. Ingen GNOME-inskickning.',
    'reviewed_batch_file': 'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-73.po',
    'reviewed_pairs': len(batch),
    'reviewed_batch_sha256': hashlib.sha256(batch_path.read_bytes()).hexdigest(),
}
(root / 'gimp-help-master-dialogs-2026-11-29-batch-73.json').write_text(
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
