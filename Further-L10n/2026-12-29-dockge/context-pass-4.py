from pathlib import Path
import json,csv
root=Path(__file__).resolve().parent
p=root/'proposed/frontend/src/lang/sv-SE.json'
sv=json.loads(p.read_text())
en=json.loads((root/'upstream/frontend/src/lang/en.json').read_text())
changes={
'restartPolicyUnlessStopped':'Om den inte har stoppats manuellt',
'applyToYAML':'Tillämpa på YAML-filen',
'GlobalEnv':'Global .env-fil',
'Check Update On GitHub':'Sök efter uppdateringar på GitHub',
'NoNetworksAvailable':'Inga nätverk är tillgängliga. Lägg först till interna nätverk eller aktivera externa nätverk på höger sida.',
}
rows=[]
for k,v in changes.items():
 assert k in en and k in sv
 rows.append([k,en[k],sv[k],v]);sv[k]=v
p.write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
with (root/'context-pass-4.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['key','English','previous','revised']);w.writerows(rows)
