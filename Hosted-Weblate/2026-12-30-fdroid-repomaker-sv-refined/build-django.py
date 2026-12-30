import polib,re
from pathlib import Path
from html.parser import HTMLParser
p=Path(__file__).resolve().parent
src=polib.pofile(str(p/'source-django.po'))
rows=dict(line.rstrip('\n').split('\t',1) for line in (p/'django-sv.tsv').read_text().splitlines())
assert set(map(int,rows))==set(range(len(src)))
pattern=r'%\([^)]+\)[a-z]|%[a-z]'
for i,e in enumerate(src):
 t=rows[str(i)]
 assert sorted(re.findall(pattern,e.msgid))==sorted(re.findall(pattern,t)),(i,e.msgid,t)
 assert re.findall(r'<[^>]+>',e.msgid)==re.findall(r'<[^>]+>',t),(i,e.msgid,t)
 e.msgstr=t;e.flags=[f for f in e.flags if f!='fuzzy']
 if e.msgid_plural:
  assert i==132
  e.msgstr='';e.msgstr_plural={0:'Du har <span>%(app_count)s app</span> i arkivet. Dela det!',1:'Du har <span>%(app_count)s appar</span> i arkivet. Dela det!'}
src.save(str(p/'repomaker-django.sv.po'))
