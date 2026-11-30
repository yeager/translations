from pathlib import Path
import json, shutil, difflib, hashlib, html, re
ROOT=Path.cwd(); B=ROOT/'reviews/gnome-progress/batch-222'
ARCH=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations')
GR=ARCH/'GNOME-granskning'; MOD=GR/'gimp-help/master/dialogs'; DEST=MOD/'batch-222'
REPORT=Path('/home/yeager/Dokument/ChatGPT/l10n/reports')
URL='https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/'
work=ROOT/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po'
original=B/'latest.sv.po'; pot=B/'latest.pot'; activity=B/'activity.html'
aud=json.loads((ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-222.json').read_text())
assert aud['current_catalog_line_review']['reviewed_entries']==2901 and aud['current_catalog_line_review']['remaining_entries']==269
DEST.mkdir(parents=True,exist_ok=True)
for p in B.iterdir():
    if p.name=='sync_archive.py': continue
    target=DEST/p.name
    if p.is_dir(): shutil.copytree(p,target,dirs_exist_ok=True)
    else: shutil.copy2(p,target)
shutil.copy2(original,MOD/'gimp-help.master.dialogs.sv.original-2026-11-30-batch-222.po')
shutil.copy2(work,MOD/'gimp-help.master.dialogs.sv.reviewed.po')
shutil.copy2(pot,MOD/'gimp-help.master.dialogs.current.pot')
shutil.copy2(pot,MOD/'latest-2026-11-30.pot')
shutil.copy2(activity,MOD/'activity-latest.html')
shutil.copy2(activity,MOD/'latest-activity-2026-11-30.html')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-222.json',MOD/'batch-222.json')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-222.po',MOD/'batch-222.po')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json',MOD/'coverage-audit-2026-11-30.json')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json',MOD/'unreviewed-keys-2026-11-30.json')
base=MOD/'gimp-help.master.dialogs.sv.original.po'
assert base.exists()
orig=base.read_text(encoding='utf-8').splitlines(True); reviewed=work.read_text(encoding='utf-8').splitlines(True)
(MOD/'gimp-help.master.dialogs.sv.review.diff').write_text(''.join(difflib.unified_diff(orig,reviewed,fromfile=base.name,tofile='gimp-help.master.dialogs.sv.reviewed.po')),encoding='utf-8')
summary=('Aktuell POT: 3 407 poster, SHA-256 b0815a6c…; Damned Lies: 271 översatta, 834 fuzzy och 2 302 oöversatta. '
         'Lokal arbetskatalog: 3 407/0/0. Radgranskning: 2 901/3 170 unika strängar; 269 återstår. '
         'Hittills 276 befintliga översättningar rättade och 231 nya översättningar; 520 PO-poster ändrade. '
         'Batch 222: 20 strängar granskades, 0 nya översättningar och 4 befintliga översättningar rättades (två retroaktiva följdjusteringar). '
         'Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. msgcmp, markup, platshållare, URL:er och radbrytningar godkända. '
         'Hunspell-undantag dokumenterade. msgfmt --check väntar tills hela modulen är klar. Ingen GNOME-inskickning.')
links=(' [original](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original-2026-11-30-batch-222.po), '
       '[granskad](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po), '
       '[diff](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff), '
       '[rapport](gimp-help/master/dialogs/README.md), '
       '[täckningsaudit](gimp-help/master/dialogs/coverage-audit-2026-11-30.json), '
       '[kvarvarande nycklar](gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json), '
       '[batch 222](gimp-help/master/dialogs/batch-222/README.md)')
