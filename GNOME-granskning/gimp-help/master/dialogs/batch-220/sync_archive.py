from __future__ import annotations
import difflib, html, json, re, shutil
from pathlib import Path
ROOT=Path.cwd(); B=ROOT/'reviews/gnome-progress/batch-220'
ARCH=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations')
GR=ARCH/'GNOME-granskning'; MOD=GR/'gimp-help/master/dialogs'; DEST=MOD/'batch-220'
REPORT=Path('/home/yeager/Dokument/ChatGPT/l10n/reports')
work=ROOT/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po'
official=B/'latest.sv.po'; pot=B/'latest.pot'; activity=B/'activity.html'
aud=json.loads((ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-220.json').read_text())
assert aud['current_catalog_line_review']['reviewed_entries']==2861 and aud['current_catalog_line_review']['remaining_entries']==309
# Save current component snapshot and its complete local review.
shutil.copy2(work,MOD/'gimp-help.master.dialogs.sv.reviewed.po')
shutil.copy2(official,MOD/'gimp-help.master.dialogs.sv.original-2026-11-30-batch-220.po')
shutil.copy2(pot,MOD/'gimp-help.master.dialogs.current.pot')
shutil.copy2(pot,MOD/'latest-2026-11-30.pot')
shutil.copy2(activity,MOD/'activity-latest.html')
shutil.copy2(activity,MOD/'latest-activity-2026-11-30.html')
base=MOD/'gimp-help.master.dialogs.sv.original.po'
assert base.exists(), 'Initial Damned Lies PO snapshot missing'
orig=base.read_text(encoding='utf-8').splitlines(True)
reviewed=(MOD/'gimp-help.master.dialogs.sv.reviewed.po').read_text(encoding='utf-8').splitlines(True)
with (MOD/'gimp-help.master.dialogs.sv.review.diff').open('w',encoding='utf-8') as f:
    f.writelines(difflib.unified_diff(orig,reviewed,fromfile=base.name,tofile='gimp-help.master.dialogs.sv.reviewed.po'))
DEST.mkdir(parents=True,exist_ok=True)
for name in ['README.md','activity.html','latest.pot','latest.sv.po','original.po','reviewed.po','reviewed.diff','keys.txt','reviewed-text.txt','changed-text.txt','format-check.json','hunspell-input.txt','hunspell-unknown.txt','hunspell-sv-undantag.md','l10n-lint-batch.json','l10n-lint-full.json','swedish-tm-check.json','upstream-commit.json','sync_archive.py','source-files.txt','upstream-branch.json']:
    shutil.copy2(B/name,DEST/name)
shutil.copytree(B/'source',DEST/'source',dirs_exist_ok=True)
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-220.json',MOD/'batch-220.json')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-220.po',MOD/'batch-220.po')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json',MOD/'coverage-audit-2026-11-30.json')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json',MOD/'unreviewed-keys-2026-11-30.json')

url='https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/'
summary=('Senaste POT: 3 407 poster, SHA-256 `b0815a6c…`; Damned Lies 271 översatta, 834 fuzzy och 2 302 oöversatta. '
         'Den lokala arbetsfilen matchar POT: 3 407 översatta, 0 fuzzy och 0 oöversatta. '
         'Radgranskning: 2 861/3 170 unika strängar; 309 återstår. '
         'Hittills 266 befintliga översättningar rättade och 205 nya översättningar; 478 PO-poster ändrade totalt, varav en tidigare ändring endast avfuzzade en oförändrad text. '
         '173 batchkataloger och 3 303 batchposter; dubletter räknas en gång och bildmetadata samt två no-wrap-kodposter undantas. '
         'Batch 220: 14 tomma strängar översattes, 5 fuzzy-poster avfuzzades och 2 fuzzy-översättningar korrigerades; 1 korrekt text behölls. Totalt ändrades 19 PO-poster. Termen Color tag rättades till färgtagg. '
         'Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar, samma antal som batch 219. `msgcmp`, markuptaggar, platshållare, URL:er, radbrytningar och acceleratorer kontrollerade. '
         '`msgfmt --check` körs när hela modulen är klar. Hunspell-undantag dokumenterade. TM-importen uppdaterade den generella Color tag-posten; de övriga 19 batchposterna matchade redan. Ingen GNOME-inskickning.')
links=(' [original](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original.po), '
       '[granskad](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po), '
       '[diff](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff), '
       '[rapport](gimp-help/master/dialogs/README.md), '
       '[täckningsaudit](gimp-help/master/dialogs/coverage-audit-2026-11-30.json), '
       '[kvarvarande nycklar](gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json), '
       '[batch 220](gimp-help/master/dialogs/batch-220/README.md)')
