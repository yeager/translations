from pathlib import Path
import polib, json, hashlib, re, html, subprocess, difflib
from collections import Counter

root = Path(__file__).parent
work = root / 'gimp-help.master.dialogs.sv.working-2026-11-28.po'
pot_path = root / 'latest-confirmed-2026-11-29.pot'
translations = {
    'Range Selection/Control Sliders': 'Reglage för intervallmarkering och styrning',
    'Below the gradient display, you see a set of black and white triangles lined up in row which allow you to adjust endpoints and midpoints in the gradient preview. A <emphasis>segment</emphasis> is the space between two consecutive <emphasis>black</emphasis> triangles. Inside each segment is a white triangle, which is used to <quote>warp</quote> the colors in the segment, in the same way that the middle slider in the Levels tool warps the colors there. You can select a segment by clicking between the two black triangles that define it. It turns from white to blue. You can select a range of segments by <keycap>Shift</keycap>-clicking on them. The selected range always consists of a set of <emphasis>consecutive</emphasis> segments, so if you skip over any when <keycap>Shift</keycap>-clicking, they will be included automatically. If <quote>Instant update</quote> is checked, the display is updated immediately after any slider movement; if it is unchecked, updates only occur when you release the mouse button.':
        'Under förhandsvisningen av gradienten finns en rad med svarta och vita trianglar som du kan använda för att justera änd- och mittpunkter. Ett <emphasis>segment</emphasis> är utrymmet mellan två intilliggande <emphasis>svarta</emphasis> trianglar. I varje segment finns en vit triangel som används för att <quote>förvränga</quote> färgerna i segmentet, på samma sätt som det mittersta reglaget i verktyget Nivåer förvränger färgerna där. Du markerar ett segment genom att klicka mellan de två svarta trianglar som avgränsar det. Då ändras det från vitt till blått. Du kan markera flera segment genom att <keycap>Skift</keycap>-klicka på dem. Markeringen består alltid av <emphasis>sammanhängande</emphasis> segment. Om du hoppar över segment när du <keycap>Skift</keycap>-klickar tas de automatiskt med. När <quote>Omedelbar uppdatering</quote> är markerat uppdateras visningen direkt när du flyttar ett reglage. Annars uppdateras den först när du släpper musknappen.',
    'You can move sliders, segments and selections. If you simply <emphasis>click-n-drag a slider</emphasis>, you only move the corresponding transition. By <emphasis>click-n-drag on a segment</emphasis> you can move this segment up to the next triangle. By <emphasis>Shift+click-n-drag on a segment/selection</emphasis>, you can move this segment/selection and compress/dilate next segments.':
        'Du kan flytta reglage, segment och markeringar. Om du bara <emphasis>klickar och drar i ett reglage</emphasis> flyttas den motsvarande övergången. Om du <emphasis>klickar och drar i ett segment</emphasis> kan du flytta det fram till nästa triangel. Om du <emphasis>Skift-klickar och drar i ett segment eller en markering</emphasis> flyttas segmentet eller markeringen och efterföljande segment trycks ihop eller dras ut.',
    'Below the sliders is a scrollbar. This only comes into play if you zoom in using the buttons at the bottom.':
        'Under reglagen finns en rullningslist. Den används bara när du zoomar in med knapparna längst ned.',
    'Feedback Area': 'Återkopplingsområde',
    'Below, a color swatch shows the color pointed by the mouse cursor. Information about this color and helpful hints or feedback messages may appear here.':
        'Nedanför finns en färgruta som visar färgen under muspekaren. Här kan även information om färgen, användbara tips eller återkopplingsmeddelanden visas.',
    'Clicking this button shrinks the gradient display horizontally.':
        'När du klickar på knappen minskas bredden på förhandsvisningen av gradienten.',
    'Clicking this button expands the gradient display horizontally. You can then use the scrollbar to pan the display left or right.':
        'När du klickar på knappen ökas bredden på förhandsvisningen av gradienten. Sedan kan du flytta visningen åt vänster eller höger med rullningslisten.',
    'Clicking this button resizes the display horizontally so that it fits precisely into the window.':
        'När du klickar på knappen anpassas bredden på förhandsvisningen av gradienten så att den precis passar i fönstret.',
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
batch_path = root / 'gimp-help-master-dialogs-2026-11-29-batch-76.po'
batch.save(str(batch_path))
reference_path = root / 'batch-76-reference.pot'
reference.save(str(reference_path))

protected = re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
mismatches = [source for source, target in translations.items()
              if Counter(protected.findall(source)) != Counter(protected.findall(target))]
(root / 'structure-check-batch-76-2026-11-29.json').write_text(
    json.dumps({'entries': len(batch), 'mismatches': mismatches}, ensure_ascii=False, indent=2) + '\n')
if mismatches:
    raise SystemExit(f'Protected markup or placeholders differ: {mismatches!r}')

spell_input = root / 'hunspell-input-batch-76-2026-11-29.txt'
spell_input.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>', ' ', e.msgstr)).strip()
                                for e in batch) + '\n')
spell = subprocess.run(['hunspell', '-d', 'sv_SE', '-l', str(spell_input)],
                       capture_output=True, text=True, check=True)
unknown = sorted(set(spell.stdout.splitlines()))
(root / 'hunspell-unknown-batch-76-2026-11-29.txt').write_text(spell.stdout)
lint = subprocess.run(['l10n-lint', '--language', 'sv', '--reference', str(reference_path),
                       '--format', 'json', str(batch_path)], capture_output=True, text=True)
lint_result = json.loads(lint.stdout)
(root / 'l10n-lint-batch-76-2026-11-29.json').write_text(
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
                   'markup': 'DocBook-taggar, keycap och emphasis-taggar bevarade; inga avvikelser.',
                   'hunspell': 'Se dokumenterade undantag.'},
    'hunspell_exceptions': unknown,
    'remaining_untranslated_in_work_catalog': empty - 62,
    'nontranslatable_metadata_remaining': 62,
    'note': 'Batch 76 fyllde nio strängar om gradientreglage, markeringar och förhandsvisning. Ingen GNOME-inskickning.',
    'reviewed_batch_file': 'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-76.po',
    'reviewed_pairs': len(batch),
    'reviewed_batch_sha256': hashlib.sha256(batch_path.read_bytes()).hexdigest(),
}
(root / 'gimp-help-master-dialogs-2026-11-29-batch-76.json').write_text(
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
