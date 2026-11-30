from pathlib import Path
import html as htmlmod, re, shutil
report_dir=Path('/home/yeager/Dokument/ChatGPT/l10n/reports')
md=report_dir/'gnome-sv-inventory.md'; hp=report_dir/'gnome-sv-inventory.html'
module_url='https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/'
note=('Senaste POT 3 407 poster; Damned Lies 271/834/2 302; arbetsfil 3 407/0/0. '
      'Uniknyckel-audit: 2 601/3 170 strängar granskade; 569 återstår. '
      '160 batchkataloger med 3 043 poster, unika nycklar räknade en gång; bildmetadata och två no-wrap-kodposter uteslutna. '
      '202 befintliga översättningar rättade och 50 nya tillagda (252 ändrade poster totalt). '
      'Batch 207: 20 nya strängar och 1 rättad tidigare granskad procentsats; 0 fuzzy-statusar lösta. '
      'Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/7 varningar, oförändrad mot baslinjen. '
      'msgcmp, msgfmt --check --check-format, markup-, platshållar- och länkankarkontroller godkända. '
      'Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.')
links=(' [original](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original.po), '
       '[granskad](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po), '
       '[diff](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff), '
       '[rapport](gimp-help/master/dialogs/README.md), '
       '[täckningsaudit](gimp-help/master/dialogs/coverage-audit-2026-11-30.json), '
       '[kvarvarande nycklar](gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json), '
       '[batch 207](gimp-help/master/dialogs/batch-207/README.md)')
new_md=f'| Dokumentation | Default (71% translated) | [gimp-help — GIMP User Manual]({module_url}) | master | 271 | 834 | 2302 | Granskning pågår |  | 252 | Granskning pågår (2026-11-30): {note}{links} |'
lines=md.read_text(encoding='utf-8').splitlines()
ix=[i for i,x in enumerate(lines) if module_url in x]
assert len(ix)==1,ix
lines[ix[0]]=new_md
md.write_text('\n'.join(lines)+'\n',encoding='utf-8')

new_row=(f'<tr class="needs-work"><td data-key="type" data-sort="Dokumentation">Dokumentation</td>'
 f'<td data-key="category" data-sort="Default (71% translated)">Default (71% translated)</td>'
 f'<td data-key="module" data-sort="gimp-help — GIMP User Manual"><a href="{module_url}">gimp-help — GIMP User Manual</a></td>'
 f'<td data-key="branch" data-sort="master">master</td><td data-key="percent" data-sort="8.0%">8.0%</td>'
 f'<td data-key="translated" data-sort="271">271</td><td data-key="fuzzy" data-sort="834">834</td>'
 f'<td data-key="untranslated" data-sort="2302">2302</td><td data-key="total" data-sort="3407">3407</td>'
 f'<td data-key="status" data-sort="Granskning pågår">Granskning pågår</td>'
 f'<td data-key="complete" data-sort=""></td><td data-key="changes" data-sort="252">252</td>'
 f'<td class="review-cell" data-sort="Granskning pågår · 2026-11-30">Granskning pågår · 2026-11-30<br/><small>{htmlmod.escape(note)}</small>'
 f'<a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original.po">original</a> · '
 f'<a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po">granskad</a> · '
 f'<a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff">diff</a> · '
 f'<a href="gimp-help/master/dialogs/README.md">rapport</a> · '
 f'<a href="gimp-help/master/dialogs/coverage-audit-2026-11-30.json">täckningsaudit</a> · '
 f'<a href="gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json">kvarvarande nycklar</a> · '
 f'<a href="gimp-help/master/dialogs/batch-207/README.md">batch 207</a></td></tr>')
s=hp.read_text(encoding='utf-8'); marker=f'<a href="{module_url}"'
pos=s.index(marker); start=s.rfind('<tr',0,pos); end=s.index('</tr>',pos)+len('</tr>')
s=s[:start]+new_row+s[end:]
hp.write_text(s,encoding='utf-8')
# Keep archive copies in sync after local files are updated.
archive=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning')
shutil.copy2(md,archive/'gnome-sv-inventory.md');shutil.copy2(hp,archive/'gnome-sv-inventory.html')
print('updated Markdown and sortable HTML row')