readme=MOD/'README.md'; old=readme.read_text(encoding='utf-8'); head,sep,tail=old.partition('## Tidigare kataloggranskning'); assert sep
newhead=f'''# GIMP Help — master — dialogs — svenska

## Status 2026-11-30: radgranskning pågår

- Senaste POT har 3 407 aktiva poster, SHA-256 `b0815a6c…`; Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta. Den fullständiga lokala arbetsfilen matchar POT: 3 407/0/0.
- Uniknyckel-audit: **2 861 av 3 170** översättningsbara strängar är radgranskade; **309 återstår**. Räknat per unikt msgid; dubbletter räknas en gång, bildmetadata och två `no-wrap`-kodposter undantas.
- Hittills har **266 befintliga översättningar rättats** och **205 nya svenska översättningar tillkommit**. Totalt **478 PO-poster ändrade**, där en tidigare ändring enbart avfuzzade en oförändrad text.
- Batch 220: 14 tomma strängar översattes, 5 fuzzy-poster avfuzzades och 2 fuzzy-översättningar korrigerades; 1 korrekt text behölls. Totalt ändrades 19 PO-poster. Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar, samma antal som batch 219. `msgcmp` och formatkontroller passerar. `msgfmt --check` körs när modulen är klar.
- Ingen inskickning till GNOME har gjorts. Batchbevis finns i respektive mapp, senast `batch-220/`.

'''
old=tail
old=re.sub(r'\n## Batch 220 — 2026-11-30\n.*?(?=\n## Batch |\Z)','',old,flags=re.S)
readme.write_text(newhead+sep+old+f'''

## Batch 220 — 2026-11-30

GNOME-katalog: [gimp-help/master/dialogs]({url}). Radgranskad mot aktuell POT (`b0815a6c…`) och källkod i `GNOME/gimp-help` commit `f9e0d91edf99c901a6e61ca793f6c9216cd38fc3`. Damned Lies före ändringen: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil 3 407/0/0.

20 rader granskades: 14 tomma strängar översattes; 5 fuzzy-poster avfuzzades, varav 2 översättningar korrigerades; 1 korrekt befintlig översättning behölls. Totalt ändrades 19 PO-poster. Terminologin för “Color tag” uppdaterades till “färgtagg”. Täckning: 2 861/3 170; 309 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar/0 info; full katalog 0 fel/6 varningar, samma antal som batch 219. `msgcmp`, markup-, platshållar-, URL-, radbrytnings- och acceleratorjämförelser godkända. `msgfmt --check` skjuts upp tills hela modulen är färdig. Hunspell-SV-undantag dokumenterade. GNOME-TM: alla 20 källsträngar hade exakta träffar; TM-importen uppdaterade den generella Color tag-posten; 19 batchposter matchade redan. Ingen GNOME-inskickning.
''',encoding='utf-8')

# Update the local Markdown and HTML inventory row, then copy both into the archive.
md=REPORT/'gnome-sv-inventory.md'; lines=md.read_text(encoding='utf-8').splitlines(); positions=[i for i,row in enumerate(lines) if url in row]; assert len(positions)==1
lines[positions[0]]=f'| Dokumentation | Default (71% translated) | [gimp-help — GIMP User Manual]({url}) | master | 271 | 834 | 2302 | Granskning pågår |  | 478 | Granskning pågår (2026-11-30): {summary}{links} |'
md.write_text('\n'.join(lines)+'\n',encoding='utf-8')
hp=REPORT/'gnome-sv-inventory.html'; s=hp.read_text(encoding='utf-8')
row=(f'<tr class="needs-work"><td data-key="type" data-sort="Dokumentation">Dokumentation</td><td data-key="category" data-sort="Default (71% translated)">Default (71% translated)</td>'
 f'<td data-key="module" data-sort="gimp-help — GIMP User Manual"><a href="{url}">gimp-help — GIMP User Manual</a></td><td data-key="branch" data-sort="master">master</td><td data-key="percent" data-sort="8.0%">8.0%</td>'
 f'<td data-key="translated" data-sort="271">271</td><td data-key="fuzzy" data-sort="834">834</td><td data-key="untranslated" data-sort="2302">2302</td><td data-key="total" data-sort="3407">3407</td>'
 f'<td data-key="status" data-sort="Granskning pågår">Granskning pågår</td><td data-key="complete" data-sort=""></td><td data-key="changes" data-sort="478">478</td>'
 f'<td class="review-cell" data-sort="Granskning pågår · 2026-11-30">Granskning pågår · 2026-11-30<br/><small>{html.escape(summary)}</small>'
 f'<a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original.po">original</a> · <a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po">granskad</a> · <a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff">diff</a> · <a href="gimp-help/master/dialogs/README.md">rapport</a> · '
 f'<a href="gimp-help/master/dialogs/coverage-audit-2026-11-30.json">täckningsaudit</a> · <a href="gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json">kvarvarande nycklar</a> · <a href="gimp-help/master/dialogs/batch-220/README.md">batch 220</a></td></tr>')
rows=re.findall(r'<tr[^>]*>.*?</tr>',s); matches=[x for x in rows if url in x]; assert len(matches)==1
s=s.replace(matches[0],row,1); hp.write_text(s,encoding='utf-8')
idx=GR/'index.json'; data=json.loads(idx.read_text(encoding='utf-8')); rec=next(x for x in data['reviews'] if x.get('path')=='gimp-help/master/dialogs' and x.get('branch')=='master')
rec.update({'status':'Granskning pågår','date':'2026-11-30','verified_current_pot':True,'note':summary,'change_count':478,'reviewed_unique_msgids':2861,'remaining_line_review':309,'latest_batch':220,'latest_pot':'latest-2026-11-30.pot'})
idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
shutil.copy2(md,GR/'gnome-sv-inventory.md'); shutil.copy2(hp,GR/'gnome-sv-inventory.html')
print(json.dumps({'archive_batch':str(DEST),'reviewed':'2861/3170','remaining':309,'changed_entries_total':478},ensure_ascii=False))
