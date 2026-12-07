from pathlib import Path
import polib, json, hashlib, re, html, subprocess, difflib
from collections import Counter

root = Path(__file__).parent
work = root / 'gimp-help.master.dialogs.sv.working-2026-11-28.po'
pot_path = root / 'latest-confirmed-2026-11-29.pot'
translations = {
    'Using example for the Gradient Editor': 'Exempel: gradientredigeraren',
    'New gradient': 'Ny gradient',
    'All these options can seem somewhat boring. Here is an example to clear ideas:':
        'De här alternativen kan verka lite abstrakta. Här följer ett exempel som visar hur de fungerar:',
    'Open the Gradient Dialog. Click <placeholder-1/><guibutton>New Gradient</guibutton>. The Gradient Editor is opened and shows a gradient from black to white.':
        'Öppna dialogrutan Gradienter. Klicka på <placeholder-1/><guibutton>Ny gradient</guibutton>. Då öppnas Gradientredigeraren, som visar en gradient från svart till vitt.',
    'Right click in this new gradient and select <guilabel>Split Segment Uniformly</guilabel>. If wanted, adjust the number of segments.':
        'Högerklicka i den nya gradienten och välj <guilabel>Dela segment likformigt</guilabel>. Justera vid behov antalet segment.',
    'Gradient with three segments': 'Gradient med tre segment',
    'Every segment is limited with two black triangular sliders. Click a segment to activate it. By pressing the <keycap>Shift</keycap> key, you can select several contiguous segments.':
        'Varje segment avgränsas av två svarta trekantiga reglage. Klicka på ett segment för att aktivera det. Håll ned <keycap>Skift</keycap> för att välja flera sammanhängande segment.',
    'In the context menu you get by right-clicking in the gradient, set <guilabel>Left Endpoint Color</guilabel> and <guilabel>Right Endpoint Color</guilabel> for the selected segment or segment group.':
        'På snabbmenyn som öppnas när du högerklickar i gradienten anger du <guilabel>Vänster ändpunktsfärg</guilabel> och <guilabel>Höger ändpunktsfärg</guilabel> för det valda segmentet eller segmentgruppen.',
    'First segment colored': 'Första segmentet färgsatt',
    'Red has been chosen for left endpoint and yellow for the right endpoint.':
        'Rött har valts för vänster ändpunkt och gult för höger ändpunkt.',
    'Go on the same way for other segments. Then use the <guilabel>Blending functions for segment</guilabel> to achieve various effects.':
        'Fortsätt på samma sätt för de andra segmenten. Använd sedan <guilabel>Blandningsfunktioner för segment</guilabel> för att skapa olika effekter.',
    'The screenshot illustrates the Gradients dialog': 'Skärmbilden visar dialogrutan Gradienter',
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
batch_path = root / 'gimp-help-master-dialogs-2026-11-29-batch-82.po'
batch.save(str(batch_path))
reference_path = root / 'batch-82-reference.pot'
reference.save(str(reference_path))

protected = re.compile(r'<[^>]+>|%([^)]+)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
mismatches = [source for source, target in translations.items()
              if Counter(protected.findall(source)) != Counter(protected.findall(target))]
(root / 'structure-check-batch-82-2026-11-29.json').write_text(
    json.dumps({'entries': len(batch), 'mismatches': mismatches}, ensure_ascii=False, indent=2) + '\n')
if mismatches:
    raise SystemExit(f'Protected markup or placeholders differ: {mismatches!r}')

spell_input = root / 'hunspell-input-batch-82-2026-11-29.txt'
spell_input.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>', ' ', e.msgstr)).strip()
                                for e in batch) + '\n')
spell = subprocess.run(['hunspell', '-d', 'sv_SE', '-l', str(spell_input)],
                       capture_output=True, text=True, check=True)
unknown = sorted(set(spell.stdout.splitlines()))
(root / 'hunspell-unknown-batch-82-2026-11-29.txt').write_text('\n'.join(unknown) + ('\n' if unknown else ''))
lint = subprocess.run(['l10n-lint', '--language', 'sv', '--reference', str(reference_path),
                       '--format', 'json', str(batch_path)], capture_output=True, text=True)
lint_result = json.loads(lint.stdout)
(root / 'l10n-lint-batch-82-2026-11-29.json').write_text(
    json.dumps({'returncode': lint.returncode, 'stdout': lint.stdout, 'stderr': lint.stderr},
               ensure_ascii=False, indent=2) + '\n')
if lint.returncode or lint_result.get('errors') or lint_result.get('warnings'):
    raise SystemExit(lint.stdout)

active = [e for e in po if e.msgid and not e.obsolete]
translated = sum(bool(e.msgstr) and not e.fuzzy for e in active)
fuzzy = sum(e.fuzzy for e in active)
empty = sum(not e.msgstr for e in active)
pot_sha = hashlib.sha256(pot_path.read_bytes()).hexdigest()
activity_sha = hashlib.sha256((root/'activity-latest-2026-11-29.html').read_bytes()).hexdigest()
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
                          'checked_at': '2026-11-29', 'activity_page_sha256': activity_sha},
    'local_work_catalog': {'active': len(active), 'translated': translated,
                           'fuzzy': fuzzy, 'empty': empty,
                           'visible_untranslated': empty - 62,
                           'nontranslatable_image_metadata': 62},
    'validation': {'format_mismatches': 0, 'l10n_lint_errors': lint_result.get('errors', 0),
                   'l10n_lint_warnings': lint_result.get('warnings', 0),
                   'hunspell_unknown_terms': unknown,
                   'markup': 'DocBook-taggar och formatplatshållare jämfördes; inga strukturella avvikelser.'},
    'hunspell_exceptions': unknown,
    'remaining_untranslated_in_work_catalog': empty - 62,
    'nontranslatable_metadata_remaining': 62,
    'note': 'Batch 82 fyllde tolv texter om ett exempel på gradientredigering. Ingen GNOME-inskickning.',
    'reviewed_batch_file': 'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-82.po',
    'reviewed_pairs': len(batch),
    'reviewed_batch_sha256': hashlib.sha256(batch_path.read_bytes()).hexdigest(),
}
(root / 'gimp-help-master-dialogs-2026-11-29-batch-82.json').write_text(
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
