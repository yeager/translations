import json,csv
from pathlib import Path
root=Path(__file__).parent
src=Path('woodpecker-sv-followup-20261230/sv.json')
d=json.loads(src.read_text()); en=json.loads((root/'en.json').read_text())
fix={
'repo.settings.general.pipeline_path.by_default':'Som standard: {paths}',
'repo.settings.crons.desc':'Cronjobb kan användas för att utlösa pipelines med jämna mellanrum.',
'repo.pipeline.no_pipeline_steps':'Inga pipelinesteg är tillgängliga!',
'repo.pipeline.log_title':'Stegloggar',
'repo.settings.general.allow_deploy.desc':'Driftsättningar kan utlösas av webhooks eller av alla användare med rätt att skicka ändringar till kodförrådet. Använd med försiktighet.',
'config_extension_exclusive_desc':'Om detta aktiveras används inga andra sätt att hämta konfigurationen, inte heller hämtning från kodvärden.',
'merge_ref_desc':'Referens för den gemensamma basen vid sammanfogning. Den används för att avgöra vilka ändringar som visas i pullförfrågningar.',
'repo.settings.general.netrc_only_trusted.desc':'Insticksmoduler som får tillgång till netrc-uppgifter för att klona kodförråd från kodvärden eller skicka ändringar dit.',
'admin.settings.repos.repair.repair':'Reparera alla kodförråd',
}
def get(d,k):
 p=k.split('.')
 for x in p:d=d[x]
 return d
with (root/'changes.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['key','source','before','after'])
 for k,v in fix.items():
  p=k.split('.');node=d
  for x in p[:-1]:node=node[x]
  old=node[p[-1]]
  if old==v:continue
  w.writerow([k,get(en,k),old,v]);node[p[-1]]=v
(root/'sv.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
