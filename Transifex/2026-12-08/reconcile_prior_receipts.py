import csv, json
from collections import defaultdict
from pathlib import Path
import requests
ROOT=Path('translations/Transifex/2026-12-08')
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
BASE='https://rest.api.transifex.com'
summary=json.loads((ROOT/'prior-receipt-verification.json').read_text())
# Corrections are keyed by exact English source string; each project/resource receipt has unique IDs for these entries.
corrections={
 'o:django:p:djangopeople': {
  'You are currently logged with the following OpenIDs. Click "associate" to allow an OpenID to be used to sign in to your account.': 'Du är inloggad med följande OpenID-identiteter. Klicka på ”Koppla” för att kunna logga in på kontot med en OpenID-identitet.',
  '%(counter)s Django People mention this skill': '%(counter)s Django-utvecklare nämner den här färdigheten',
 },
 'o:django:p:django-contrib-comments': {
  'Flag selected comments': 'Anmäl valda kommentarer',
  'date/time submitted': 'Datum och tid då kommentaren skickades in',
  'Uncheck this box to make the comment effectively disappear from the site.': 'Avmarkera rutan om kommentaren ska döljas från webbplatsen.',
  'Check this box if the comment is inappropriate. A "This comment has been removed" message will be displayed instead.': 'Markera rutan om kommentaren är olämplig. I stället visas meddelandet ”Kommentaren har tagits bort”.',
  'This comment was posted by an authenticated user and thus the name is read-only.': 'Kommentaren skrevs av en inloggad användare och namnet kan därför inte ändras.',
  'This comment was posted by an authenticated user and thus the email is read-only.': 'Kommentaren skrevs av en inloggad användare och e-postadressen kan därför inte ändras.',
  'Posted by %(user)s at %(date)s\n\n%(comment)s\n\nhttp://%(domain)s%(url)s': 'Publicerat av %(user)s den %(date)s\n\n%(comment)s\n\nhttp://%(domain)s%(url)s',
  'flag': 'anmälan',
  'comment flag': 'kommentarsanmälan',
  'comment flags': 'kommentarsanmälningar',
  '[%(site)s] New comment posted on "%(object)s"': '[%(site)s] Ny kommentar på ”%(object)s”',
  'Thanks for approving': 'Tack för att du godkände kommentaren.',
  'Remove a comment': 'Ta bort en kommentar',
  'Remove': 'Ta bort',
  'Thanks for removing': 'Tack för att du tog bort kommentaren.',
  'Flag this comment': 'Anmäl kommentaren',
  'Flag': 'Anmäl',
  'Thanks for flagging': 'Tack för att du anmälde kommentaren.',
 },
}
# Keep a few already good, re-reviewed translations in place (e.g. confirmation questions and button labels).
for p in summary['projects']:
    pid=p['project_id']
    g=requests.get(f'{BASE}/projects/{pid}',headers=H,timeout=60);g.raise_for_status()
    archived=g.json()['data'].get('attributes',{}).get('archived',False)
    if archived:
        p['reconciliation']='archived; retained prior translations as local proposals only'
        continue
    byid={r['id']:r for r in p['rows']}
    # Ensure the translation/source snapshot still matches the verifier evidence before writing.
    for r in p['rows']:
        if r['current_source'] != r['source'] or r['current_target'] is None:
            raise RuntimeError(f"Live source/target changed since verification: {r['id']}")
    project_fixes=corrections.get(pid,{})
    for source in project_fixes:
        matches=[r for r in p['rows'] if r['current_source']==source]
        if len(matches)!=1: raise RuntimeError(f'{pid}: expected one row for {source!r}, got {len(matches)}')
        matches[0]['corrected_target']=project_fixes[source]
    translation_patches=[]
    flag_patches=[]
    for r in p['rows']:
        target=r.get('corrected_target',r['current_target'])
        if target != r['current_target']:
            translation_patches.append({'id':r['id'],'type':'resource_translations','attributes':{'strings':{'other':target}}})
        if r['reviewed_flag'] is not True:
            flag_patches.append({'id':r['id'],'type':'resource_translations','attributes':{'reviewed':True}})
    def send_grouped(items, label):
        per_resource=defaultdict(list)
        for item in items:
            per_resource[byid[item['id']]['resource']].append(item)
        succeeded=0; denied=[]; errors=[]
        for rid,batchitems in per_resource.items():
            for i in range(0,len(batchitems),80):
                batch=batchitems[i:i+80]
                resp=requests.patch(f'{BASE}/resource_translations',headers=H,json={'data':batch},timeout=120)
                if resp.ok:
                    succeeded += len(batch); continue
                if resp.status_code==403:
                    denied.extend(x['id'] for x in batch)
                else:
                    errors.append({'resource':rid,'status':resp.status_code,'detail':resp.text[:400]})
        return succeeded,denied,errors
    translated,translation_denied,translation_errors=send_grouped(translation_patches,'translations')
    flagged,review_denied,review_errors=send_grouped(flag_patches,'reviewed')
    p['reconciliation']=f"active; {translated} translation edits applied; {flagged} review flags applied; {len(review_denied)} review flags denied by permissions"
    p['translations_corrected']=translated
    p['review_flags_submitted']=flagged
    p['review_flags_denied']=len(review_denied)
    p['permission_denied_ids']=review_denied
    p['translation_permission_denied_ids']=translation_denied
    p['api_write_errors']=translation_errors+review_errors
(ROOT/'prior-receipt-verification.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'projects':len(summary['projects']),'active_projects_updated':sum(x.get('review_flags_submitted',0)>0 for x in summary['projects']),'review_flags_submitted':sum(x.get('review_flags_submitted',0) for x in summary['projects']),'translation_corrections':sum(x.get('translations_corrected',0) for x in summary['projects'])},ensure_ascii=False))
