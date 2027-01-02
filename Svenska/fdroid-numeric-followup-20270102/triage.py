from pathlib import Path
import json,polib,bisect,re
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
lines=[e.linenum for e in po]
issues=json.loads((p.parent/'fdroid-posts-full-qa-20270102/lint.json').read_text())['issues']
def numbers(s):
 s=re.sub(r'https?://[^\s<>"\)]+|\{%.*?%\}|\{\{.*?\}\}','',s)
 return set(re.findall(r'\d+(?:[.,]\d+)*',s))
out=[]
for x in issues:
 if x['rule']!='numeric-mismatch':continue
 i=bisect.bisect_right(lines,x['line'])-1;e=po[i]
 out.append({'entry_index':i,'source_numbers':sorted(numbers(e.msgid)),'target_numbers':sorted(numbers(e.msgstr)),'note':'Compare in context; dates, number words, formatting and URLs can cause false positives.'})
(p/'triage.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Numeric candidates',len(out))
