from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-translation-guide-review-20261231/website-docs.sv.po'))
rules={
1987:[('en [ombyggare]','en [tjänst för ombyggen]')],
1988:[('en enkel installation som vem som helst kan göra och som kontinuerligt kontrollerar','en lösning som vem som helst enkelt kan installera och som kontinuerligt kontrollerar')],
1993:[('en server med Debian stable och som är konfigurerad','en server med stabila Debian, konfigurerad')],
1995:[('utgåvekanaler','utgivningskanaler')],
2006:[('Ommärkta byggen','Varumärkesanpassade byggen')],
2008:[('märkas om','anpassas till ett annat varumärke')],
2015:[('Tillgångar:','Resursfiler:')],
2026:[('Skicka med båda tills','Skicka med båda filerna tills')],
2028:[('målet i _gradle_','målet för _gradle_')],
2030:[('Med Gradles byggvarianter','Med Gradles byggvarianter')]
}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if before==e.msgstr: continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(1986,len(p))),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
