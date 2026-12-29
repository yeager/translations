import json,re,difflib,sys,polib
from pathlib import Path
from urllib.parse import quote
root=Path(__file__).resolve().parent.parent
rev='32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2'
rows=json.loads((root/'forslag.json').read_text())
out=['# Förslag till förbättringar av KDE:s svenska översättningar','',
'Hej! Jag har granskat de svenska PO-filerna i KDE:s trunk och stable för både Qt/KF 6 och äldre grenar för version 5, inklusive dokumentation. Här är ett urval konkreta förslag från utvecklingsgrenen för version 6. Kontrollera gärna sammanhanget och motsvarande strängar i stable innan ändringarna förs in.','',
'Granskningen utgick från [KDE:s svenska källor](https://invent.kde.org/localization/l10n-sv/-/tree/'+rev+') vid revision `'+rev+'`. Jag använde l10n-lint, gettexts msgfmt, svlang, Hunspell med svenskt lexikon, swedish-tm och swedish-foss-terminology. Automatiska träffar har många falsklarm, särskilt för tekniska namn, länkar, taggar och böjningar. Förslagen nedan är ett manuellt kontrollerat urval. De är inte en fullständig språklig granskning av varje sträng.','',
'## Prioriterade förslag','',
'Taggar, formatkoder och exempel på filnamn kan påverka funktion eller återgivning. Kontrollera särskilt förslagen där programkontexten avgör.','']
for i,r in enumerate(rows,1):
 path=r['path']; link='https://invent.kde.org/localization/l10n-sv/-/blob/'+rev+'/'+quote(path)+'#L'+str(r['line'])
 out.extend([f"### {i}. [{path}:{r['line']}]({link})",'',r['reason'],''])
 if r.get('context'):out.extend(['Kontext', '', '~~~text',r['context'],'~~~',''])
 for label,key in [('Engelska','source'),('Nuvarande svenska','target'),('Förslag','proposal')]:
  out.extend([label,'','~~~text',r[key],'~~~',''])
out.extend(['Tack för arbetet med översättningarna!',''])
(root/'rapport-till-oversattaren.md').write_text('\n'.join(out))
# Produce a minimal patch for entries with a single physical msgstr line.
files={}
for r in rows:
 p=root/'catalogs'/(r['sha256']+'.po')
 raw=p.read_text()
 lines=raw.splitlines(keepends=True)
 start=r['line']-1
 end=next((i for i in range(start,len(lines)) if re.match(r'^msgstr ',lines[i])),None)
 if end is None or end+1<len(lines) and lines[end+1].startswith('"'):continue
 old=re.match(r'^msgstr "(.*)"\s*$',lines[end])
 if not old or polib.unescape(old.group(1))!=r['target']:continue
 path=r['path']
 if path not in files:files[path]=(lines,list(lines))
 files[path][1][end]='msgstr "'+polib.escape(r['proposal'])+'"\n'
patch=''
for path,(before,after) in files.items():
 patch+=''.join(difflib.unified_diff(before,after,fromfile='a/'+path,tofile='b/'+path))
(root/'granskade-forslag.patch').write_text(patch)
print('Report entries',len(rows),'patch files',len(files))
