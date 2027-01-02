from pathlib import Path
import polib,re,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
with (p/'text.txt').open('w') as f:
 for e in po:
  if e.obsolete or not e.msgid:continue
  t=e.msgstr
  t=re.sub(r'```[\s\S]*?```',' ',t)
  t=re.sub(r'`[^`\n]*`',' ',t)
  t=re.sub(r'https?://[^\s<>"\)]+',' ',t)
  t=re.sub(r'\{[%{].*?[%}]\}',' ',t)
  t=re.sub(r'<[^>]+>',' ',t)
  f.write(t+'\n')
print(len(po),'entries')
