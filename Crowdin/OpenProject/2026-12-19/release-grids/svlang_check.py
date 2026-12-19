import json,re,html,subprocess
from pathlib import Path
D=Path(__file__).parent;rows=json.loads((D/'reviewed-changes.json').read_text());out=[]
for r in rows:
 text=r['translation'];p=subprocess.run(['svlang','--json','check','--text',text],capture_output=True,text=True)
 try:a=json.loads(p.stdout)
 except:a={'raw':p.stdout+p.stderr}
 out.append({'stringId':r['stringId'],'source':r['source'],'translation':text,'analysis':a})
(D/'svlang-delta.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(out),'scores':[x['analysis'].get('naturalness_score') for x in out],'issues':[x['analysis'] for x in out if x['analysis'].get('writing_issues') or x['analysis'].get('anglicisms') or x['analysis'].get('naturalness_issues')]},ensure_ascii=False,indent=2))
