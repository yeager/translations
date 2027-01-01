from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'original.po'))
changes=[]
focus=polib.POFile();focus.metadata=po.metadata
for e in po:
 if e.obsolete:continue
 a,b=e.msgid,e.msgstr
 t=b
 if a.strip() in ('cp myfile.pot myfile.pot.orig','msguntypot -o myfile.pot.orig -n myfile.pot *.po','rm -rf myfile.pot.orig po_fridge'):
  t=t.replace('minfil.pot','myfile.pot')
 if a.startswith('At this point, the typo fix fuzzied all the translations'):
  t='Nu har rättningen av stavfelet markerat alla översättningar som fuzzy. Den här olyckliga ändringen är den enda skillnaden mellan PO-filerna i huvudkatalogen och filerna i po_fridge. Så här löser du detta.'
 if a.strip()=='- Discard fuzzy translation, restore the ones from the fridge.':
  t='- Kasta bort de fuzzy-markerade översättningarna och återställ dem från po_fridge.'
 if a.startswith("You're done. The typo was eradicated from msgstr"):
  t='Du är klar. Stavfelet har tagits bort från msgstr i både dina POT- och PO-filer, och PO-filerna har inte markerats som fuzzy under processen. Dina översättare älskar dig redan.'
 if a.startswith('In split mode, B<po4a> builds a temporary compendium'):
  t=t.replace('som oklar','som fuzzy').replace('När översättaren har klargjort översättningen','När översättaren har tagit bort fuzzy-markeringen')
 if a.startswith('Despite its name, this tool is not part of the gettext tool suite.'):
  t=t.replace('ett slumpmässigt Perl-skript','ett Perl-skript')
 if a.strip()=='HOW TO USE IT':
  t='HUR MAN ANVÄNDER DET'
 if t!=b:
  assert not e.fuzzy,a[:80]
  changes.append({'source':a,'context':e.msgctxt,'before':b,'translation':t})
  e.msgstr=t
  focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=a,msgstr=t))
assert len(changes)==9,len(changes)
po.save(str(p/'submitted.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['translation'] for c in changes)+'\n')
