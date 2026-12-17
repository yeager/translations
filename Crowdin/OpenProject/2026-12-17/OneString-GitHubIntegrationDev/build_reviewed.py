import json,difflib,hashlib,yaml
from pathlib import Path
P=Path(__file__).parent
current=yaml.safe_load((P/'sv-current-from-api.yml').read_text())['sv']
review=yaml.safe_load((P/'sv-current-from-api.yml').read_text())['sv']
changes={
 1524259:{'identifier':'attributes.github','operation':'new','old':'','translation':'GitHub-ID'},
 1300235:{'identifier':'attributes.repository','operation':'correct','old':'Versionsarkiv','translation':'Kodförråd'},
 1300229:{'identifier':'attributes.github_updated_at','operation':'correct','old':'Uppdaterad den','translation':'Uppdaterad'},
 1300231:{'identifier':'attributes.github_login','operation':'correct','old':'GitHub-inloggning','translation':'GitHub-användarnamn'},
 1300219:{'identifier':'attributes.github_html_url','operation':'correct','old':'URL till pull request','translation':'URL till pull-begäran'},
 1235272:{'identifier':'text_deploy_target_api_key_info','operation':'correct','old':'En OpenProject-[API-nyckel](docs_url) som tillhör en användare med global introspektionsbehörighet.','translation':'En [API-nyckel för OpenProject](docs_url) som tillhör en användare med global behörighet att läsa OpenProjects versions- och bygginformation.'},
 1445280:{'identifier':'text_github_webhook_secret_info','operation':'correct','old':'En hemlig token som delas med GitHub när webhooken konfigureras. När den anges verifierar OpenProject X-Hub-Signature-256-huvudet för varje inkommande begäran och avvisar nyttolaster som inte matchar. Lämna tomt för att hoppa över verifieringen (rekommenderas inte).','translation':'En hemlig token som delas med GitHub när webhooken konfigureras. När den anges verifierar OpenProject värdet i HTTP-huvudet X-Hub-Signature-256 för varje inkommande begäran och avvisar nyttolaster som inte stämmer. Lämna fältet tomt om du vill hoppa över verifieringen (rekommenderas inte).'},
 1497273:{'identifier':'activerecord.models.github_pull_request','operation':'correct','old':{'one':'GitHub-pull request','other':'GitHub-pull requests'},'translation':{'one':'GitHub-pull-begäran','other':'GitHub-pull-begäranden'}},
}
def setv(tree,key,val):
 c=tree;parts=key.split('.')
 for x in parts[:-1]:c=c[x]
 old=c[parts[-1]];c[parts[-1]]=val;return old
for sid,row in changes.items():
 old=setv(review,row['identifier'],row['translation'])
 if sid == 1445280:
  row['translation'] = 'En hemlig token som delas med GitHub när webhooken konfigureras. När den anges verifierar OpenProject värdet i HTTP-huvudet X-Hub-Signature-256 för varje inkommande begäran och avvisar nyttolaster som inte stämmer. Lämna fältet tomt om du vill hoppa över verifieringen (rekommenderas inte).'
  setv(review,row['identifier'],row['translation'])
 if old!=row['old']:
  raise SystemExit(f'old translation mismatch for {sid}: {row["identifier"]}: {old!r} != {row["old"]!r}')
rowlist=json.loads((P/'all-source-strings-api.json').read_text());source={x['id']:x for x in rowlist}
for sid,row in changes.items():
 assert row['identifier']==source[sid]['identifier'],(sid,row['identifier'],source[sid]['identifier'])
 row['source']=source[sid]['text'];row['sourceRevision']=source[sid]['revision'];row['fileId']=7749
# Preserve complete full file and save changed-only JSON / structural diff.
(P/'sv-reviewed.yml').write_text(yaml.safe_dump({'sv':review},allow_unicode=True,sort_keys=False,width=1000))
(P/'reviewed-changes.json').write_text(json.dumps({'projectId':36223,'fileId':7749,'path':'/dev/github_integration/config/locales/en.yml','changes':changes},ensure_ascii=False,indent=2)+'\n')
old=(P/'sv-current-from-api.yml').read_text().splitlines(True);new=(P/'sv-reviewed.yml').read_text().splitlines(True)
(P/'reviewed-diff.patch').write_text(''.join(difflib.unified_diff(old,new,fromfile='sv-current-from-api.yml',tofile='sv-reviewed.yml')))
report={'visibleStrings':34,'formsBefore':39,'changes':len(changes),'newStringIds':sum(x['operation']=='new' for x in changes.values()),'correctedStringIds':sum(x['operation']=='correct' for x in changes.values()),'changedForms':sum(len(x['translation']) if isinstance(x['translation'],dict) else 1 for x in changes.values()),'reviewedFileSha256':hashlib.sha256((P/'sv-reviewed.yml').read_bytes()).hexdigest()}
(P/'review-summary.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False,indent=2));print((P/'reviewed-diff.patch').read_text())
