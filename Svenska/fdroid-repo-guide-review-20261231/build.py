from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-security-model-review-20261231/website-docs.sv.po'))
rules={
1742:[('av alla slags personer','av många olika personer'),('Dessa data levereras till slut','Dessa uppgifter levereras till sist')],
1743:[('och bildinläsning avstängd','med bildinläsning avstängd')],
1744:[('injicering av CSS, HTML eller JavaScript','injektion av CSS, HTML eller JavaScript')],
1745:[('filtrerar texterna genom','filtrerar texterna med')],
1757:[('Skapa ett F-Droid-appförråd','Skapa ett appförråd för F-Droid')],
1767:[('de ”skelettfiler” för metadata som saknas','grundläggande metadatafiler för dem som saknas')],
1771:[('överföra den till','överföra katalogen till')],
1773:[('ett lokalt demonstrationsförråd','ett lokalt testförråd')],
1776:[('Då får `fdroid`-verktyget','Då får verktyget `fdroid`')],
1778:[('frågar det efter sökvägen','frågar verktyget efter sökvägen')],
1783:[('länkar till en relaterad wiki','länkar till en tillhörande wiki')],
1785:[('och kan heta vad du vill, som standard heter den','och kan heta vad du vill. Som standard heter den')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(1736,1786)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
