from __future__ import annotations
import difflib,html,json,re,shutil
from pathlib import Path
import polib
ROOT=Path.cwd(); B=ROOT/'reviews/gnome-progress/batch-208'
ARCH=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations')
GR=ARCH/'GNOME-granskning'; MODULE=GR/'gimp-help/master/dialogs'; DEST=MODULE/'batch-208'
REPORT=Path('/home/yeager/Dokument/ChatGPT/l10n/reports')
activity=B/'activity.html'; pot=B/'latest.pot'; official=B/'latest.sv.po'; work=ROOT/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po'
audit=json.loads((ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-208.json').read_text())
cov=json.loads((ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json').read_text())
remaining=json.loads((ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json').read_text())
assert audit['current_catalog_line_review']['remaining_entries']==549
# Current module artifacts: keep original snapshots immutable and refresh reviewed/current files.
shutil.copy2(work,MODULE/'gimp-help.master.dialogs.sv.reviewed.po')
shutil.copy2(official,MODULE/'gimp-help.master.dialogs.sv.original-2026-11-30.po')
shutil.copy2(pot,MODULE/'gimp-help.master.dialogs.current.pot')
shutil.copy2(pot,MODULE/'latest-2026-11-30.pot')
shutil.copy2(activity,MODULE/'activity-latest.html')
shutil.copy2(activity,MODULE/'latest-activity-2026-11-30.html')
original=(MODULE/'gimp-help.master.dialogs.sv.original.po').read_text(encoding='utf-8').splitlines(True)
reviewed=(MODULE/'gimp-help.master.dialogs.sv.reviewed.po').read_text(encoding='utf-8').splitlines(True)
with (MODULE/'gimp-help.master.dialogs.sv.review.diff').open('w',encoding='utf-8') as f:
 f.writelines(difflib.unified_diff(original,reviewed,fromfile='gimp-help.master.dialogs.sv.original.po',tofile='gimp-help.master.dialogs.sv.reviewed.po'))
# Preserve per-batch audit evidence in the GitHub archive.
DEST.mkdir(parents=True,exist_ok=True)
for name in ['README.md','activity.html','latest.pot','latest.sv.po','original.po','reviewed.po','reviewed.diff','keys.txt','reviewed-text.txt','changed-text.txt','format-check.json','hunspell-input.txt','hunspell-unknown.txt','hunspell-sv-undantag.md','l10n-lint-batch.json','l10n-lint-full.json','swedish-tm-check.json','upstream-commit.json','create_batch.py','finalize_batch.py','sync_archive.py']:
 shutil.copy2(B/name,DEST/name)
shutil.copytree(B/'source',DEST/'source',dirs_exist_ok=True)
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-208.json',GR/'gimp-help/master/dialogs/batch-208.json')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-208.po',GR/'gimp-help/master/dialogs/batch-208.po')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json',MODULE/'coverage-audit-2026-11-30.json')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json',MODULE/'unreviewed-keys-2026-11-30.json')
# Refresh summary at top of module report; detailed batch history remains below.
readme=MODULE/'README.md'; old=readme.read_text(encoding='utf-8')
head,sep,tail=old.partition('## Tidigare kataloggranskning')
newhead='''# GIMP Help — master — dialogs — svenska\n\n## Status 2026-11-30: radgranskning pågår\n\n- Senaste POT: 3 407 aktiva poster, SHA-256 `b0815a6c…`; Damned Lies 271 översatta, 834 fuzzy och 2 302 oöversatta. Den fullständiga lokala arbetsfilen matchar POT och har 3 407 översatta, 0 fuzzy och 0 oöversatta poster.\n- Uniknyckel-audit: **2 621 av 3 170** översättningsbara strängar är radgranskade; **549 återstår**. Räknat per unikt msgid från 161 granskade batchkataloger (3 063 batchposter); dubbletter räknas en gång, bildmetadata och två `no-wrap`-kodposter undantas.\n- Hittills har 205 befintliga översättningar rättats och 67 nya svenska översättningar tillkommit (**272 ändrade poster**). Batch 208 granskade 20 rader: 17 nya översättningar och 3 fuzzy-poster rättade/avfuzzade.\n- Batch 208: l10n-lint 0 fel/0 varningar (2 informationsnotiser om flyttad `<quote>` enligt svensk ordföljd); full katalog 0 fel/7 varningar, samma sju som baslinjen. `msgcmp`, `msgfmt --check --check-format` och kontroller av markup, länkar, platshållare och radbrytningar godkända. Hunspell-undantag dokumenterade i batchmappen.\n- Ingen inskickning till GNOME har gjorts. Batchbevis finns i respektive mapp, senast `batch-208/`.\n\n'''
assert sep, 'module report structure changed'
readme.write_text(newhead+sep+tail,encoding='utf-8')
# Append a concise, auditable module-level report for this batch once.
text=readme.read_text(encoding='utf-8')
if '## Batch 208 — 2026-11-30' not in text:
 text += '''

## Batch 208 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot senaste POT (`b0815a6c…`) och källkod på commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Upstream före ändring: 271 översatta, 834 fuzzy, 2 302 oöversatta av 3 407. Lokal komplett arbetsfil efter granskning: 3 407 översatta, 0 fuzzy, 0 oöversatta.

20 strängar granskades: 17 nya översättningar och 3 befintliga fuzzy-översättningar rättades och avfuzzades. Unik täckning ökade till 2 621/3 170; 549 strängar återstår. GNOME-TM: 5 par tillagda, 5 befintliga poster uppdaterade och 10 redan identiska.

Validering: batchens l10n-lint 0 fel/0 varningar/2 informationsnotiser; full katalog 0 fel/7 varningar (samma sju som baslinjen). `msgcmp` och `msgfmt --check --check-format` passerar. DocBook-markup, länkmål, platshållare, URL:er och radbrytningar matchar. Hunspell-SV-undantagen `A8`, `ABGR8`, `AEXP`, `ANSI-escape-sekvenser`, `ASCII-konst`, `ritytan`, `ritytan.` och `ritytor` dokumenteras i batchmappen. Ingen GNOME-inskickning.
'''
 readme.write_text(text,encoding='utf-8')
# Keep inventory's Markdown and sortable HTML status in sync with current evidence.
url='https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/'
changes=272
note=('Senaste POT 3 407 poster; Damned Lies 271/834/2 302; arbetsfil 3 407/0/0. '
      'Uniknyckel-audit: 2 621/3 170 granskade; 549 återstår. '
      '161 batchkataloger med 3 063 poster; dubbletter räknas en gång, bildmetadata och två no-wrap-kodposter uteslutna. '
      '205 befintliga översättningar rättade och 67 nya tillagda (272 ändrade poster totalt). '
      'Batch 208: 17 nya översättningar och 3 fuzzy-poster rättade/avfuzzade. '
      'Batch-l10n-lint 0 fel/0 varningar/2 info; full katalog 0 fel/7 varningar, samma varningar som baslinjen. '
      'msgcmp, msgfmt --check --check-format, markup-, platshållar-, URL- och länkkontroller godkända. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.')
links=(' [original](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original.po), '
       '[granskad](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po), '
       '[diff](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff), '
       '[rapport](gimp-help/master/dialogs/README.md), '
       '[täckningsaudit](gimp-help/master/dialogs/coverage-audit-2026-11-30.json), '
       '[kvarvarande nycklar](gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json), '
       '[batch 208](gimp-help/master/dialogs/batch-208/README.md)')
row=f'| Dokumentation | Default (71% translated) | [gimp-help — GIMP User Manual]({url}) | master | 271 | 834 | 2302 | Granskning pågår |  | {changes} | Granskning pågår (2026-11-30): {note}{links} |'
md=REPORT/'gnome-sv-inventory.md'; lines=md.read_text(encoding='utf-8').splitlines(); ix=[i for i,l in enumerate(lines) if url in l]
assert len(ix)==1,ix
lines[ix[0]]=row; md.write_text('\n'.join(lines)+'\n',encoding='utf-8')
htmlpath=REPORT/'gnome-sv-inventory.html'
newrow=(f'<tr class="needs-work"><td data-key="type" data-sort="Dokumentation">Dokumentation</td>'
 f'<td data-key="category" data-sort="Default (71% translated)">Default (71% translated)</td>'
 f'<td data-key="module" data-sort="gimp-help — GIMP User Manual"><a href="{url}">gimp-help — GIMP User Manual</a></td>'
 f'<td data-key="branch" data-sort="master">master</td><td data-key="percent" data-sort="8.0%">8.0%</td>'
 f'<td data-key="translated" data-sort="271">271</td><td data-key="fuzzy" data-sort="834">834</td>'
 f'<td data-key="untranslated" data-sort="2302">2302</td><td data-key="total" data-sort="3407">3407</td>'
 f'<td data-key="status" data-sort="Granskning pågår">Granskning pågår</td>'
 f'<td data-key="complete" data-sort=""></td><td data-key="changes" data-sort="{changes}">{changes}</td>'
 f'<td class="review-cell" data-sort="Granskning pågår · 2026-11-30">Granskning pågår · 2026-11-30<br/><small>{html.escape(note)}</small>'
 f'<a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original.po">original</a> · '
 f'<a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po">granskad</a> · '
 f'<a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff">diff</a> · '
 f'<a href="gimp-help/master/dialogs/README.md">rapport</a> · '
 f'<a href="gimp-help/master/dialogs/coverage-audit-2026-11-30.json">täckningsaudit</a> · '
 f'<a href="gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json">kvarvarande nycklar</a> · '
 f'<a href="gimp-help/master/dialogs/batch-208/README.md">batch 208</a></td></tr>')
s=htmlpath.read_text(encoding='utf-8'); rows=re.findall(r'<tr[^>]*>.*?</tr>',s); matches=[r for r in rows if url in r]; assert len(matches)==1
s=s.replace(matches[0],newrow,1); htmlpath.write_text(s,encoding='utf-8')
# Update archive index record without marking the component complete.
idx=GR/'index.json'; data=json.loads(idx.read_text(encoding='utf-8'))
record=next(x for x in data['reviews'] if x.get('path')=='gimp-help/master/dialogs' and x.get('branch')=='master')
record.update({'status':'Granskning pågår','date':'2026-11-30','verified_current_pot':True,
 'note':note,'change_count':changes,'reviewed_unique_msgids':2621,'remaining_line_review':549,'latest_batch':208,
 'latest_pot':'latest-2026-11-30.pot'})
idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Mirror both report formats inside the translations archive.
shutil.copy2(md,GR/'gnome-sv-inventory.md'); shutil.copy2(htmlpath,GR/'gnome-sv-inventory.html')
print(json.dumps({'archive':str(DEST),'coverage':'2621/3170','remaining':549,'changes':changes,'report_rows_updated':1},ensure_ascii=False))
