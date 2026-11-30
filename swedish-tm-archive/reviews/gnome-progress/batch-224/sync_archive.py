from pathlib import Path
import json,shutil,difflib,html,re
ROOT=Path.cwd(); B=ROOT/'reviews/gnome-progress/batch-224'
ARCH=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations')
GR=ARCH/'GNOME-granskning'; MOD=GR/'gimp-help/master/dialogs'; DEST=MOD/'batch-224'
REPORT=Path('/home/yeager/Dokument/ChatGPT/l10n/reports')
URL='https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/'
work=ROOT/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po'
audit=json.loads((ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-224.json').read_text())
DEST.mkdir(parents=True,exist_ok=True)
for p in B.iterdir():
 if p.name=='sync_archive.py': continue
 target=DEST/p.name
 if p.is_dir(): shutil.copytree(p,target,dirs_exist_ok=True)
 else: shutil.copy2(p,target)
shutil.copy2(B/'latest.sv.po',MOD/'gimp-help.master.dialogs.sv.original-2026-11-30-batch-224.po')
shutil.copy2(work,MOD/'gimp-help.master.dialogs.sv.reviewed.po')
shutil.copy2(B/'latest.pot',MOD/'gimp-help.master.dialogs.current.pot')
shutil.copy2(B/'latest.pot',MOD/'latest-2026-11-30.pot')
shutil.copy2(B/'activity.html',MOD/'activity-latest.html')
shutil.copy2(B/'activity.html',MOD/'latest-activity-2026-11-30.html')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-224.json',MOD/'batch-224.json')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-224.po',MOD/'batch-224.po')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json',MOD/'coverage-audit-2026-11-30.json')
shutil.copy2(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json',MOD/'unreviewed-keys-2026-11-30.json')
base=MOD/'gimp-help.master.dialogs.sv.original.po'
(MOD/'gimp-help.master.dialogs.sv.review.diff').write_text(''.join(difflib.unified_diff(base.read_text(encoding='utf-8').splitlines(True),work.read_text(encoding='utf-8').splitlines(True),fromfile=base.name,tofile='gimp-help.master.dialogs.sv.reviewed.po')),encoding='utf-8')
summary=('Aktuell POT: 3 407 poster, SHA-256 b0815a6c…; Damned Lies: 271 översatta, 834 fuzzy och 2 302 oöversatta. '
'Lokal arbetskatalog: 3 407/0/0. Radgranskning: 2 941/3 170 unika strängar; 229 återstår. '
'Hittills 277 befintliga översättningar rättade och 231 nya översättningar; 521 PO-poster ändrade. '
'Batch 224: 20 granskade, 1 rättelse. Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. '
'msgcmp, markup, platshållare, URL:er och radbrytningar godkända. Hunspell-undantag dokumenterade. msgfmt --check väntar tills hela modulen är klar. Ingen GNOME-inskickning.')
links=(' [original](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original-2026-11-30-batch-224.po), '
'[granskad](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po), '
'[diff](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff), '
'[rapport](gimp-help/master/dialogs/README.md), '
'[täckningsaudit](gimp-help/master/dialogs/coverage-audit-2026-11-30.json), '
'[kvarvarande nycklar](gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json), '
'[batch 224](gimp-help/master/dialogs/batch-224/README.md)')
rp=MOD/'README.md'; old=rp.read_text(encoding='utf-8'); head,sep,tail=old.partition('## Tidigare kataloggranskning'); assert sep
newhead=f'''# GIMP Help — master — dialogs — svenska

## Status 2026-11-30: radgranskning pågår

- Senaste POT har 3 407 aktiva poster, SHA-256 b0815a6c…; Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta. Den fullständiga lokala arbetsfilen matchar POT: 3 407/0/0.
- Uniknyckel-audit: **2 941 av 3 170** översättningsbara strängar är radgranskade; **229 återstår**. Dubbletter räknas en gång; bildmetadata och två no-wrap-kodposter undantas.
- Hittills har **277 befintliga översättningar rättats** och **231 nya svenska översättningar tillkommit**. Totalt **521 PO-poster ändrade**.
- Batch 224: 20 strängar granskades; en befintlig översättning rättades. Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. msgcmp och formatkontroller passerar. msgfmt --check körs när modulen är klar.
- Ingen inskickning till GNOME har gjorts. Senaste batchunderlag finns i batch-224/.

'''
tail=re.sub(r'\n## Batch 224 — 2026-11-30\n.*?(?=\n## Batch |\Z)','',tail,flags=re.S)
rp.write_text(newhead+sep+tail+f'''

## Batch 224 — 2026-11-30

GNOME-katalog: [{URL}]({URL}). Radgranskad mot senaste POT (b0815a6c…), aktuell svensk PO och GNOME/gimp-help master ({audit['upstream_commit']}). Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil matchar med 3 407/0/0.

20 unika kösträngar granskades. En befintlig översättning rättades: formuleringen om C-exportens kommentarskryssruta gjordes entydig. Inga nya översättningar. Täckning: **2 941/3 170**, 229 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. msgcmp, DocBook-markup, platshållare, URL:er och radbrytningar godkända. Hunspell-undantag dokumenterade. 20/20 källsträngar matchade TM efter att den rättade posten uppdaterats. msgfmt --check skjuts upp tills hela modulen är granskad. Ingen GNOME-inskickning.
''',encoding='utf-8')
md=REPORT/'gnome-sv-inventory.md'; rows=md.read_text(encoding='utf-8').splitlines(); pos=[i for i,x in enumerate(rows) if URL in x]; assert len(pos)==1
rows[pos[0]]=f'| Dokumentation | Default (71% translated) | [gimp-help — GIMP User Manual]({URL}) | master | 271 | 834 | 2302 | Granskning pågår |  | 521 | Granskning pågår (2026-11-30): {summary}{links} |'
md.write_text('\n'.join(rows)+'\n',encoding='utf-8')
hp=REPORT/'gnome-sv-inventory.html'; s=hp.read_text(encoding='utf-8'); matches=[x for x in re.findall(r'<tr[^>]*>.*?</tr>',s) if URL in x]; assert len(matches)==1
row=(f'<tr class="needs-work"><td data-key="type" data-sort="Dokumentation">Dokumentation</td><td data-key="category" data-sort="Default (71% translated)">Default (71% translated)</td>'
 f'<td data-key="module" data-sort="gimp-help — GIMP User Manual"><a href="{URL}">gimp-help — GIMP User Manual</a></td><td data-key="branch" data-sort="master">master</td><td data-key="percent" data-sort="8.0%">8.0%</td>'
 f'<td data-key="translated" data-sort="271">271</td><td data-key="fuzzy" data-sort="834">834</td><td data-key="untranslated" data-sort="2302">2302</td><td data-key="total" data-sort="3407">3407</td>'
 f'<td data-key="status" data-sort="Granskning pågår">Granskning pågår</td><td data-key="complete" data-sort=""></td><td data-key="changes" data-sort="521">521</td>'
 f'<td class="review-cell" data-sort="Granskning pågår · 2026-11-30">Granskning pågår · 2026-11-30<br/><small>{html.escape(summary)}</small>'
 f'<a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original-2026-11-30-batch-224.po">original</a> · <a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po">granskad</a> · <a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff">diff</a> · <a href="gimp-help/master/dialogs/README.md">rapport</a> · '
 f'<a href="gimp-help/master/dialogs/coverage-audit-2026-11-30.json">täckningsaudit</a> · <a href="gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json">kvarvarande nycklar</a> · <a href="gimp-help/master/dialogs/batch-224/README.md">batch 224</a></td></tr>')
s=s.replace(matches[0],row,1); hp.write_text(s,encoding='utf-8')
idx=GR/'index.json'; data=json.loads(idx.read_text()); rec=next(x for x in data['reviews'] if x.get('path')=='gimp-help/master/dialogs' and x.get('branch')=='master'); rec.update({'status':'Granskning pågår','date':'2026-11-30','verified_current_pot':True,'note':summary,'change_count':521,'reviewed_unique_msgids':2941,'remaining_line_review':229,'latest_batch':224,'latest_pot':'latest-2026-11-30.pot'}); idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
shutil.copy2(md,GR/'gnome-sv-inventory.md'); shutil.copy2(hp,GR/'gnome-sv-inventory.html')
print(json.dumps({'archive_batch':str(DEST),'remaining':229,'reviewed':'2941/3170','changes':521},ensure_ascii=False))
