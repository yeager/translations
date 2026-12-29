from pathlib import Path
import requests,json,polib,subprocess,time
from auth import token
root=Path(__file__).resolve().parent
out=root/'po4a-followup-20261229'
s=requests.Session();s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/translations/po4a/po4a-doc/sv/'
r=s.get(base+'file/',timeout=90);r.raise_for_status()
p=polib.pofile(r.content.decode('utf-8-sig'))
fix={
'B<groff_code>':'B<groff_code>',
'B<unknown_macros>':'B<unknown_macros>',
'L<Locale::Po4a::TransTractor(3pm)>':'L<Locale::Po4a::TransTractor(3pm)>',
'B<read_file>':'B<read_file>',
'B<Note:> You should use it only for static files.':'B<Observera:> Du bör endast använda det för statiska filer.',
'C<Locale::Po4a::VimHelp> is a module to help the translation of Vim help file.  See also L<Writing help files|https://vimhelp.org/helphelp.txt.html#help-writing> for its syntax.':'C<Locale::Po4a::VimHelp> är en modul som hjälper till med översättningen av Vims hjälpfiler.  Se även L<Skriva hjälpfiler|https://vimhelp.org/helphelp.txt.html#help-writing> för dess syntax.',
}
q=polib.POFile();q.metadata=p.metadata.copy();audit=[]
for en,sv in fix.items():
 matches=[e for e in p if e.msgid==en and not e.obsolete]
 assert len(matches)==1,(en,len(matches))
 e=matches[0]
 if e.msgstr==sv:continue
 audit.append({'source':en,'before':e.msgstr,'after':sv,'context':e.msgctxt})
 q.append(polib.POEntry(msgctxt=e.msgctxt,msgid=en,msgstr=sv,flags=e.flags))
assert len(audit)==6
q.save(str(out/'delta.po'))
(out/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(out/'text.txt').write_text('\n'.join(x['after'] for x in audit))
codes={}
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(out/'delta.po')],'lint':['l10n-lint','--format','json',str(out/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(out/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(out/'text.txt')]}.items():
 v=subprocess.run(cmd,input=(out/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=60)
 (out/(name+'.out')).write_text(v.stdout);(out/(name+'.err')).write_text(v.stderr);codes[name]=v.returncode
assert codes['msgfmt']==0 and json.loads((out/'lint.out').read_text())['errors']==0,codes
r=s.get(base+'file/',timeout=90);r.raise_for_status()
current=polib.pofile(r.content.decode('utf-8-sig'))
for x in audit:
 assert any(e.msgid==x['source'] and e.msgctxt==x['context'] and e.msgstr==x['before'] and not e.obsolete for e in current)
with (out/'delta.po').open('rb') as f:
 r=s.post(base+'file/',files={'file':('sv.po',f,'text/x-po')},data={'method':'translate','conflicts':'replace-translated'},timeout=120)
r.raise_for_status();time.sleep(3)
v=s.get(base+'file/',timeout=90);v.raise_for_status()
after=polib.pofile(v.content.decode('utf-8-sig'))
verified=all(any(e.msgid==x['source'] and e.msgctxt==x['context'] and e.msgstr==x['after'] and not e.obsolete for e in after) for x in audit)
(out/'verification.json').write_text(json.dumps({'verified':verified,'checks':codes,'response':r.json()},indent=2)+'\n')
assert verified
print('Verified',len(audit))
