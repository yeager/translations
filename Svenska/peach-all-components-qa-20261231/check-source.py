import polib,re,json,collections
from pathlib import Path
p=Path(__file__).parent
issues=[];count=0
def variables(s):return sorted(re.findall(r'\{\{[^{}]+\}\}|\$\{[^{}]+\}',s))
for f in sorted((p/'files').glob('*.po')):
 for e in polib.pofile(str(f)):
  if e.obsolete:continue
  count+=1
  if variables(e.msgid)!=variables(e.msgstr):issues.append(dict(component=f.stem,key=e.msgctxt,kind='interpolation',source=e.msgid,sv=e.msgstr))
  if re.search(r'[\u4e00-\u9fff]',e.msgstr):issues.append(dict(component=f.stem,key=e.msgctxt,kind='han',source=e.msgid,sv=e.msgstr))
(p/'source-issues.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
print('Checked',count,collections.Counter(i['kind'] for i in issues))
for i in issues[:8]:print(i['component'],i['key'],i['kind'],repr(i['sv'][:90]))
