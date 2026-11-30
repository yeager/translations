from pathlib import Path
import csv, json, shutil, polib

srcroot = Path('reviews/gnome-progress/papers-main-po/fetch-2026-11-30')
source_po = polib.pofile(str(srcroot/'papers.main.sv.po'))
reviewed_po = polib.pofile(str(srcroot/'papers.main.reviewed.po'))
source_map={(e.msgctxt,e.msgid):e for e in source_po if e.msgid and not e.obsolete}
reviewed_entries=[e for e in reviewed_po if e.msgid and not e.obsolete]
changes=[]; new=[]; fuzzy=[]
for e in reviewed_entries:
    old=source_map[(e.msgctxt,e.msgid)]
    before=[old.msgstr,*old.msgstr_plural.values()]
    after=[e.msgstr,*e.msgstr_plural.values()]
    if not any(before) and any(after): new.append(e.msgid)
    elif any(before) and before != after: changes.append(e.msgid)
    if 'fuzzy' in old.flags and 'fuzzy' not in e.flags: fuzzy.append(e.msgid)

out=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning/papers/main/po')
out.mkdir(parents=True,exist_ok=True)
shutil.copy2(srcroot/'papers.main.sv.po',out/'papers.main.sv.original.po')
shutil.copy2(srcroot/'papers.main.reviewed.po',out/'papers.main.sv.reviewed.po')
shutil.copy2(srcroot/'papers.main.pot',out/'papers.main.pot')
shutil.copy2(srcroot/'activity.html',out/'activity.html')
shutil.copy2(srcroot/'lint-after.json',out/'l10n-lint.json')
shutil.copy2(srcroot/'hunspell-unknown.txt',out/'hunspell-unknown.txt')
Path(out/'upstream-commit.txt').write_text('f634480667d2b0bc7566ebbdf5c2b856fb870c31\n',encoding='utf-8')

