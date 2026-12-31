from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-1650-1749-20261231/website-posts.sv.po'))
rules={1757: [['enhetens wifi', 'enhetens Wi-Fi']], 1786: [['tillgänglig till 88 %', 'tillgänglig 88 % av tiden']], 1787: [['tillgänglig till 64 %', 'tillgänglig 64 % av tiden']], 1788: [['svarstider för ping', 'svarstider vid pingning']]}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if e.msgstr==before:continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-posts.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(1750,1850)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
