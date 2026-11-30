import json,re,subprocess
from collections import Counter
from pathlib import Path
from urllib.parse import quote
import polib
root=Path('/home/yeager/Dokument/ChatGPT/l10n/github-sync/translations/GNOME-granskning')
base=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/reviews/gnome-progress/plugin-term-sweep')
fixes=json.loads((base/'corrections.json').read_text())
statuses=json.loads((base/'status.json').read_text())
fix_by={}
for r in fixes:
 k=(r['path'],r['reviewed'])
 if k not in fix_by:fix_by[k]=r
 else:
  # The concepts archive has two component aliases to the same reviewed file.
  existing={(c['msgid'],c.get('context')) for c in fix_by[k]['changes']}
  for c in r['changes']:
   if (c['msgid'],c.get('context')) not in existing:fix_by[k]['changes'].append(c)
  fix_by[k]['changed']=len(fix_by[k]['changes'])
status_by={(r['path'],r['reviewed']):r for r in statuses}
ph_re=re.compile(r'%(?:\d+\$)?[-+#0I]*\d*(?:\.\d*)?[hlLzjtq]?[diouxXfFeEgGaAcspn]')
tag_re=re.compile(r'</?(?:guilabel|quote|link|xref|emphasis|application|filename|command|screen|programlisting|menuchoice|guimenu|guimenuitem|keycap|code|ulink|para|literal|replaceable)\b[^>]*>|&(?:[A-Za-z]+|#\d+);')
results=[]
hunspell_lines=[]
for key,r in fix_by.items():
 d=root/r['path']; po=d/r['reviewed']; s=status_by[key]
 catalog=polib.pofile(str(po),encoding='utf-8')
 errors=[]; checked=[]
 for c in r['changes']:
  e=next((x for x in catalog if x.msgid==c['msgid'] and x.msgctxt==c.get('context')),None)
  if not e or e.msgstr!=c['after']:
   errors.append('archive entry mismatch '+c['msgid']);continue
  checked.append(e.msgstr); hunspell_lines.append(e.msgstr.replace('\n',' '))
  if Counter(ph_re.findall(e.msgid))!=Counter(ph_re.findall(e.msgstr)):
   errors.append('placeholder mismatch '+e.msgid)
  if Counter(tag_re.findall(e.msgid))!=Counter(tag_re.findall(e.msgstr)):
   errors.append('markup/accelerator entity mismatch '+e.msgid)
  if e.msgid.count('\n')!=e.msgstr.count('\n'):
   errors.append('newline mismatch '+e.msgid)
  # Accelerator underscores must not disappear or be introduced.
  if e.msgid.count('_')!=e.msgstr.count('_'):
   errors.append('underscore/accelerator mismatch '+e.msgid)
 current=subprocess.run(['l10n-lint','--language','sv','--skip-fuzzy','--format','json',str(po)],capture_output=True,text=True)
 try: cur=json.loads(current.stdout)
 except: cur={'errors':-1,'warnings':-1,'issues':[]}
 snap=next(iter(d.glob('*.pre-insticksmodul-2026-11-29.po')),None)
 if snap is None: errors.append('missing pre-correction snapshot'); old={'issues':[]}
 else:
  prev=subprocess.run(['l10n-lint','--language','sv','--skip-fuzzy','--format','json',str(snap)],capture_output=True,text=True)
  try:old=json.loads(prev.stdout)
  except:old={'issues':[]}
 def sig(x):return (x.get('severity'),x.get('rule'),x.get('message'),x.get('context'))
 old_sigs=Counter(sig(x) for x in old.get('issues',[])); new_sigs=Counter(sig(x) for x in cur.get('issues',[]))
 introduced=list(new_sigs-old_sigs)
 fmt=cmp=None
 if s['local_complete']:
  mf=subprocess.run(['msgfmt','--check','-o','/dev/null',str(po)],capture_output=True,text=True)
  fmt={'exit':mf.returncode,'output':(mf.stdout+mf.stderr).strip()}
  pot=d/'latest-2026-11-29.pot'
  if not pot.exists():
   pots=list(d.glob('*.pot')); pot=pots[0] if pots else None
  if pot:
   mc=subprocess.run(['msgcmp','--use-fuzzy',str(po),str(pot)],capture_output=True,text=True)
   cmp={'exit':mc.returncode,'output':(mc.stdout+mc.stderr).strip()[:2000]}
 results.append({'path':r['path'],'catalog':r['reviewed'],'corrections':r['changed'],'changed_entry_checks':'PASS' if not errors else 'FAIL','errors':errors,'l10n_lint_errors':cur.get('errors'),'l10n_lint_warnings':cur.get('warnings'),'l10n_lint_new_findings':introduced,'msgfmt':fmt,'msgcmp':cmp})
hun=subprocess.run(['hunspell','-d','sv_SE','-l'],input='\n'.join(hunspell_lines)+'\n',text=True,capture_output=True)
(base/'validation.json').write_text(json.dumps({'catalogs':results,'hunspell_unknown':hun.stdout.splitlines(),'hunspell_stderr':hun.stderr.strip()},ensure_ascii=False,indent=2)+'\n')
print('catalogs',len(results),'edits',sum(r['changed'] for r in fix_by.values()),'term checks failed',sum(r['changed_entry_checks']!='PASS' for r in results),'new lint findings',sum(len(r['l10n_lint_new_findings']) for r in results),'msgfmt fails',sum(bool(r['msgfmt'] and r['msgfmt']['exit']!=0) for r in results),'msgcmp flags',sum(bool(r['msgcmp'] and r['msgcmp']['exit']!=0) for r in results))
print('Hunspell unknown:',', '.join(hun.stdout.splitlines()))
for r in results:
 print(r['path'],r['corrections'],'lint',r['l10n_lint_errors'],'errors',r['l10n_lint_warnings'],'new',len(r['l10n_lint_new_findings']),'msgfmt',r['msgfmt']['exit'] if r['msgfmt'] else 'skipped','cmp',r['msgcmp']['exit'] if r['msgcmp'] else 'skipped')
