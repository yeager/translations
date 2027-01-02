from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
802:[('driva oss vidare mot att minska den tillit som krävs till de olika delarna och deltagarna i alla F-Droids processer','minska hur mycket man behöver lita på de olika delarna och deltagarna i F-Droids processer')],
804:[('annan kod som kunde innehålla angreppen','annan kod som kunde utnyttja sårbarheter')],
827:[('visa nätfiskefrågor','visa nätfiskeuppmaningar')],
857:[('har vi låtit dem vara öppna utan validering','har vi tillåtit dem utan validering')],
889:[('därefter ha släppts med öppen källkod','därefter ha fått öppen källkod som svar på det')],
894:[('byta vapen med de övre knapparna','byta vapen med handkontrollens axelknappar')]
}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,rs in replacements.items():
 e=po[i]; before=e.msgstr
 for a,b in rs:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=e.msgstr))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
