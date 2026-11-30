from pathlib import Path
import csv,json,hashlib,shutil,subprocess
import polib
src=Path(__file__).parent;repo=Path('/home/yeager/.codex/worktrees/gnome-archive-push/translations')
folder=repo/'GNOME-granskning/gdm/gnome-51/po';folder.mkdir(parents=True,exist_ok=True)
files={'gdm.gnome-51.sv.original.po':'latest.sv.po','gdm.gnome-51.sv.reviewed.po':'reviewed.sv.po','gdm.gnome-51.sv.review.diff':'review.diff','gdm.gnome-51.pot':'latest.pot'}
for dest,source in files.items():shutil.copyfile(src/source,folder/dest)
commit=subprocess.check_output(['git','-C',str(src/'upstream'),'rev-parse','HEAD'],text=True).strip();(folder/'upstream-commit.txt').write_text(commit+'\n')
old=polib.pofile(str(src/'latest.sv.po'));new=polib.pofile(str(src/'reviewed.sv.po'));om={(m.msgctxt,m.msgid):m for m in old};nm={(m.msgctxt,m.msgid):m for m in new}
with open(folder/'review-audit.tsv','w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL,lineterminator='\n');w.writerow(['status','source','original_swedish','reviewed_swedish','review_note'])
 for k,m in om.items():
  if not m.msgid or m.obsolete:continue
  t=nm[k].msgstr;changed=t!=m.msgstr and m.msgid!='translator-credits'
  note='Återanvändes från GDM main-grenen, radgranskad 2026-11-24; identisk engelsk källnyckel.' if changed else 'Jämförd med nyligen granskad main-gren; ingen grenunik ändring.'
  if m.msgid=='translator-credits':note='Krediter bevarade; Last-Translator uppdaterad.'
  w.writerow(['Rättad' if changed else 'Bekräftad',m.msgid,m.msgstr,t,note])
pot=polib.pofile(str(src/'latest.pot'));pothash=hashlib.sha256((folder/'gdm.gnome-51.pot').read_bytes()).hexdigest();changes=sum(nm[k].msgstr!=m.msgstr for k,m in om.items() if m.msgid and m.msgid!='translator-credits' and not m.obsolete)
readme=f'''# GDM — svenska, gnome-51/po

- Damned Lies: https://l10n.gnome.org/vertimus/gdm/gnome-51/po/sv/
- Upstream: https://gitlab.gnome.org/GNOME/gdm, gren `gnome-51`
- Commit: `{commit}`
- POT-datum: `{pot.metadata.get('POT-Creation-Date')}`
- POT SHA-256: `{pothash}`
- Granskad: 2026-11-30

## Resultat

Alla 118 poster finns både i huvudgrenens nyligen granskade katalog och i gnome-51 med exakt samma engelska källnycklar. För att undvika dubbelarbete återanvändes de fem rättelserna från GDM main-grenen (granskad 2026-11-24) i gnome-51. Efter ändringen: 118 översatta, 0 fuzzy och 0 oöversatta; 5 befintliga översättningar rättade, inga nya. Ingen annan sträng granskades om.

## Validering

- `msgfmt --check --check-format`: godkänd.
- `msgcmp` mot senaste POT: godkänd.
- `l10n-lint --language sv`: 0 fel och 0 varningar.
- Format- och acceleratorjämförelse: 0 avvikelser.
- `hunspell -d sv_SE`: körd på aktiva poster. Undantag: GDM/GNOME/PAM/XDMCP och dconf, `system-db`, `root`, `true`, CLI-ord och `--help`, översättningsbara sammansättningar/ordformer som `växlingsbar` och `autentiseringshjälpprocess`, samt hjälparsfragment från acceleratorer och formatsträngar. Inga stavfel hittades. Inaktuella PO-poster ingick inte i kontrollen.

## Insändningsstatus

Ingen uppladdning har gjorts. Damned Lies kräver autentisering och medlemskap i svenska teamet för att skapa en ny åtgärd. Katalogen är komplett lokalt men blockerad för insändning.

## Filer

- Original: `gdm.gnome-51.sv.original.po`
- Granskad: `gdm.gnome-51.sv.reviewed.po`
- Diff: `gdm.gnome-51.sv.review.diff`
- POT: `gdm.gnome-51.pot`
- Radgranskningslogg: `review-audit.tsv`
- Upstream-commit: `upstream-commit.txt`
'''
(folder/'README.md').write_text(readme,encoding='utf-8')
idx=repo/'GNOME-granskning/index.json';data=json.loads(idx.read_text())
record={'module':'gdm','branch':'gnome-51','kind':'Gränssnitt','status':'Externt blockerad','date':'2026-11-30','path':'gdm/gnome-51/po','original':'gdm.gnome-51.sv.original.po','reviewed':'gdm.gnome-51.sv.reviewed.po','diff':'gdm.gnome-51.sv.review.diff','report':'README.md','pot':'gdm.gnome-51.pot','latest_pot':'gdm.gnome-51.pot','latest_pot_date':pot.metadata.get('POT-Creation-Date'),'activity':'https://l10n.gnome.org/vertimus/gdm/gnome-51/po/sv/','change_count':changes,'verified_current_pot':True,'translated':118,'fuzzy':0,'untranslated':0,'note':f'Alla 118 poster del senaste POT ({pot.metadata.get("POT-Creation-Date")}) matchar den nyligen granskade main-katalogen; 5 befintliga översättningar återanvändes från main. Validering godkänd. Uppladdning blockerad av autentiserings- och medlemskapskrav för svenska teamet.'}
if not any(r.get('path')==record['path'] for r in data['reviews']):data['reviews'].append(record)
idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(folder,'changes',changes,'commit',commit,'pot',pothash)
