from __future__ import annotations
import difflib,html,json,re,shutil
from pathlib import Path
ROOT=Path.cwd();B=ROOT/'reviews/gnome-progress/batch-210';ARCH=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations');GR=ARCH/'GNOME-granskning';MOD=GR/'gimp-help/master/dialogs';DEST=MOD/'batch-210';REPORT=Path('/home/yeager/Dokument/ChatGPT/l10n/reports')
work=ROOT/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po';official=B/'latest.sv.po';pot=B/'latest.pot';activity=B/'activity.html'
aud=json.loads((ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-210.json').read_text());assert aud['current_catalog_line_review']['remaining_entries']==509
shutil.copy2(work,MOD/'gimp-help.master.dialogs.sv.reviewed.po');shutil.copy2(official,MOD/'gimp-help.master.dialogs.sv.original-2026-11-30.po')
shutil.copy2(pot,MOD/'gimp-help.master.dialogs.current.pot');shutil.copy2(pot,MOD/'latest-2026-11-30.pot');shutil.copy2(activity,MOD/'activity-latest.html');shutil.copy2(activity,MOD/'latest-activity-2026-11-30.html')
orig=(MOD/'gimp-help.master.dialogs.sv.original.po').read_text(encoding='utf-8').splitlines(True);reviewed=(MOD/'gimp-help.master.dialogs.sv.reviewed.po').read_text(encoding='utf-8').splitlines(True)
with (MOD/'gimp-help.master.dialogs.sv.review.diff').open('w',encoding='utf-8') as f:f.writelines(difflib.unified_diff(orig,reviewed,fromfile='gimp-help.master.dialogs.sv.original.po',tofile='gimp-help.master.dialogs.sv.reviewed.po'))
DEST.mkdir(parents=True,exist_ok=True)
for name in ['README.md','activity.html','latest.pot','latest.sv.po','original.po','reviewed.po','reviewed.diff','keys.txt','reviewed-text.txt','changed-text.txt','format-check.json','hunspell-input.txt','hunspell-unknown.txt','hunspell-sv-undantag.md','l10n-lint-batch.json','l10n-lint-full.json','swedish-tm-check.json','upstream-commit.json','create_batch.py','finalize_batch.py','sync_archive.py']:
 shutil.copy2(B/name,DEST/name)
shutil.copytree(B/'source',DEST/'source',dirs_exist_ok=True)
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-210.json',GR/'gimp-help/master/dialogs/batch-210.json');shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-210.po',GR/'gimp-help/master/dialogs/batch-210.po')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json',MOD/'coverage-audit-2026-11-30.json');shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json',MOD/'unreviewed-keys-2026-11-30.json')
readme=MOD/'README.md';old=readme.read_text(encoding='utf-8');head,sep,tail=old.partition('## Tidigare kataloggranskning');assert sep
newhead='''# GIMP Help — master — dialogs — svenska\n\n## Status 2026-11-30: radgranskning pågår\n\n- Senaste POT: 3 407 aktiva poster, SHA-256 `b0815a6c…`; Damned Lies 271 översatta, 834 fuzzy och 2 302 oöversatta. Den fullständiga lokala arbetsfilen matchar POT och har 3 407 översatta, 0 fuzzy och 0 oöversatta poster.\n- Uniknyckel-audit: **2 661 av 3 170** översättningsbara strängar är radgranskade; **509 återstår**. Räknat per unikt msgid från 163 granskade batchkataloger (3 103 batchposter); dubbletter räknas en gång, bildmetadata och två `no-wrap`-kodposter undantas.\n- Hittills har 211 befintliga översättningar rättats och 92 nya svenska översättningar tillkommit. **304 PO-poster ändrade**, inklusive en fuzzy-statusändring utan textändring.\n- Batch 210: 12 nya översättningar och 4 fuzzy-översättningar rättade/avfuzzade; 4 redan svenska strängar verifierades. Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/7 varningar, oförändrat mot baslinjen. `msgcmp`, `msgfmt --check --check-format` och formatkontroller passerar.\n- Ingen inskickning till GNOME har gjorts. Batchbevis finns i respektive mapp, senast `batch-210/`.\n\n'''
readme.write_text(newhead+sep+tail,encoding='utf-8')
text=readme.read_text(encoding='utf-8')
if '## Batch 210 — 2026-11-30' not in text:
 text+='''

## Batch 210 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs](https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/). Radgranskad mot senaste POT (`b0815a6c…`) och upstream-källor från `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändring: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal fullkatalog 3 407/0/0.

20 rader granskades: 12 nya översättningar, 4 fuzzy-poster rättade och avfuzzade, 4 redan översatta rader verifierade. Täckning: 2 661/3 170; 509 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/7 varningar, samma sju som batch 209. `msgcmp`, `msgfmt --check --check-format`, markup-, platshållar-, länk-, URL- och radbrytningskontroller godkända. Hunspell-SV-undantag redovisas i batchmappen. GNOME-TM: 6 par tillagda, 2 poster uppdaterade och 12 redan identiska. GNOME-inskickning har inte gjorts.
'''
 readme.write_text(text,encoding='utf-8')
