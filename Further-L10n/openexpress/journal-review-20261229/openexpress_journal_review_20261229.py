import requests, polib, pathlib, json, re, collections, subprocess, time
from auth import token
s=requests.Session()
s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/translations/openexpress/openexpress/sv/file/'
def read():
 r=s.get(base,timeout=90);r.raise_for_status()
 return polib.pofile(r.content.decode('utf-8-sig'))
p=read()
changes={'keep an activity journal: a summary and the shape of each activity stay on this computer, also after the device deletes its file ("on" is your yes to it; nothing is sent)': 'spara en aktivitetsjournal. En sammanfattning och formen för varje aktivitet finns kvar på datorn även när enheten raderar filen (”on” godkänner detta, inget skickas)', "openExpress can keep a summary and the shape of each activity on this computer, so that the Activities page shows what is new since the device's last connection and keeps your activities after the device deletes old files. Nothing is sent anywhere. You can turn it off or delete it in Preferences.": 'openExpress kan spara en sammanfattning och förloppet för varje aktivitet på datorn, så att aktivitetssidan visar vad som är nytt sedan enhetens senaste anslutning och behåller aktiviteterna efter att enheten raderat gamla filer. Inget skickas någonstans. Du kan stänga av funktionen eller radera journalen i inställningarna.', 'A summary and the shape of each activity stay on this computer, also after the device deletes its file': 'En sammanfattning och förloppet för varje aktivitet sparas på datorn även efter att enheten raderat filen'}
o=pathlib.Path('openexpress-journal-review-20261229');o.mkdir(exist_ok=True)
q=polib.POFile();q.metadata=p.metadata
audit=[]
for src,new in changes.items():
 e=p.find(src)
 if not e or e.msgstr==new: continue
 assert not e.msgid_plural and not e.msgctxt
 audit.append({'source':src,'before':e.msgstr,'after':new})
 q.append(polib.POEntry(msgid=src,msgstr=new))
q.save(str(o/'delta.po'))
(o/'text.txt').write_text('\n'.join(x['after'] for x in audit))
results={}
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(o/'delta.po')],'lint':['l10n-lint','--format','json',str(o/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(o/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(o/'text.txt')]}.items():
 r=subprocess.run(cmd,input=(o/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=90)
 (o/(name+'.out')).write_text(r.stdout);(o/(name+'.err')).write_text(r.stderr);results[name]=r.returncode
assert results['msgfmt']==results['lint']==0,results
assert audit
# Check for changes since snapshot before writing.
v=read()
assert all(v.find(x['source']).msgstr==x['before'] for x in audit)
with (o/'delta.po').open('rb') as f:
 r=s.post(base,files={'file':('sv.po',f,'text/x-po')},data={'method':'translate','conflicts':'replace-translated'},timeout=120)
r.raise_for_status()
time.sleep(3)
v=read()
assert all(v.find(x['source']).msgstr==x['after'] for x in audit)
(o/'audit.json').write_text(json.dumps({'changes':audit,'checks':results,'verified':True,'response':r.json()},ensure_ascii=False,indent=2))
print('Verified',len(audit))
