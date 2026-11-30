from __future__ import annotations
import difflib,html,json,re,shutil
from pathlib import Path
ROOT=Path.cwd(); B=ROOT/'reviews/gnome-progress/batch-209'; ARCH=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations')
GR=ARCH/'GNOME-granskning'; MOD=GR/'gimp-help/master/dialogs'; DEST=MOD/'batch-209'; REPORT=Path('/home/yeager/Dokument/ChatGPT/l10n/reports')
work=ROOT/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po'; official=B/'latest.sv.po'; pot=B/'latest.pot'; activity=B/'activity.html'
aud=json.loads((ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-209.json').read_text())
cov=json.loads((ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json').read_text())
assert aud['current_catalog_line_review']['remaining_entries']==529
shutil.copy2(work,MOD/'gimp-help.master.dialogs.sv.reviewed.po')
shutil.copy2(official,MOD/'gimp-help.master.dialogs.sv.original-2026-11-30.po')
shutil.copy2(pot,MOD/'gimp-help.master.dialogs.current.pot'); shutil.copy2(pot,MOD/'latest-2026-11-30.pot')
shutil.copy2(activity,MOD/'activity-latest.html'); shutil.copy2(activity,MOD/'latest-activity-2026-11-30.html')
orig=(MOD/'gimp-help.master.dialogs.sv.original.po').read_text(encoding='utf-8').splitlines(True); reviewed=(MOD/'gimp-help.master.dialogs.sv.reviewed.po').read_text(encoding='utf-8').splitlines(True)
with (MOD/'gimp-help.master.dialogs.sv.review.diff').open('w',encoding='utf-8') as f: f.writelines(difflib.unified_diff(orig,reviewed,fromfile='gimp-help.master.dialogs.sv.original.po',tofile='gimp-help.master.dialogs.sv.reviewed.po'))
DEST.mkdir(parents=True,exist_ok=True)
for name in ['README.md','activity.html','latest.pot','latest.sv.po','original.po','reviewed.po','reviewed.diff','keys.txt','reviewed-text.txt','changed-text.txt','format-check.json','hunspell-input.txt','hunspell-unknown.txt','hunspell-sv-undantag.md','l10n-lint-batch.json','l10n-lint-full.json','swedish-tm-check.json','upstream-commit.json','create_batch.py','finalize_batch.py','sync_archive.py']:
 shutil.copy2(B/name,DEST/name)
shutil.copytree(B/'source',DEST/'source',dirs_exist_ok=True)
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-209.json',GR/'gimp-help/master/dialogs/batch-209.json')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-209.po',GR/'gimp-help/master/dialogs/batch-209.po')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json',MOD/'coverage-audit-2026-11-30.json')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json',MOD/'unreviewed-keys-2026-11-30.json')
# Replace the current summary and preserve detailed prior history.
readme=MOD/'README.md'; old=readme.read_text(encoding='utf-8'); head,sep,tail=old.partition('## Tidigare kataloggranskning'); assert sep
newhead='''# GIMP Help — master — dialogs — svenska\n\n## Status 2026-11-30: radgranskning pågår\n\n- Senaste POT: 3 407 aktiva poster, SHA-256 `b0815a6c…`; Damned Lies 271 översatta, 834 fuzzy och 2 302 oöversatta. Den fullständiga lokala arbetsfilen matchar POT och har 3 407 översatta, 0 fuzzy och 0 oöversatta poster.\n- Uniknyckel-audit: **2 641 av 3 170** översättningsbara strängar är radgranskade; **529 återstår**. Räknat per unikt msgid från 162 granskade batchkataloger (3 083 batchposter); dubbletter räknas en gång, bildmetadata och två `no-wrap`-kodposter undantas.\n- Hittills har 207 befintliga översättningar rättats och 80 nya svenska översättningar tillkommit. **288 PO-poster ändrade**, inklusive en fuzzy-post där bara fuzzy-statusen togs bort.\n- Batch 209: 13 nya översättningar, 2 rättade befintliga översättningar och 3 fuzzy-poster avfuzzade. Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/7 varningar, samma sju som baslinjen. `msgcmp`, `msgfmt --check --check-format` samt markup-, länk-, platshållar- och radbrytningskontroller godkända.\n- Ingen inskickning till GNOME har gjorts. Batchbevis finns i respektive mapp, senast `batch-209/`.\n\n'''
readme.write_text(newhead+sep+tail,encoding='utf-8')
text=readme.read_text(encoding='utf-8')
if '## Batch 209 — 2026-11-30' not in text:
 text+='''

## Batch 209 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot senaste POT (`b0815a6c…`) och `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Upstream före ändring: 271 översatta, 834 fuzzy, 2 302 oöversatta av 3 407. Lokal arbetsfil efter granskningen: 3 407/0/0.

20 strängar granskades: 13 nya översättningar; 3 fuzzy-rader granskades och avfuzzades. Två fuzzy-texter rättades, en var redan korrekt. Fyra redan översatta rader verifierades utan ändring. Katalogtäckning: 2 641/3 170; 529 återstår.

Validering: batchens l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/7 varningar (samma sju som batch 208). `msgcmp` och `msgfmt --check --check-format` passerar. DocBook-markup, platshållare, länkar, URL:er och radbrytningar matchar. Hunspell-SV-undantagen dokumenteras i batchmappen. GNOME-TM: 4 par tillagda, 3 poster uppdaterade och 13 redan identiska. Ingen GNOME-inskickning.
'''
 readme.write_text(text,encoding='utf-8')
url='https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/'
note=('Senaste POT 3 407 poster; Damned Lies 271/834/2 302; arbetsfil 3 407/0/0. '
'Uniknyckel-audit: 2 641/3 170 granskade; 529 återstår. '
'162 batchkataloger med 3 083 poster; dubbletter avräknade, bildmetadata och två no-wrap-kodposter uteslutna. '
'207 befintliga översättningar rättade och 80 nya tillagda; 288 ändrade PO-poster inklusive en fuzzy-statusändring utan textändring. '
'Batch 209: 13 nya, 2 rättade befintliga texter, 3 fuzzy-poster avfuzzade. '
'Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/7 varningar, samma baslinje. msgcmp, msgfmt, markup-, platshållar-, URL- och länkkontroller godkända. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.')
links=(' [original](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original.po), '
'[granskad](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po), '
'[diff](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff), '
'[rapport](gimp-help/master/dialogs/README.md), '
'[täckningsaudit](gimp-help/master/dialogs/coverage-audit-2026-11-30.json), '
'[kvarvarande nycklar](gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json), '
'[batch 209](gimp-help/master/dialogs/batch-209/README.md)')
changes=288
md=REPORT/'gnome-sv-inventory.md'; lines=md.read_text(encoding='utf-8').splitlines(); pos=[i for i,x in enumerate(lines) if url in x]; assert len(pos)==1
lines[pos[0]]=f'| Dokumentation | Default (71% translated) | [gimp-help — GIMP User Manual]({url}) | master | 271 | 834 | 2302 | Granskning pågår |  | {changes} | Granskning pågår (2026-11-30): {note}{links} |'
md.write_text('\n'.join(lines)+'\n',encoding='utf-8')
hp=REPORT/'gnome-sv-inventory.html'; s=hp.read_text(encoding='utf-8'); row=(f'<tr class="needs-work"><td data-key="type" data-sort="Dokumentation">Dokumentation</td>'
f'<td data-key="category" data-sort="Default (71% translated)">Default (71% translated)</td>'
f'<td data-key="module" data-sort="gimp-help — GIMP User Manual"><a href="{url}">gimp-help — GIMP User Manual</a></td><td data-key="branch" data-sort="master">master</td>'
f'<td data-key="percent" data-sort="8.0%">8.0%</td><td data-key="translated" data-sort="271">271</td><td data-key="fuzzy" data-sort="834">834</td><td data-key="untranslated" data-sort="2302">2302</td><td data-key="total" data-sort="3407">3407</td>'
f'<td data-key="status" data-sort="Granskning pågår">Granskning pågår</td><td data-key="complete" data-sort=""></td><td data-key="changes" data-sort="{changes}">{changes}</td>'
f'<td class="review-cell" data-sort="Granskning pågår · 2026-11-30">Granskning pågår · 2026-11-30<br/><small>{html.escape(note)}</small>'
f'<a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original.po">original</a> · <a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po">granskad</a> · <a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff">diff</a> · '
f'<a href="gimp-help/master/dialogs/README.md">rapport</a> · <a href="gimp-help/master/dialogs/coverage-audit-2026-11-30.json">täckningsaudit</a> · '
f'<a href="gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json">kvarvarande nycklar</a> · <a href="gimp-help/master/dialogs/batch-209/README.md">batch 209</a></td></tr>')
rows=re.findall(r'<tr[^>]*>.*?</tr>',s); matches=[x for x in rows if url in x]; assert len(matches)==1;s=s.replace(matches[0],row,1);hp.write_text(s,encoding='utf-8')
idx=GR/'index.json'; data=json.loads(idx.read_text(encoding='utf-8')); record=next(x for x in data['reviews'] if x.get('path')=='gimp-help/master/dialogs' and x.get('branch')=='master')
record.update({'status':'Granskning pågår','date':'2026-11-30','verified_current_pot':True,'note':note,'change_count':changes,'reviewed_unique_msgids':2641,'remaining_line_review':529,'latest_batch':209,'latest_pot':'latest-2026-11-30.pot'})
idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
shutil.copy2(md,GR/'gnome-sv-inventory.md');shutil.copy2(hp,GR/'gnome-sv-inventory.html')
print(json.dumps({'archive_batch':str(DEST),'reviewed':20,'remaining':529,'changed_po_entries':changes},ensure_ascii=False))