readme=MOD/'README.md'; old=readme.read_text(encoding='utf-8'); head,sep,tail=old.partition('## Tidigare kataloggranskning'); assert sep
newhead=f'''# GIMP Help — master — dialogs — svenska

## Status 2026-11-30: radgranskning pågår

- Senaste POT har 3 407 aktiva poster, SHA-256 b0815a6c…; Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta. Den fullständiga lokala arbetsfilen matchar POT: 3 407/0/0.
- Uniknyckel-audit: **2 901 av 3 170** översättningsbara strängar är radgranskade; **269 återstår**. Dubbletter räknas en gång; bildmetadata och två no-wrap-kodposter undantas.
- Hittills har **276 befintliga översättningar rättats** och **231 nya svenska översättningar tillkommit**. Totalt **520 PO-poster ändrade**.
- Batch 222: 20 strängar granskades, 0 nya översättningar och 4 befintliga översättningar rättades. Pure html blev Vanlig HTML; två penselalternativ fick idiomatisk svensk interpunktion och hänvisningen till HTML-valet synkades. Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. msgcmp och formatkontroller passerar. msgfmt --check körs när modulen är klar.
- Ingen inskickning till GNOME har gjorts. Senaste batchunderlag finns i batch-222/.

'''
tail=re.sub(r'\n## Batch 222 — 2026-11-30\n.*?(?=\n## Batch |\Z)','',tail,flags=re.S)
readme.write_text(newhead+sep+tail+f'''

## Batch 222 — 2026-11-30

GNOME-katalog: [{URL}]({URL}). Radgranskad mot senaste POT (b0815a6c…), svensk PO och källkod i GNOME/gimp-help master ({aud['upstream_commit']}). Damned Lies: 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil matchar POT med 3 407/0/0.

20 unika kösträngar granskades; inga nya översättningar behövdes. Två kösträngar rättades. Två tidigare granskade strängar rättades retroaktivt och en hänvisning i löptext synkades. Totalt 4 befintliga översättningar ändrades. Täckning: **2 901/3 170**, 269 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. msgcmp, DocBook-markup, platshållare, URL:er och radbrytningar godkända. Hunspell-SV-undantag dokumenterade. 20/20 exakta källträffar i GNOME-TM; TMX parsades. msgfmt --check skjuts upp tills hela modulen är granskad. Ingen GNOME-inskickning.
''',encoding='utf-8')
md=REPORT/'gnome-sv-inventory.md'; rows=md.read_text(encoding='utf-8').splitlines(); pos=[i for i,x in enumerate(rows) if URL in x]; assert len(pos)==1,pos
rows[pos[0]]=f'| Dokumentation | Default (71% translated) | [gimp-help — GIMP User Manual]({URL}) | master | 271 | 834 | 2302 | Granskning pågår |  | 520 | Granskning pågår (2026-11-30): {summary}{links} |'
md.write_text('\n'.join(rows)+'\n',encoding='utf-8')
hp=REPORT/'gnome-sv-inventory.html'; text=hp.read_text(encoding='utf-8'); table_rows=re.findall(r'<tr[^>]*>.*?</tr>',text); match=[x for x in table_rows if URL in x]; assert len(match)==1
row=(f'<tr class="needs-work"><td data-key="type" data-sort="Dokumentation">Dokumentation</td><td data-key="category" data-sort="Default (71% translated)">Default (71% translated)</td>'
 f'<td data-key="module" data-sort="gimp-help — GIMP User Manual"><a href="{URL}">gimp-help — GIMP User Manual</a></td><td data-key="branch" data-sort="master">master</td><td data-key="percent" data-sort="8.0%">8.0%</td>'
 f'<td data-key="translated" data-sort="271">271</td><td data-key="fuzzy" data-sort="834">834</td><td data-key="untranslated" data-sort="2302">2302</td><td data-key="total" data-sort="3407">3407</td>'
 f'<td data-key="status" data-sort="Granskning pågår">Granskning pågår</td><td data-key="complete" data-sort=""></td><td data-key="changes" data-sort="520">520</td>'
 f'<td class="review-cell" data-sort="Granskning pågår · 2026-11-30">Granskning pågår · 2026-11-30<br/><small>{html.escape(summary)}</small>'
 f'<a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original-2026-11-30-batch-222.po">original</a> · <a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po">granskad</a> · <a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff">diff</a> · <a href="gimp-help/master/dialogs/README.md">rapport</a> · '
 f'<a href="gimp-help/master/dialogs/coverage-audit-2026-11-30.json">täckningsaudit</a> · <a href="gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json">kvarvarande nycklar</a> · <a href="gimp-help/master/dialogs/batch-222/README.md">batch 222</a></td></tr>')
text=text.replace(match[0],row,1); hp.write_text(text,encoding='utf-8')
idx=GR/'index.json'; data=json.loads(idx.read_text(encoding='utf-8')); rec=next(x for x in data['reviews'] if x.get('path')=='gimp-help/master/dialogs' and x.get('branch')=='master')
rec.update({'status':'Granskning pågår','date':'2026-11-30','verified_current_pot':True,'note':summary,'change_count':520,'reviewed_unique_msgids':2901,'remaining_line_review':269,'latest_batch':222,'latest_pot':'latest-2026-11-30.pot'})
idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
shutil.copy2(md,GR/'gnome-sv-inventory.md'); shutil.copy2(hp,GR/'gnome-sv-inventory.html')
print(json.dumps({'archive_batch':str(DEST),'remaining':269,'reviewed':'2901/3170','change_count':520},ensure_ascii=False))