url='https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/'
note=('Senaste POT 3 407 poster; Damned Lies 271/834/2 302; arbetsfil 3 407/0/0. '
'Uniknyckel-audit: 2 661/3 170 granskade; 509 återstår. '
'163 batchkataloger med 3 103 poster; dubbletter avräknade, bildmetadata och två no-wrap-kodposter uteslutna. '
'211 befintliga översättningar rättade och 92 nya tillagda; 304 ändrade PO-poster inklusive en fuzzy-statusändring utan textändring. '
'Batch 210: 12 nya, 4 fuzzy-översättningar rättade/avfuzzade, 4 befintliga översättningar verifierade. '
'Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/7 varningar, samma baslinje. msgcmp, msgfmt, markup-, platshållar-, URL- och länkkontroller godkända. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.')
links=(' [original](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original.po), '
'[granskad](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po), '
'[diff](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff), '
'[rapport](gimp-help/master/dialogs/README.md), '
'[täckningsaudit](gimp-help/master/dialogs/coverage-audit-2026-11-30.json), '
'[kvarvarande nycklar](gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json), '
'[batch 210](gimp-help/master/dialogs/batch-210/README.md)')
md=REPORT/'gnome-sv-inventory.md';lines=md.read_text(encoding='utf-8').splitlines();pos=[i for i,x in enumerate(lines) if url in x];assert len(pos)==1
lines[pos[0]]=f'| Dokumentation | Default (71% translated) | [gimp-help — GIMP User Manual]({url}) | master | 271 | 834 | 2302 | Granskning pågår |  | 304 | Granskning pågår (2026-11-30): {note}{links} |';md.write_text('\n'.join(lines)+'\n',encoding='utf-8')
hp=REPORT/'gnome-sv-inventory.html';s=hp.read_text(encoding='utf-8');row=(f'<tr class="needs-work"><td data-key="type" data-sort="Dokumentation">Dokumentation</td><td data-key="category" data-sort="Default (71% translated)">Default (71% translated)</td>'
f'<td data-key="module" data-sort="gimp-help — GIMP User Manual"><a href="{url}">gimp-help — GIMP User Manual</a></td><td data-key="branch" data-sort="master">master</td><td data-key="percent" data-sort="8.0%">8.0%</td>'
f'<td data-key="translated" data-sort="271">271</td><td data-key="fuzzy" data-sort="834">834</td><td data-key="untranslated" data-sort="2302">2302</td><td data-key="total" data-sort="3407">3407</td>'
f'<td data-key="status" data-sort="Granskning pågår">Granskning pågår</td><td data-key="complete" data-sort=""></td><td data-key="changes" data-sort="304">304</td>'
f'<td class="review-cell" data-sort="Granskning pågår · 2026-11-30">Granskning pågår · 2026-11-30<br/><small>{html.escape(note)}</small>'
f'<a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original.po">original</a> · <a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po">granskad</a> · <a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff">diff</a> · <a href="gimp-help/master/dialogs/README.md">rapport</a> · '
f'<a href="gimp-help/master/dialogs/coverage-audit-2026-11-30.json">täckningsaudit</a> · <a href="gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json">kvarvarande nycklar</a> · <a href="gimp-help/master/dialogs/batch-210/README.md">batch 210</a></td></tr>')
rows=re.findall(r'<tr[^>]*>.*?</tr>',s);matches=[x for x in rows if url in x];assert len(matches)==1;s=s.replace(matches[0],row,1);hp.write_text(s,encoding='utf-8')
idx=GR/'index.json';data=json.loads(idx.read_text(encoding='utf-8'));record=next(x for x in data['reviews'] if x.get('path')=='gimp-help/master/dialogs' and x.get('branch')=='master')
record.update({'status':'Granskning pågår','date':'2026-11-30','verified_current_pot':True,'note':note,'change_count':304,'reviewed_unique_msgids':2661,'remaining_line_review':509,'latest_batch':210,'latest_pot':'latest-2026-11-30.pot'});idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
shutil.copy2(md,GR/'gnome-sv-inventory.md');shutil.copy2(hp,GR/'gnome-sv-inventory.html')
print(json.dumps({'archive_batch':str(DEST),'coverage':'2661/3170','remaining':509,'changes':304},ensure_ascii=False))
