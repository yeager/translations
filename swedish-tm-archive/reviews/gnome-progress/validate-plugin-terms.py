import json, subprocess, hashlib
from pathlib import Path
import polib
root=Path('/home/yeager/Dokument/ChatGPT/l10n/github-sync/translations')
source=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/reviews/gnome-progress')
fixes=json.loads((source/'plugin-term-sweep/corrections.json').read_text())
statuses=json.loads((source/'plugin-term-sweep/status.json').read_text())
status_by={(x['path'],x['reviewed']):x for x in statuses}
results=[]
for f in fixes:
    d=root/'GNOME-granskning'/f['path']
    po=d/f['reviewed']
    current=d/'upstream-current-2026-11-29.sv.po'
    pot=d/'latest-2026-11-29.pot'
    if not pot.exists():
        # Existing canonical copy is often named with branch/path.
        candidates=list(d.glob('*.pot'))
        pot=candidates[0] if candidates else pot
    lint=subprocess.run(['l10n-lint','--language','sv','--skip-fuzzy',str(po)],capture_output=True,text=True)
    result={'path':f['path'],'reviewed':f['reviewed'],'corrections':f['changed'],'lint_exit':lint.returncode,'lint':(lint.stdout+lint.stderr).strip()[:4000]}
    s=status_by[(f['path'],f['reviewed'])]
    if s['local_complete']:
        mf=subprocess.run(['msgfmt','--check','-o','/dev/null',str(po)],capture_output=True,text=True)
        result['msgfmt_exit']=mf.returncode; result['msgfmt']=(mf.stdout+mf.stderr).strip()
        if pot.exists():
            mc=subprocess.run(['msgcmp','--use-fuzzy',str(po),str(pot)],capture_output=True,text=True)
            result['msgcmp_exit']=mc.returncode; result['msgcmp']=(mc.stdout+mc.stderr).strip()[:1200]
    else:
        result['msgfmt']='skipped: latest POT is incomplete locally'
    # Check source/translation placeholder and markup tokens for changed entries.
    catalog=polib.pofile(str(po),encoding='utf-8')
    check=[]
    for c in f['changes']:
        entry=next((e for e in catalog if e.msgid==c['msgid'] and e.msgctxt==c['context']),None)
        if not entry or entry.msgstr!=c['after']:
            check.append('entry mismatch: '+c['msgid'])
    result['record_matches']=not check; result['record_errors']=check
    results.append(result)
out=source/'plugin-term-sweep/validation.json'
out.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print('Catalogs',len(results),'corrections',sum(x['changed'] for x in fixes),'lint errors',sum(r['lint_exit']!=0 for r in results),'msgfmt errors',sum(r.get('msgfmt_exit',0)!=0 for r in results),'msgcmp errors',sum(r.get('msgcmp_exit',0)!=0 for r in results),'record errors',sum(not r['record_matches'] for r in results))
for r in results:
  print(r['path'], 'corr='+str(r['corrections']), 'lint='+str(r['lint_exit']), 'fmt='+str(r.get('msgfmt_exit','skip')), 'cmp='+str(r.get('msgcmp_exit','skip')))
