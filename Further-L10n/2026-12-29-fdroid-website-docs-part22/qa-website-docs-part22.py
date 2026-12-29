import polib,re,collections,subprocess,json
from pathlib import Path
p=polib.pofile('website-docs-sv-part22.po')
q=polib.pofile('website-docs-en.po');q[:]=q[:1040]
for i,(e,s) in enumerate(zip(q,p)):
 e.msgstr=s.msgstr;e.flags=s.flags
 for label,pat in [('code',chr(96)+r'[^'+chr(96)+r']+'+chr(96)),('links',r'\]\(([^)]+)\)'),('urls',r'https?://[^\s<>'+chr(96)+r'\])]+'),('liquid',r'{[{%][\s\S]*?[%}]}')]:
  a,b=collections.Counter(re.findall(pat,e.msgid)),collections.Counter(re.findall(pat,e.msgstr))
  if a!=b:print('DIFF',i,label,list((a-b).elements())[:2],list((b-a).elements())[:2])
q.metadata=p.metadata;q.save('website-docs-part22-qa.po')
r=subprocess.run(['l10n-lint','--format','json','website-docs-part22-qa.po'],capture_output=True,text=True)
Path('website-docs-part22-lint-translated.out').write_text(r.stdout)
j=json.loads(r.stdout);print('Lint',j['errors'],j['warnings'])
for x in j['issues']:
 if x['severity'] in ('error','warning'):print(x['rule'],x['context'][:65])
