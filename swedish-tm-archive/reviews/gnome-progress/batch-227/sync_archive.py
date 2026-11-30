from pathlib import Path
import shutil,json,difflib,re,html
ROOT=Path.cwd();B=ROOT/'reviews/gnome-progress/batch-227'
ARCH=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations');GR=ARCH/'GNOME-granskning';MOD=GR/'gimp-help/master/dialogs';DEST=MOD/'batch-227';REPORT=Path('/home/yeager/Dokument/ChatGPT/l10n/reports')
URL='https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/';work=ROOT/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po'
audit=json.loads((ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-227.json').read_text());DEST.mkdir(parents=True,exist_ok=True)
for p in B.iterdir():
 if p.name=='sync_archive.py':continue
 target=DEST/p.name
 if p.is_dir():shutil.copytree(p,target,dirs_exist_ok=True)
 else:shutil.copy2(p,target)
shutil.copy2(B/'latest.sv.po',MOD/'gimp-help.master.dialogs.sv.original-2026-11-30-batch-227.po')
shutil.copy2(work,MOD/'gimp-help.master.dialogs.sv.reviewed.po')
shutil.copy2(B/'latest.pot',MOD/'gimp-help.master.dialogs.current.pot')
shutil.copy2(B/'latest.pot',MOD/'latest-2026-11-30.pot')
shutil.copy2(B/'activity.html',MOD/'activity-latest.html')
shutil.copy2(B/'activity.html',MOD/'latest-activity-2026-11-30.html')
for src,dst in [(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-227.json',MOD/'batch-227.json'),(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-227.po',MOD/'batch-227.po'),(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json',MOD/'coverage-audit-2026-11-30.json'),(ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json',MOD/'unreviewed-keys-2026-11-30.json')]:shutil.copy2(src,dst)
base=MOD/'gimp-help.master.dialogs.sv.original.po'
(MOD/'gimp-help.master.dialogs.sv.review.diff').write_text(''.join(difflib.unified_diff(base.read_text(encoding='utf-8').splitlines(True),work.read_text(encoding='utf-8').splitlines(True),fromfile=base.name,tofile='gimp-help.master.dialogs.sv.reviewed.po')),encoding='utf-8')
summary=('POT: 3 407 poster, SHA-256 b0815a6c…; Damned Lies: 271 översatta, 834 fuzzy och 2 302 oöversatta. '
'Lokal arbetskatalog: 3 407/0/0. Radgranskning: 3 001/3 170 unika strängar; 169 återstår. '
'Hittills 283 befintliga översättningar rättade och 264 nya svenska översättningar; 561 PO-poster ändrade. '
'Batch 227: 20 granskade, 19 nya översättningar och 1 befintlig rättelse; inga fuzzy-poster. Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. '
'msgcmp och formatkontroller godkända. Hunspell-undantag dokumenterade. msgfmt --check väntar tills hela modulen är klar. Ingen GNOME-inskickning.')
links=(' [original](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original-2026-11-30-batch-227.po), '
'[granskad](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po), [diff](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff), '
'[rapport](gimp-help/master/dialogs/README.md), [täckningsaudit](gimp-help/master/dialogs/coverage-audit-2026-11-30.json), '
'[kvarvarande nycklar](gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json), [batch 227](gimp-help/master/dialogs/batch-227/README.md)')
# Update the module report while retaining all previous batch records.
rp=MOD/'README.md';old=rp.read_text(encoding='utf-8');head,sep,tail=old.partition('## Tidigare kataloggranskning');assert sep
newhead='''# GIMP Help — master — dialogs — svenska

## Status 2026-11-30: radgranskning pågår

- Senaste POT har 3 407 aktiva poster, SHA-256 b0815a6c…; Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta. Den fullständiga lokala arbetsfilen matchar POT: 3 407/0/0.
- Uniknyckel-audit: **3 001 av 3 170** översättningsbara strängar är radgranskade; **169 återstår**. Dubbletter räknas en gång; bildmetadata och två no-wrap-kodposter undantas.
- Hittills har **283 befintliga översättningar rättats** och **264 nya svenska översättningar tillkommit**. Totalt **561 PO-poster ändrade**.
- Batch 227: 20 strängar granskades; 19 nya översättningar tillkom och en befintlig rättades. Inga fuzzy-poster. Batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. msgcmp och formatkontroller passerar. msgfmt --check körs när modulen är klar.
- Ingen inskickning till GNOME har gjorts. Senaste batchunderlag finns i batch-227/.

'''
tail=re.sub(r'\n## Batch 227 — 2026-11-30\n.*?(?=\n## Batch |\Z)','',tail,flags=re.S)
rp.write_text(newhead+sep+tail+f'''\n\n## Batch 227 — 2026-11-30

GNOME-katalog: [{URL}]({URL}). Radgranskad mot senaste POT (`b0815a6c…`), svensk PO och GNOME/gimp-help master ({audit['upstream_commit']}). Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta av 3 407; lokal arbetsfil matchar med 3 407/0/0.

20 unika strängar granskades. 19 oöversatta strängar fylldes i. En befintlig översättning ändrades från ”slingor” till den etablerade GIMP-termen ”banor”. Ingen fuzzy-post fanns. Täckning: **3 001/3 170**, 169 återstår.

Validering: batch-l10n-lint 0 fel/0 varningar; full katalog 0 fel/6 varningar. `msgcmp`, DocBook-markup, platshållare, URL:er och radbrytningar godkända. Hunspell-undantag dokumenterade. 20/20 källsträngar matchar den uppdaterade GNOME-TM:n. `msgfmt --check` körs när hela modulen är granskad. Ingen GNOME-inskickning.
''',encoding='utf-8')
# Update local Markdown inventory row.
md=REPORT/'gnome-sv-inventory.md';rows=md.read_text(encoding='utf-8').splitlines();p=[i for i,x in enumerate(rows) if URL in x];assert len(p)==1
rows[p[0]]=f'| Dokumentation | Default (71% translated) | [gimp-help — GIMP User Manual]({URL}) | master | 271 | 834 | 2302 | Granskning pågår |  | 561 | Granskning pågår (2026-11-30): {summary}{links} |';md.write_text('\n'.join(rows)+'\n',encoding='utf-8')
# Update the corresponding HTML row, keeping the table sortable.
hp=REPORT/'gnome-sv-inventory.html';s=hp.read_text(encoding='utf-8');matches=[x for x in re.findall(r'<tr[^>]*>.*?</tr>',s) if URL in x];assert len(matches)==1
row=(f'<tr class="needs-work"><td data-key="type" data-sort="Dokumentation">Dokumentation</td><td data-key="category" data-sort="Default (71% translated)">Default (71% translated)</td>'
f'<td data-key="module" data-sort="gimp-help — GIMP User Manual"><a href="{URL}">gimp-help — GIMP User Manual</a></td><td data-key="branch" data-sort="master">master</td><td data-key="percent" data-sort="8.0%">8.0%</td>'
f'<td data-key="translated" data-sort="271">271</td><td data-key="fuzzy" data-sort="834">834</td><td data-key="untranslated" data-sort="2302">2302</td><td data-key="total" data-sort="3407">3407</td>'
f'<td data-key="status" data-sort="Granskning pågår">Granskning pågår</td><td data-key="complete" data-sort=""></td><td data-key="changes" data-sort="561">561</td>'
f'<td class="review-cell" data-sort="Granskning pågår · 2026-11-30">Granskning pågår · 2026-11-30<br/><small>{html.escape(summary)}</small>'
f'<a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original-2026-11-30-batch-227.po">original</a> · <a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed.po">granskad</a> · <a href="gimp-help/master/dialogs/gimp-help.master.dialogs.sv.review.diff">diff</a> · <a href="gimp-help/master/dialogs/README.md">rapport</a> · '
f'<a href="gimp-help/master/dialogs/coverage-audit-2026-11-30.json">täckningsaudit</a> · <a href="gimp-help/master/dialogs/unreviewed-keys-2026-11-30.json">kvarvarande nycklar</a> · <a href="gimp-help/master/dialogs/batch-227/README.md">batch 227</a></td></tr>')
s=s.replace(matches[0],row,1);hp.write_text(s,encoding='utf-8')
# Archive dashboard data and report copies.
idx=GR/'index.json';data=json.loads(idx.read_text());rec=next(x for x in data['reviews'] if x.get('path')=='gimp-help/master/dialogs' and x.get('branch')=='master');rec.update({'status':'Granskning pågår','date':'2026-11-30','verified_current_pot':True,'note':summary,'change_count':561,'reviewed_unique_msgids':3001,'remaining_line_review':169,'latest_batch':227,'latest_pot':'latest-2026-11-30.pot'});idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
shutil.copy2(md,GR/'gnome-sv-inventory.md');shutil.copy2(hp,GR/'gnome-sv-inventory.html')
print(json.dumps({'archive':str(DEST),'reviewed':'3001/3170','remaining':169,'total_changes':561},ensure_ascii=False))
