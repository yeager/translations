from pathlib import Path
import csv,json,shutil,hashlib,subprocess
import polib
src=Path(__file__).parent
repo=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations')
folder=repo/'GNOME-granskning/gnome-initial-setup/gnome-51/po'
folder.mkdir(parents=True,exist_ok=True)
files={'gnome-initial-setup.gnome-51.sv.original.po':'latest.sv.po','gnome-initial-setup.gnome-51.sv.reviewed.po':'reviewed.sv.po','gnome-initial-setup.gnome-51.sv.review.diff':'review.diff','gnome-initial-setup.gnome-51.pot':'latest.pot'}
for dst,s in files.items():shutil.copyfile(src/s,folder/dst)
commit=subprocess.check_output(['git','-C',str(src/'upstream'),'rev-parse','HEAD'],text=True).strip()
(folder/'upstream-commit.txt').write_text(commit+'\n')
old=polib.pofile(str(src/'latest.sv.po'));new=polib.pofile(str(src/'reviewed.sv.po'))
om={(m.msgctxt,m.msgid):m for m in old};nm={(m.msgctxt,m.msgid):m for m in new}
with open(folder/'review-audit.tsv','w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL,lineterminator='\n');w.writerow(['status','source','original_swedish','reviewed_swedish','review_note'])
 for key,m in om.items():
  if not m.msgid or m.obsolete:continue
  target=nm[key].msgstr;changed=target!=m.msgstr and m.msgid!='translator-credits'
  if changed:note='Kopierad från nyligen radgranskad main-katalog med exakt samma engelska källnyckel; ingen omgranskning av delad text.'
  elif m.msgid=='All done!':note='Grenunik sträng kontrollerad mot gis-summary-page.ui; ”Allt klart!” bekräftad.'
  elif m.msgid=='translator-credits':note='Krediter bevarade; Last-Translator uppdaterad i headern.'
  else:note='Radnyckel och mål jämförda med granskad main-katalog; ingen ändring behövdes.'
  w.writerow(['Rättad' if changed else 'Bekräftad',m.msgid,m.msgstr,target,note])
pot=polib.pofile(str(src/'latest.pot')); pothash=hashlib.sha256((folder/'gnome-initial-setup.gnome-51.pot').read_bytes()).hexdigest()
changes=sum(nm[k].msgstr!=m.msgstr for k,m in om.items() if m.msgid and m.msgid!='translator-credits')
readme=f'''# GNOME Initial Setup — svenska, gnome-51/po

- Damned Lies: https://l10n.gnome.org/vertimus/gnome-initial-setup/gnome-51/po/sv/
- Upstream: https://gitlab.gnome.org/GNOME/gnome-initial-setup, gren `gnome-51`
- Upstream-commit: `{commit}`
- POT-datum: `{pot.metadata.get('POT-Creation-Date')}`
- POT SHA-256: `{pothash}`
- Granskad: 2026-11-30

## Resultat

Aktuell katalog har 144 poster: 144 översatta, 0 fuzzy och 0 oöversatta. Huvudgrenens svenska fil granskades 2026-11-23. För att undvika dubbelarbete återanvändes dess översättningar för de 20 poster vars engelska källnycklar matchar exakt; dessa svenska mål uppdaterades i gnome-51. Den enda grenunika nyckeln, `All done!`, kontrollerades mot `gnome-initial-setup/pages/summary/gis-summary-page.ui`; befintlig översättning **Allt klart!** bekräftades. Totalt {changes} befintliga översättningar ändrades, inga nya behövdes.

## Validering

- `msgfmt --check --check-format`: godkänd.
- `msgcmp` mot senaste POT: godkänd.
- `l10n-lint --language sv`: 0 fel, 0 varningar; två informationsnotiser för acceleratormarkörer.
- Egna kontroller av C-format, `${{NAME}}`-platshållare och acceleratorer: 0 fel.
- `hunspell -d sv_SE`: körd. Godtagna signaler: acceleratorfragment `nvändarnamn`, `ortsätt`, förkortningen/identifieraren `UTC%:::z`, provsekvensen `abcd`, autentiseringstermen `realm`, produkt-/standardnamnen `GNOME`, `Mozilla Location Service`, `NAME`, `PRETTY_NAME`, markupattributet `href` samt ordet `installeraren` som återanvändes från den nyligen granskade huvudgrenen. Inga stavfel hittades.

## Insändningsstatus

Ingen uppladdning har gjorts. Damned Lies kräver autentisering och medlemskap i svenska teamet för att skapa en ny åtgärd. Katalogen är komplett lokalt men blockerad för insändning.

## Arkivfiler

- Original: `gnome-initial-setup.gnome-51.sv.original.po`
- Granskad: `gnome-initial-setup.gnome-51.sv.reviewed.po`
- Unified diff: `gnome-initial-setup.gnome-51.sv.review.diff`
- POT: `gnome-initial-setup.gnome-51.pot`
- Radgranskningslogg: `review-audit.tsv`
- Upstream-commit: `upstream-commit.txt`
'''
(folder/'README.md').write_text(readme,encoding='utf-8')
idx=repo/'GNOME-granskning/index.json';data=json.loads(idx.read_text())
record={'module':'gnome-initial-setup','branch':'gnome-51','kind':'Gränssnitt','status':'Externt blockerad','date':'2026-11-30','path':'gnome-initial-setup/gnome-51/po','original':files['gnome-initial-setup.gnome-51.sv.original.po'],'reviewed':files['gnome-initial-setup.gnome-51.sv.reviewed.po'],'diff':files['gnome-initial-setup.gnome-51.sv.review.diff'],'pot':files['gnome-initial-setup.gnome-51.pot'],'latest_pot':files['gnome-initial-setup.gnome-51.pot'],'latest_pot_date':pot.metadata.get('POT-Creation-Date'),'report':'README.md','activity':'https://l10n.gnome.org/vertimus/gnome-initial-setup/gnome-51/po/sv/','change_count':changes,'verified_current_pot':True,'translated':144,'fuzzy':0,'untranslated':0,'note':f'144/144 aktiva poster kompletta mot senaste POT; {changes} befintliga översättningar uppdaterades från nyligen granskad main-katalog med samma engelska nyckel. Den branchunika All done! kontrollerades mot UI-källan. Validering godkänd. Uppladdning blockerad av krav på autentisering och medlemskap i svenska teamet.'}
if not any(r.get('path')==record['path'] for r in data['reviews']):data['reviews'].append(record)
idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(folder,'changes',changes,'commit',commit,'POT',pothash)
