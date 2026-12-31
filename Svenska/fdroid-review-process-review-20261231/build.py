from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-packaging-guide-review-20261231/website-docs.sv.po'))
rules={
1850:[('hämtas den angivna incheckningen `commit`','checkas den angivna revisionen `commit` ut')],
1892:[('med etiketten `New App`','med meddelandet `New App`')],
1898:[('passar för inkludering','uppfyller kraven för att tas med'),('för att den ska passa','för att uppfylla kraven')],
1901:[('erkänd licens för fri programvara eller OSI-licens','erkänd licens för fri programvara eller OSI-godkänd licens')],
1905:[('binärblock','binära datablobbar')],
1907:[('oföränderliga tjänster eller appar','tjänster eller appar som inte går att ändra')],
1913:[('än körarna kan erbjuda','än CI-körarna kan erbjuda')],
1919:[('F-Droids huvudbyggserver','F-Droids centrala byggserver')],
1935:[('kallas det distributören','kallas det nedströms (downstream)'),('kallas i resten av dokumentet originalutvecklarna','kallas i resten av dokumentet uppströms (upstream)')]
}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(1886,1936)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