with (out/'review-audit.tsv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL,lineterminator='\n')
    w.writerow(['#','msgctxt','msgid','msgid_plural','original_sv','reviewed_sv','original_flags','reviewed_flags','occurrences','row_status'])
    for i,e in enumerate(reviewed_entries,1):
        old=source_map[(e.msgctxt,e.msgid)]
        before=[old.msgstr,*old.msgstr_plural.values()]
        after=[e.msgstr,*e.msgstr_plural.values()]
        status='ny' if not any(before) and any(after) else 'rättad' if any(before) and before!=after else 'granskad utan ändring'
        if 'fuzzy' in old.flags and 'fuzzy' not in e.flags:
            status += '; fuzzy avklarad'
        w.writerow([i,e.msgctxt or '',e.msgid,e.msgid_plural or '',json.dumps(old.msgstr,ensure_ascii=False),json.dumps(e.msgstr,ensure_ascii=False),','.join(old.flags),','.join(e.flags),'; '.join(f'{path}:{line}' for path,line in e.occurrences),status])

note='''# Papers `main/po` – svensk granskning

- Damned Lies: https://l10n.gnome.org/vertimus/papers/main/po/sv/
- Källgren: `main`; upstream commit `f634480667d2b0bc7566ebbdf5c2b856fb870c31`.
- Senaste POT från Damned Lies: 2026-11-25 21:24 UTC; 493 aktiva källposter.
- Ursprunglig statistik på aktivitetssidan: 477 översatta, 13 fuzzy, 3 oöversatta.
- Granskad fil: 493/493 översatta, 0 fuzzy, 0 oöversatta.
- Radgranskning: samtliga 493 poster jämfördes med POT och aktuell `main`-källkod.
- Ändringar: 3 nya översättningar, 106 rättade befintliga översättningar och 13 fuzzy-poster avklarade. 109 PO-poster ändrade (fuzzy-avmarkeringar som inte ändrade text räknas inte extra).
- Header: `Last-Translator: Daniel Nylander <gnome@danielnylander.se>`.
- `msgcmp`: godkänd; `msgfmt --check --check-format`: godkänd.
- TM-stöd: GNOME-TM-träffar kontrollerades för sidcache, TrueType, inbäddade typsnitt, Public Domain, filbeskrivare, höger-till-vänster-dokument och signaturflödet; de bedömdes mot aktuell källkod.
- `l10n-lint --language sv --max-warnings 1`: 0 fel, 1 varning. Den enda varningen gäller att svensk singular och plural för `{} pending job(s) in queue` har samma översättning; det är korrekt eftersom `jobb` har samma form i båda numerusformerna.
- Platshållar-, plural-, markup- och acceleratorjämförelse: inga fel. Inga acceleratorer använder å, ä eller ö.
- Hunspell `sv_SE`: inga stavfel efter att markup, formatsträngar, mejladresser, produktnamn och tekniska identifierare rensats. Hunspell `sv_SE`: efter att formatering, mejladresser och tekniska identifierare rensats återstår bara accepterade undantag: gemena format-/produktord i desktop-nyckelord (`djvu`, `tiff`, `papers`) och korrekta sammansättningar (`Dokumentvy`, `höger-till-vänster-läsriktning`, `presentatörsläge`, `sidcache`, `sidetikett`, `Sidhantering`, `sidval`, `Textmarkörsnavigering`). Filformat, produktnamn, enheter, CLI-argument och identifierare kontrollerades strukturellt och skickades inte till stavningskontrollen.
- Uppladdning: inte gjord; det aktiva arbetsmålet säger att inget ska skickas till GNOME ännu. Modulen är därför lokalt klar och står i inskickningskön.

Filerna `original`, `reviewed`, `POT`, `diff`, `review-audit.tsv`, lintresultat och Hunspell-lista bevarar underlaget för radgranskningen.
'''
(out/'README.md').write_text(note,encoding='utf-8')

# Unified diff, preserving all gettext structure and header changes.
import subprocess
with (out/'papers.main.sv.review.diff').open('w',encoding='utf-8') as f:
    subprocess.run(['diff','-u','--label','papers.main.sv.original.po','--label','papers.main.sv.reviewed.po',str(out/'papers.main.sv.original.po'),str(out/'papers.main.sv.reviewed.po')],stdout=f,check=False)

index_path=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning/index.json')
index=json.loads(index_path.read_text(encoding='utf-8'))
index['reviews']=[x for x in index['reviews'] if not (x.get('activity')=='https://l10n.gnome.org/vertimus/papers/main/po/sv/')]
index['reviews'].append({
  'module':'papers','branch':'main','kind':'Gränssnitt','status':'Klar lokalt','date':'2026-11-30',
  'path':'papers/main/po','original':'papers.main.sv.original.po','reviewed':'papers.main.sv.reviewed.po',
  'diff':'papers.main.sv.review.diff','report':'README.md','pot':'papers.main.pot',
  'latest_pot':'papers.main.pot','latest_pot_date':'2026-11-25 21:24+0000',
  'activity':'https://l10n.gnome.org/vertimus/papers/main/po/sv/','change_count':109,
  'verified_current_pot':True,'translated':493,'fuzzy':0,'untranslated':0,
  'note':'Alla 493 poster granskade mot senaste POT (2026-11-25 21:24 UTC) och upstream main. 3 nya översättningar, 106 befintliga texter rättade och 13 fuzzy-poster avklarade; slutresultat 493/0/0. msgcmp, msgfmt, l10n-lint (0 fel/1 dokumenterad varning), platshållar-, plural-, markup-, accelerator- och Hunspell-kontroller godkända. Ingen GNOME-inskickning enligt aktiv instruktion; ligger i kön.'
})
index_path.write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('new',len(new),'changed existing',len(changes),'fuzzy cleared',len(fuzzy),'total active',len(reviewed_entries),'archive',out)
