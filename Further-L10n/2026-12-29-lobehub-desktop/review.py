from pathlib import Path
import json,csv,re,collections,difflib
p=Path(__file__).resolve().parent
fix={
'dialog.permissionGuide.relaunch.subtitle':'Öppna appen igen för att tillämpa ändringen',
'dialog.deviceSecretPair.message':'Tillåt ”{{name}}” att skicka lösenord till den här datorn?',
'dialog.fullDiskAccess.message':'LobeHub behöver full skivåtkomst för att läsa filer och aktivera kunskapsbasfunktionerna. Bevilja åtkomst i Systeminställningar.',
'menu.help.githubRepo':'GitHub-kodförråd',
'menu.help.openConfigDir':'Öppna konfigurationskatalogen',
'menu.help.openLogsDir':'Öppna loggkatalogen',
'menu.streaming.connected':'{{viewer}} · Väljer vad som ska visas · {{minutes}} min',
}
def walk(d,k=()):
 if isinstance(d,dict):
  for n,v in d.items():yield from walk(v,k+(n,))
 elif isinstance(d,str):yield k,d
rows=[];changes=[];issues=[];patch=[]
pat=re.compile(r'\{\{[^}]+\}\}|</?[A-Za-z][A-Za-z0-9]*(?:\s[^<>]*)?\s*/?>')
for f in sorted((p/'en').glob('*.json')):
 en=json.loads(f.read_text());sv=json.loads((p/'sv-SE'/f.name).read_text())
 for k,old in list(walk(sv)):
  key=f.stem+'.'+'.'.join(k)
  if key in fix:
   n=sv
   for part in k[:-1]:n=n[part]
   n[k[-1]]=fix[key];changes.append([key,old,fix[key]])
 a=dict(walk(en));b=dict(walk(sv))
 if a.keys()!=b.keys():issues.append([f.name,'keys'])
 for k,v in a.items():
  t=b.get(k,'');key=f.stem+'.'+'.'.join(k)
  if collections.Counter(pat.findall(v))!=collections.Counter(pat.findall(t)):issues.append([key,'format'])
  rows.append([key,v,t])
 out=p/'proposed'/f.name;out.parent.mkdir(exist_ok=True)
 out.write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
 rel='apps/desktop/resources/locales/sv-SE/'+f.name
 patch.extend(difflib.unified_diff((p/'sv-SE'/f.name).read_text().splitlines(True),out.read_text().splitlines(True),fromfile='a/'+rel,tofile='b/'+rel))
for name,head,data in [('source-target.tsv',['key','English','Swedish'],rows),('changes.tsv',['key','previous','revised'],changes)]:
 with (p/name).open('w',newline='') as h:
  w=csv.writer(h,delimiter='\t');w.writerow(head);w.writerows(data)
(p/'proposed.patch').write_text(''.join(patch))
(p/'format.json').write_text(json.dumps({'entries':len(rows),'issues':issues},indent=2)+'\n')
for lang,idx in [('en',1),('sv',2)]:
 (p/('lint-'+lang+'.json')).write_text(json.dumps({r[0]:r[idx] for r in rows},ensure_ascii=False,indent=2)+'\n')
(p/'sv.txt').write_text('\n'.join(r[2] for r in rows)+'\n')
print(len(rows),'entries',len(changes),'changes',len(issues),'issues')
if issues:raise SystemExit(1)
