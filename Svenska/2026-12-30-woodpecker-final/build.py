import json
from pathlib import Path
p=Path(__file__).parent
base=json.loads((p.parent/'woodpecker-sv-language-pass-20261230/sv.json').read_text())
en=json.loads(Path('/tmp/woodpecker-current-en.json').read_text())
updates={
'repo.settings.general.pipeline_path.by_default':'Som standard används {paths}',
'repo.settings.general.allow_deploy.desc':'Driftsättningar kan utlösas av webhooks eller av användare med rätt att skicka ändringar till kodförrådet. Var försiktig med den här inställningen.',
'repo.settings.general.netrc_only_trusted.desc':'Insticksmoduler som får använda netrc-uppgifter för att klona kodförråd från kodvärden eller skicka ändringar dit.',
'repo.pipeline.duration':'Pipelinens varaktighet: {duration}',
'repo.pipeline.status.skipped':'hoppad över',
'admin.settings.agents.saved':'Agenten har sparats',
'admin.settings.agents.deleted':'Agenten har tagits bort',
'admin.settings.orgs.deleted':'Organisationen har tagits bort',
'admin.settings.agents.filters.desc':'Etiketter som servern kräver att agenterna använder för att filtrera arbetsflöden.',
'user.settings.cli_and_api.desc':'Användning av personliga åtkomsttoken, CLI och API',
'config_extension_exclusive_desc':'Om detta aktiveras används bara tillägget för att hämta konfiguration. Alla andra sätt, även hämtning från kodvärden, hoppas över.',
'merge_ref_desc':'Referensen som används som bas för sammanfogningen. Den används för att beräkna skillnaderna i pullförfrågningar.',
'registration_closed':'Registrering är stängd',
'weblate':'vår Weblate-instans',
}
def get(d,k):
 for x in k.split('.'):d=d[x]
 return d
def put(d,k,v):
 parts=k.split('.')
 for x in parts[:-1]:d=d[x]
 d[parts[-1]]=v
changes=[]
for k,v in updates.items():
 old=get(base,k);src=get(en,k)
 if old!=v:
  changes.append(dict(key=k,en=src,before=old,after=v));put(base,k,v)
(p/'sv.json').write_text(json.dumps(base,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(changes))
