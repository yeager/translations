import json,csv
from pathlib import Path
p=Path('further-l10n/work-20261227/woodpecker')
s=json.loads((p/'sv.json').read_text())
en=json.loads((p/'upstream/web/src/assets/locales/en.json').read_text())
fixes={
'docs':'Dokumentation',
'repo.deploy_pipeline.title':'Utlösa en driftsättning för den aktuella pipelinen #{pipelineId}',
'repo.pipeline.agent.backend':'Backend',
'admin.settings.agents.backend.backend':'Backend',
'admin.settings.secrets.desc':'Globala hemligheter kan användas i pipelines för alla kodförråd.',
'admin.settings.registries.desc':'Globala registeruppgifter kan läggas till för att använda privata containeravbildningar i alla pipelines.',
'org.settings.registries.desc':'Organisationens registeruppgifter kan läggas till för att använda privata containeravbildningar i alla organisationens pipelines.',
'user.settings.registries.desc':'Användarens registeruppgifter kan läggas till för att använda privata containeravbildningar i alla personliga pipelines.',
'admin.settings.users.admin.admin_warning':'Den här användaren anges i miljövariabeln WOODPECKER_ADMIN. Om administratörsbehörigheten återkallas här gäller det bara till nästa serveromstart. Ta även bort användaren från miljökonfigurationen för att återkalla behörigheten permanent.',
'admin.settings.users.admin.admin_revoked_desc':'Användaren anges i WOODPECKER_ADMIN-miljökonfigurationen, men administratörsbehörigheten har återkallats här. Användaren blir administratör igen vid första inloggningen efter nästa serveromstart, om användaren inte tas bort från WOODPECKER_ADMIN.',
'admin.settings.queue.stats.pending_count':'Väntande',
'repo.settings.general.cancel_prev.desc':'För valda händelser avbryts väntande och pågående pipelines för samma händelse innan nästa startas.',
'repo.settings.general.allow_pr.desc':'Tillåt att pipelines körs för pullförfrågningar.',
'registries.desc':'Registeruppgifter kan läggas till för att använda privata containeravbildningar i pipelines.',
'secrets.note':'Anteckning',
'weblate':'vår Weblate',
'config_extension_exclusive_desc':'Om detta aktiveras hoppas alla andra sätt att hämta konfiguration över, inklusive kodvärden.',
'extensions_description':'Tillägg är HTTP-tjänster som Woodpecker kan anropa i stället för de inbyggda tjänsterna.',
'require_approval.desc':'Förhindra att skadliga pipelines röjer hemligheter eller kör skadliga uppgifter genom att kräva godkännande före körning.',
}
def flat(x,k=''):
 if isinstance(x,dict):
  for a,b in x.items(): yield from flat(b,(k+'.' if k else '')+a)
 elif isinstance(x,str): yield k,x
a=dict(flat(en)); before=dict(flat(s))
backup=p/'sv-before-context-review.json'
if not backup.exists(): backup.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
for k,v in fixes.items():
 if k not in a:
  print('KEY NOT FOUND',k); continue
 d=s
 parts=k.split('.')
 for part in parts[:-1]: d=d[part]
 d[parts[-1]]=v
(p/'sv.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
after=dict(flat(s))
with (p/'context-review.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['key','English','Swedish before','Swedish after'])
 for k,v in a.items(): w.writerow([k,v,before.get(k,''),after.get(k,'')])
print('keys',len(a),len(after),'changed',sum(before.get(k)!=v for k,v in after.items()))
