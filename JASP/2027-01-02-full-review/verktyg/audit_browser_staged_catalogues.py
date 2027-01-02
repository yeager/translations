"""Audit the exact complete PO files uploaded to the source-fix PR branches."""
from pathlib import Path
import sys, subprocess, json, csv, re, hashlib, datetime
import polib
root=Path(__file__).resolve().parents[1]
tools=root.parent/'tools'
stage=root/'browser-staging'
out=root/'reports/submissions/browser-upload/five-tool-all-staged'
out.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(tools/'svlang/src'))
from svlang.checkers.naturalness import SwedishNaturalness
natural=SwedishNaturalness()
files=sorted(stage.glob('*/*.po'))
sources={e.msgid for f in files for e in polib.pofile(str(f))}
memory={}
for f in (tools/'swedish-tm').glob('sv-*.po'):
 for e in polib.pofile(str(f)):
  if e.msgid in sources and e.msgstr:memory.setdefault(e.msgid,[]).append(e.msgstr)
with (tools/'swedish-foss-terminology/termbank-flat.csv').open() as f:
 terms={r['source']:r for r in csv.DictReader(f) if r['source'] in sources}
def run(args,s=None):return subprocess.run(args,input=s,text=True,capture_output=True)
summary=[]
for f in files:
 d=out/f.parent.name/f.stem;d.mkdir(parents=True,exist_ok=True)
 p=polib.pofile(str(f))
 run(['l10n-lint',str(f),'--language','sv','--format','json','--output',str(d/'lint.json')])
 lint=json.loads((d/'lint.json').read_text())
 fmt=run(['msgfmt','--check','--check-format','-o','/dev/null',str(f)])
 text='\n'.join(v for e in p for v in (list(e.msgstr_plural.values()) if e.msgid_plural else [e.msgstr]))
 (d/'text.txt').write_text(text)
 for check in ['skrivregler','svengelska']:
  z=run(['svlang','--json',check,'--file',str(d/'text.txt')]);(d/(check+'.json')).write_text(z.stdout or z.stderr)
 clean=re.sub(r'%L?\d+|%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[hlL]?[diouxXeEfFgGcrsa%]',' ',text)
 clean=re.sub(r'https?://\S+|</?[A-Za-z][A-Za-z0-9:-]*(?:\s+[^<>\n]*)?\s*/?>',' ',clean)
 z=run(['hunspell','-d',str(tools/'hunspell-sv/sv_SE')+','+str(tools/'hunspell-sv/sv_SE_expanded'),'-l'],clean)
 (d/'hunspell.txt').write_text(z.stdout)
 rows=[{'source':e.msgid,'targets':list(e.msgstr_plural.values()) if e.msgid_plural else [e.msgstr],
        'memory':memory.get(e.msgid,[]),'term':terms.get(e.msgid),
        'natural':[str(i) for t in (list(e.msgstr_plural.values()) if e.msgid_plural else [e.msgstr]) for i in natural.analyze(t).issues]} for e in p]
 (d/'rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 leak=run(['gitleaks','detect','--no-git','--source',str(f),'--redact'])
 (d/'gitleaks.txt').write_text(leak.stdout+leak.stderr)
 summary.append({'file':str(f.relative_to(stage)),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),
 'entries':len(p),'lint_errors':lint['errors'],'lint_warnings':lint['warnings'],'msgfmt_exit':fmt.returncode,
 'gitleaks_exit':leak.returncode,'memory_hits':sum(bool(x['memory']) for x in rows),
 'terminology_hits':sum(bool(x['term']) for x in rows),'natural_issues':sum(len(x['natural']) for x in rows)})
 print(f.parent.name,f.name,len(p),lint['errors'],lint['warnings'],flush=True)
(out/'summary.json').write_text(json.dumps({'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':summary},ensure_ascii=False,indent=2)+'\n')
