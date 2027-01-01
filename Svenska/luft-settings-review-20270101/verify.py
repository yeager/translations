import json,time,subprocess
from pathlib import Path
p=Path(__file__).resolve().parent
base='https://babblebird.dev/api/projects/lantharos/luft/areas/'
expected={
'settings-network-wireguard':'Konfigurera WireGuard',
'settings-users-fingerprint-remove-description':None,
'settings-users-keys-card-added':'Du kan nu använda smartkortet för att logga in. När du tar ut det låses skärmen.',
'settings-updates-channel-stable-unknown':'Det gick inte att söka efter en stabil version.',
'settings-about-problem-log':'Hela loggen sparas om du vill rapportera problemet till NVIDIA.',
'settings-accounts-no-browser':'Ingen webbläsare öppnades. Kopiera länken i stället.',
'settings-accounts-approve':'Godkänn begäran på din iPhone, iPad eller Mac.',
'settings-calendars-problem-offline':'Det går inte att nå kalenderns server.',
'settings-apps-startup-add':'Lägg till app…',
'settings-apps-folder-add':'Lägg till mapp…',
'settings-apps-full-access-off':'Full åtkomst låter appen köras utanför sin sandlåda.',
'settings-apps-folders-hint':'Nästa gång appen öppnas kan den läsa och ändra filer här.',
'settings-apps-drives-hint':'Delade diskar är tillgängliga nästa gång appen öppnas.',
'settings-region-language-next-sign-in':'Öppna appar byter språk när de startas om. Inloggningsskärmen byter språk när du loggar ut.',
'settings-apps-full-access-hint':'Appen körs utanför sin sandlåda och kan göra allt som ett program du startar själv kan göra. Om du tar bort full åtkomst börjar ändringen gälla nästa gång appen öppnas.',
'settings-apps-drive-give':'Dela disk…',
'settings-post-localsend':'Andra enheter behöver ha LocalSend på samma nätverk.',
'settings-about-managed-nothing':None,'settings-about-join-description':None,
'settings-about-join-decides':None,'settings-accounts-unsynced-description':None,
'settings-accounts-remove-note':None,'settings-accounts-browser':None,
'settings-accounts-finish-in-browser':None,'settings-erase-explanation':None,
'settings-calendars-problem-unprotected':None,'settings-network-error-mtu':None}
found={}
for area in ['settings-system','settings-connections']:
 url=base+area+'/strings?lang=sv&filter=all'
 while url:
  d=json.loads(subprocess.check_output(['curl','-fsS','--retry','3','--max-time','35',url]))
  for r in d['rows']:
   if r['key'] in expected:
    t=r.get('translation') or {}
    body=t.get('body','')
    target=expected[r['key']]
    found[r['key']]={'area':area,'file':r['file'],'source':r['body'],'translation':body,'state':t.get('state'),'stale':t.get('stale'),'matches':bool(body) and (target is None or body.removeprefix('= ')==target)}
  url=base+area+'/strings?lang=sv&filter=all&after='+d['next'] if d['next'] else None
  time.sleep(.5)
out={'checked':len(found),'missing':sorted(set(expected)-set(found)),'entries':found}
(p/'verification.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('found',len(found),'missing',out['missing'],'mismatch',[(k,v['translation'][:120]) for k,v in found.items() if not v['matches']])
