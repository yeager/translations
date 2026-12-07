from pathlib import Path
import polib, json, hashlib, re, html, subprocess, difflib
from collections import Counter

root = Path(__file__).parent
work = root / 'gimp-help.master.dialogs.sv.working-2026-11-28.po'
pot_path = root / 'latest-confirmed-2026-11-29.pot'
translations = {
    'The Gradient Editor allows you to edit the colors in a gradient. It can only be used on gradients you have created yourself (or on a copy of a system gradient), not on system gradients that come pre-installed with GIMP. This is a sophisticated tool that may take a bit of effort to understand. The concept behind it is that a gradient can be decomposed into a series of adjoining <emphasis>segments</emphasis>, with each segment consisting of a smooth transition from the color on the left edge to the color on the right edge. The Gradient Editor allows you to pack together any number of segments, with any colors you want for the left and right edges of each segment, and with several options for the shape of the transition from left to right.':
        'Gradientredigeraren används för att ändra färgerna i en gradient. Du kan bara redigera gradienter som du har skapat själv eller kopior av systemgradienter; de systemgradienter som följer med GIMP går inte att ändra. Verktyget är avancerat och kan ta en stund att lära sig. Grundidén är att dela upp en gradient i en serie intilliggande <emphasis>segment</emphasis>. Varje segment är en jämn övergång från färgen vid den vänstra kanten till färgen vid den högra. Du kan sätta ihop en gradient av valfritt antal segment, välja vilken färg som ska ligga vid varje segments vänsterkant respektive högerkant och välja mellan flera former på övergången.',
    'How to Activate the Gradient Editor': 'Öppna Gradientredigeraren',
    'You can activate the Gradient Editor in several ways:':
        'Du kan öppna Gradientredigeraren på flera sätt:',
    'by double-clicking on the gradient stripe in the Gradient dialog,':
        'genom att dubbelklicka på gradientremsan i dialogrutan Gradienter,',
    'from the context menu you get by right clicking on the selected gradient name,':
        'från snabbmenyn som visas när du högerklickar på namnet på den markerade gradienten,',
    'by clicking on the <placeholder-1/><guibutton>Edit gradient</guibutton> button in the Gradient Dialog,':
        'genom att klicka på knappen <placeholder-1/><guibutton>Redigera gradient</guibutton> i dialogrutan Gradienter,',
    'from the Gradient Menu you get by clicking on <placeholder-1/> in the Gradient Dialog.':
        'från gradientmenyn som visas när du klickar på <placeholder-1/> i dialogrutan Gradienter.',
    'This is where you can change under what name the gradient shows up in the list of gradients.':
        'Här kan du ändra vilket namn gradienten visas med i listan över gradienter.',
    'The Gradient Preview Window': 'Förhandsvisningsfönstret för gradienten',
    'Below the name, you see the current result of your work. If you move the mouse pointer on this display, it works somewhat like a color-picker. Information about the pixel under the mouse is shown below the preview and slider area.':
        'Under namnet visas resultatet av ditt arbete. Om du för muspekaren över visningen fungerar den ungefär som en färgväljare. Information om bildpunkten under pekaren visas under förhandsvisningen och reglaget.',
    '<emphasis>Position</emphasis> is a number between 0.000 on the left and 1.000 on the right side of the gradient. Below that the color values in <emphasis>RGB</emphasis> and <emphasis>HSV</emphasis> mode are shown, followed by the <emphasis>Luminance</emphasis> and <emphasis>Opacity</emphasis> values.':
        'Värdet för <emphasis>Position</emphasis> är 0.000 vid gradientens vänstra kant och 1.000 vid dess högra kant. Därunder visas färgvärdena i lägena <emphasis>RGB</emphasis> och <emphasis>HSV</emphasis>, följt av värdena för <emphasis>Luminans</emphasis> och <emphasis>Opacitet</emphasis>.',
    'If you click-n-drag on display, then only position and RGB data are displayed. But they are passed on to the Foreground color in the Toolbox and to the four first gradients of the list (by pressing the <keycap>Ctrl</keycap> key, the Color is sent to the Background color of the Toolbox).':
        'Om du klickar och drar i visningen visas bara positionen och RGB-värdena. Värdena förs över till förgrundsfärgen i verktygslådan och till de fyra första gradienterna i listan. Håll ned <keycap>Ctrl</keycap> för att skicka färgen till bakgrundsfärgen i verktygslådan.',
}

po = polib.pofile(str(work), encoding='utf-8')
pot = polib.pofile(str(pot_path), encoding='utf-8')
batch = polib.POFile(); batch.metadata = po.metadata.copy()
reference = polib.POFile(); reference.metadata = pot.metadata.copy()
for source, target in translations.items():
    entry = po.find(source); source_entry = pot.find(source)
    if entry is None or source_entry is None:
        raise SystemExit(f'Missing from work PO or current POT: {source[:100]}')
    entry.msgstr = target
    batch.append(entry); reference.append(source_entry)
po.save(str(work))
batch_path = root / 'gimp-help-master-dialogs-2026-11-29-batch-75.po'
batch.save(str(batch_path))
reference_path = root / 'batch-75-reference.pot'
reference.save(str(reference_path))

protected = re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
mismatches = [source for source, target in translations.items()
              if Counter(protected.findall(source)) != Counter(protected.findall(target))]
(root / 'structure-check-batch-75-2026-11-29.json').write_text(
    json.dumps({'entries': len(batch), 'mismatches': mismatches}, ensure_ascii=False, indent=2) + '\n')
if mismatches:
    raise SystemExit(f'Protected markup or placeholders differ: {mismatches!r}')

spell_input = root / 'hunspell-input-batch-75-2026-11-29.txt'
spell_input.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>', ' ', e.msgstr)).strip()
                                for e in batch) + '\n')
spell = subprocess.run(['hunspell', '-d', 'sv_SE', '-l', str(spell_input)],
                       capture_output=True, text=True, check=True)
unknown = sorted(set(spell.stdout.splitlines()))
(root / 'hunspell-unknown-batch-75-2026-11-29.txt').write_text(spell.stdout)
lint = subprocess.run(['l10n-lint', '--language', 'sv', '--reference', str(reference_path),
                       '--format', 'json', str(batch_path)], capture_output=True, text=True)
lint_result = json.loads(lint.stdout)
(root / 'l10n-lint-batch-75-2026-11-29.json').write_text(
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
                   'markup': 'DocBook-taggar, platshållare och tangenttagg bevarade; inga avvikelser.',
                   'hunspell': 'Se dokumenterade undantag.'},
    'hunspell_exceptions': unknown,
    'remaining_untranslated_in_work_catalog': empty - 62,
    'nontranslatable_metadata_remaining': 62,
    'note': 'Batch 75 fyllde tolv strängar om GIMP:s gradientredigerare och dess förhandsvisning. Ingen GNOME-inskickning.',
    'reviewed_batch_file': 'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-75.po',
    'reviewed_pairs': len(batch),
    'reviewed_batch_sha256': hashlib.sha256(batch_path.read_bytes()).hexdigest(),
}
(root / 'gimp-help-master-dialogs-2026-11-29-batch-75.json').write_text(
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
