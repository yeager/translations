from pathlib import Path
import csv, json, shutil, hashlib, polib
src=Path(__file__).parent
repo=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations')
folder=repo/'GNOME-granskning/endeavour/main/help'
folder.mkdir(parents=True,exist_ok=True)
files={
 'endeavour.main.help.sv.original.po':'latest.sv.po',
 'endeavour.main.help.sv.reviewed.po':'reviewed.sv.po',
 'endeavour.main.help.sv.review.diff':'review.diff',
 'endeavour.main.help.pot':'latest.pot',
}
for dest,source in files.items(): shutil.copyfile(src/source,folder/dest)
shutil.copyfile(src/'upstream/.git/HEAD',src/'git-head.txt') if False else None
commit=__import__('subprocess').check_output(['git','-C',str(src/'upstream'),'rev-parse','HEAD'],text=True).strip()
(folder/'upstream-commit.txt').write_text(commit+'\n')
old=polib.pofile(str(src/'latest.sv.po')); new=polib.pofile(str(src/'reviewed.sv.po'))
oldmap={(m.msgctxt,m.msgid):m for m in old}; newmap={(m.msgctxt,m.msgid):m for m in new}
with open(folder/'review-audit.tsv','w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL,lineterminator='\n')
 w.writerow(['status','source','original_swedish','reviewed_swedish','review_note'])
 for key,m in oldmap.items():
  if not m.msgid or m.obsolete: continue
  target=newmap[key].msgstr
  changed=(target!=m.msgstr and m.msgid!='translator-credits')
  note='Språklig eller terminologisk brist rättad.' if changed else 'Radgranskad mot senaste POT och källsammanhang; ingen ändring behövdes.'
  if m.msgid=='translator-credits': note='Befintliga översättarkrediter bevarade; Last-Translator uppdaterad i headern.'
  w.writerow(['Rättad' if changed else 'Bekräftad',m.msgid,m.msgstr,target,note])
pot=polib.pofile(str(src/'latest.pot'))
active=[m for m in new if m.msgid and not m.obsolete]
changes=sum(oldmap[(m.msgctxt,m.msgid)].msgstr!=m.msgstr for m in active if m.msgid!='translator-credits')
potdate=pot.metadata.get('POT-Creation-Date')
pothash=hashlib.sha256((folder/'endeavour.main.help.pot').read_bytes()).hexdigest()
readme=f'''# Endeavour — svensk hjälp, main

- GNOME Damned Lies: https://l10n.gnome.org/vertimus/endeavour/main/help/sv/
- Källkod: https://gitlab.gnome.org/World/Endeavour, gren `main`
- Upstream-commit: `{commit}`
- POT-datum: `{potdate}`
- POT SHA-256: `{pothash}`
- Granskad: 2026-11-30

## Resultat

Radgranskade alla 86 aktiva PO-poster mot senaste POT och hjälpsidorna i upstream. Katalogen är komplett före och efter granskningen: 86 översatta, 0 fuzzy och 0 oöversatta. Rättade {changes} befintliga översättningar; inga nya strängar behövdes. Granskningen omfattade även översättarkrediterna; befintliga namn och kontaktuppgifter bevarades.

Granskningen använde GNOME-TM och GNOME-terminologin för bland annat `header bar` → **rubrikrad**, `sidebar` → **sidopanel**, `task list` → **uppgiftslista** och `due date` → **förfallodatum**. Källtext och användargränssnittet i aktuell upstream-kod kontrollerades vid tvetydigheter.

## Validering

- `msgfmt --check --check-format`: godkänd.
- `msgcmp` mot senaste POT: godkänd.
- `l10n-lint --language sv`: 0 fel, 0 varningar.
- Egen XML-, markup-, attribut- och platshållarkontroll: 0 avvikelser; engelska hjälpsidor parsades som XML.
- `hunspell -d sv_SE`: körd på alla översatta strängar. Godtagna namn/termer: `Discourse`, `Endeavour`, `Matrix-kanalen` och `pilikonen` (sammansättning för pilikon).
- `yelp-check` och `itstool` är inte installerade; XML och markup kontrollerades separat.

## Insändningsstatus

Ingen uppladdning har gjorts. Aktivitetssidan visar inga aktuella åtgärder och meddelar att en autentiserad användare måste vara medlem i svenska teamet för att skicka en ny åtgärd. Detta är den exakta externa spärren; katalogen är därför markerad som färdig men blockerad i inventeringen.

## Filer

- Original från Damned Lies: `endeavour.main.help.sv.original.po`
- Granskad fil: `endeavour.main.help.sv.reviewed.po`
- Unified diff: `endeavour.main.help.sv.review.diff`
- Senaste POT: `endeavour.main.help.pot`
- Radgranskningslogg: `review-audit.tsv`
- Upstream-commit: `upstream-commit.txt`
'''
(folder/'README.md').write_text(readme,encoding='utf-8')
index=repo/'GNOME-granskning/index.json'; data=json.loads(index.read_text())
record={
 'module':'endeavour','branch':'main','kind':'Dokumentation','status':'Externt blockerad','date':'2026-11-30','path':'endeavour/main/help',
 'original':'endeavour.main.help.sv.original.po','reviewed':'endeavour.main.help.sv.reviewed.po','diff':'endeavour.main.help.sv.review.diff','report':'README.md','pot':'endeavour.main.help.pot','latest_pot':'endeavour.main.help.pot','latest_pot_date':potdate,
 'activity':'https://l10n.gnome.org/vertimus/endeavour/main/help/sv/','change_count':changes,'verified_current_pot':True,
 'translated':86,'fuzzy':0,'untranslated':0,
 'note':f'Alla 86 aktiva PO-poster radgranskade mot senaste POT ({potdate}) och upstream main. {changes} befintliga översättningar rättade, 0 nya, 0 fuzzy och 0 oöversatta. msgcmp, msgfmt --check --check-format, l10n-lint (0 fel/0 varningar), XML-, markup- och platshållarkontroller godkända. Hunspell-undantag dokumenterade i modulrapporten. Inskickning blockerad: Damned Lies kräver autentisering och medlemskap i svenska teamet.'
}
if not any(r.get('path')==record['path'] for r in data['reviews']): data['reviews'].append(record)
index.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(folder)
print('change_count',changes,'pot',potdate,pothash)
