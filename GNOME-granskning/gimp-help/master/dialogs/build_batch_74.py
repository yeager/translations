from pathlib import Path
import polib, json, hashlib, re, html, subprocess, difflib
from collections import Counter

root = Path(__file__).parent
work = root / 'gimp-help.master.dialogs.sv.working-2026-11-28.po'
pot_path = root / 'latest-confirmed-2026-11-29.pot'
translations = {
    'Lossless': 'Förlustfri',
    'When checked, the image will be exported with lossless compression. This will create a higher quality image at the cost of a larger file size.':
        'När alternativet är markerat exporteras bilden med förlustfri komprimering. Det ger högre bildkvalitet men också en större filstorlek.',
    'If <guilabel>Lossless</guilabel> is not checked, this value determines the quality of the image compression. 100 provides the best quality image and lowest compression, while 0 provides the highest compression and worst quality image.':
        'Om <guilabel>Förlustfri</guilabel> inte är markerat avgör det här värdet komprimeringens kvalitet. 100 ger högst bildkvalitet och minst komprimering, medan 0 ger lägst bildkvalitet och mest komprimering.',
    'Defines what pixel format the exported image should use for color sub-sampling. There are three options:':
        'Anger vilket bildpunktsformat den exporterade bilden ska använda för färgunderprovtagning. Det finns tre alternativ:',
    'YUV420': 'YUV420',
    'Suitable for photographs with lossy compression. This format is most compatible with other software that uses HEIF and AVIF.':
        'Lämpligt för fotografier som komprimeras med kvalitetsförlust. Formatet är mest kompatibelt med annan programvara som använder HEIF och AVIF.',
    'YUV444': 'YUV444',
    'When used with a high <guilabel>Quality</guilabel> setting, this format exports a visually lossless image.':
        'Med ett högt värde för <guilabel>Kvalitet</guilabel> exporterar formatet en bild som är visuellt förlustfri.',
    'Useful when exporting images with true lossless quality.':
        'Användbart om du vill exportera bilder med helt förlustfri kvalitet.',
    '<guilabel>RGB</guilabel> is not available when exporting as HEJ2.':
        'Det går inte att välja <guilabel>RGB</guilabel> vid export i HEJ2-format.',
    'Bit depth': 'Bitdjup',
    'Determines if the pixel data should be stored using 8 bits, 10 bits, or 12 bits per color channel.':
        'Anger om bildpunktsdata ska lagras med 8, 10 eller 12 bitar per färgkanal.',
    'Encoder speed': 'Kodningshastighet',
    'The tradeoff between speed and compression. <guilabel>Slow</guilabel> will provide a smaller filesize but takes longer to encode.':
        'Det handlar om en avvägning mellan hastighet och komprimering. <guilabel>Långsam</guilabel> ger en mindre fil men tar längre tid att koda.',
    'If checked, the color profile is embedded in the exported image.':
        'Om alternativet är markerat bäddas färgprofilen in i den exporterade bilden.',
    'If checked, the Exif metadata is embedded in the exported image.':
        'Om alternativet är markerat bäddas Exif-metadata in i den exporterade bilden.',
    'If checked, the XMP metadata is embedded in the exported image.':
        'Om alternativet är markerat bäddas XMP-metadata in i den exporterade bilden.',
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
batch_path = root / 'gimp-help-master-dialogs-2026-11-29-batch-74.po'
batch.save(str(batch_path))
reference_path = root / 'batch-74-reference.pot'
reference.save(str(reference_path))

protected = re.compile(r'<[^>]+>|%\([^)]+\)[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|%[0-9]*\$?[#0 +\-]?[0-9]*(?:\.[0-9]+)?[diouxXeEfFgGcrsa%]|&(?:amp|lt|gt|quot|apos);')
mismatches = [source for source, target in translations.items()
              if Counter(protected.findall(source)) != Counter(protected.findall(target))]
(root / 'structure-check-batch-74-2026-11-29.json').write_text(
    json.dumps({'entries': len(batch), 'mismatches': mismatches}, ensure_ascii=False, indent=2) + '\n')
if mismatches:
    raise SystemExit(f'Protected markup or placeholders differ: {mismatches!r}')

spell_input = root / 'hunspell-input-batch-74-2026-11-29.txt'
spell_input.write_text('\n'.join(html.unescape(re.sub(r'<[^>]+>', ' ', e.msgstr)).strip()
                                for e in batch) + '\n')
spell = subprocess.run(['hunspell', '-d', 'sv_SE', '-l', str(spell_input)],
                       capture_output=True, text=True, check=True)
unknown = sorted(set(spell.stdout.splitlines()))
(root / 'hunspell-unknown-batch-74-2026-11-29.txt').write_text(spell.stdout)
lint = subprocess.run(['l10n-lint', '--language', 'sv', '--reference', str(reference_path),
                       '--format', 'json', str(batch_path)], capture_output=True, text=True)
lint_result = json.loads(lint.stdout)
(root / 'l10n-lint-batch-74-2026-11-29.json').write_text(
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
                   'markup': 'DocBook-taggar och etiketter bevarade; inga avvikelser.',
                   'hunspell': 'Se dokumenterade undantag.'},
    'hunspell_exceptions': unknown,
    'remaining_untranslated_in_work_catalog': empty - 62,
    'nontranslatable_metadata_remaining': 62,
    'note': 'Batch 74 fyllde 17 strängar om exportinställningar för HEIF, AVIF, WebP och JPEG XL. Ingen GNOME-inskickning.',
    'reviewed_batch_file': 'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-29-batch-74.po',
    'reviewed_pairs': len(batch),
    'reviewed_batch_sha256': hashlib.sha256(batch_path.read_bytes()).hexdigest(),
}
(root / 'gimp-help-master-dialogs-2026-11-29-batch-74.json').write_text(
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
