import json,polib,re,collections,pathlib,subprocess
jobs=[
 ('helixscreen','helixscreen','helixscreen-helixscreen-argos-protected-draft.json'),
 ('meadowboard','web','meadowboard-web-argos-icu-draft.json'),
 ('openhangar','openhangar','openhangar-openhangar-complete-draft.json')]
report={}
def tokens(s):
 return collections.Counter(re.findall(r'\{\{[^{}]*\}\}|\{[^{}]*\}|%(?:\([^)]+\))?[\d.$+-]*[a-zA-Z]',s))
for project,comp,filename in jobs:
 src=polib.pofile(f'blocked-draft-input/{project}/{comp}/source.po')
 draft=json.load(open(filename));out=polib.POFile()
 out.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 issues=[];lines=[]
 for i,e in enumerate(src):
  v=draft.get(str(i))
  if v is None:continue
  vals=v if isinstance(v,list) else [v]
  forms=[e.msgid,e.msgid_plural] if e.msgid_plural else [e.msgid]
  for n,(s,t) in enumerate(zip(forms,vals)):
   lines.append(t.replace('\n',' '))
   if project=='meadowboard' and re.search(r',\s*(plural|select|selectordinal|number|date|time)\b',s):
    sig=lambda z:collections.Counter(re.findall(r'\{([A-Za-z_]\w*)\s*,\s*(plural|select|selectordinal|number|date|time)\b',z))
    if sig(s)!=sig(t) or s.count('{')!=t.count('{') or t.count('{')!=t.count('}'):issues.append({'index':i,'kind':'icu-structure','source':s,'draft':t})
   elif tokens(s)!=tokens(t):issues.append({'index':i,'kind':'placeholder','source':s,'draft':t})
  kw={'msgctxt':e.msgctxt,'msgid':e.msgid,'flags':['fuzzy']}
  if e.msgid_plural:kw.update(msgid_plural=e.msgid_plural,msgstr_plural=dict(enumerate(vals)))
  else:kw.update(msgstr=vals[0])
  out.append(polib.POEntry(**kw))
 base='repaired-qa-'+project
 out.save(base+'.po');pathlib.Path(base+'-text.txt').write_text('\n'.join(lines))
 for cmd,ext in [(['hunspell','-d','sv_SE','-l'],'hunspell'),(['svlang','--json','check','--file',base+'-text.txt'],'svlang'),(['l10n-lint','--format','json',base+'.po'],'lint')]:
  r=subprocess.run(cmd,input='\n'.join(lines),capture_output=True,text=True);pathlib.Path(base+'-'+ext+'.txt').write_text(r.stdout)
 report[project]={'source_entries':len(src),'draft_entries':len(out),'structural_flags':len(issues),'reviewed':False,'uploaded':False,'issues':issues}
 print(project,len(src),len(out),len(issues),flush=True)
json.dump(report,open('repaired-drafts-qa.json','w'),ensure_ascii=False,indent=2)
