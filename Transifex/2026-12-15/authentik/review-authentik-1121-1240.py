import json
from pathlib import Path
import requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());sel=rows[1120:1240]
fix={
'Telegram bot token':'Token för Telegram-bot',
'Telegram Source Property Mapping':'Egenskapsmappning för Telegram-källa',
'Telegram Source Property Mappings':'Egenskapsmappningar för Telegram-källa',
'User Telegram Source Connections':'Användaranslutningar för Telegram-källa',
'Group Telegram Source Connection':'Gruppanslutning för Telegram-källa',
'Group Telegram Source Connections':'Gruppanslutningar för Telegram-källa',
'An internal error occurred while importing devices.':'Ett internt fel uppstod när enheterna importerades.',
'Duo Authenticator Setup Stages':'Konfigurationsfaser för Duo-autentiserare',
'A Duo user with this username already exists. Ask an administrator to import the existing Duo authenticator or delete the Duo user before enrolling again.':'Det finns redan en Duo-användare med det här användarnamnet. Be en administratör importera den befintliga Duo-autentiseraren eller ta bort Duo-användaren innan du registrerar dig igen.',
'Failed to enroll with Duo. Please contact an administrator.':'Det gick inte att registrera Duo-autentiseraren. Kontakta en administratör.',
'When enabled, global Email connection settings will be used and connection settings below will be ignored.':'När alternativet är aktiverat används de globala inställningarna för e-postanslutning och anslutningsinställningarna nedan ignoreras.',
'Time the token sent is valid (Format: hours=3;minutes=17;seconds=300).':'Giltighetstid för den skickade tokenen (format: hours=3;minutes=17;seconds=300).',
'authentik Sign-in code':'Inloggningskod för authentik',
'Email Authenticator Setup Stages':'Konfigurationsfaser för e-postautentiserare',
'Exception occurred while rendering E-mail template':'Ett undantag uppstod när e-postmallen renderades.',
'Email Device':'E-postenhet',
'Email Devices':'E-postenheter',
'If you did not request this code, please ignore this email. The code above is valid for %(expires)s.':'Om du inte har begärt koden kan du bortse från det här e-postmeddelandet. Koden ovan är giltig i %(expires)s.',
'When enabled, the Phone number is only used during enrollment to verify the users authenticity. Only a hash of the phone number is saved to ensure it is not reused in the future.':'När alternativet är aktiverat används telefonnumret bara vid registreringen för att verifiera användarens identitet. Endast en hash av telefonnumret sparas för att förhindra att det återanvänds.',
'Optionally modify the payload being sent to custom providers.':'Ändra vid behov nyttolasten som skickas till anpassade leverantörer.',
'SMS Authenticator Setup Stages':'Konfigurationsfaser för SMS-autentiserare',
'Static Authenticator Setup Stages':'Konfigurationsfaser för statisk autentiserare',
'8 digits, not compatible with apps like Google Authenticator':'8 siffror, stöds inte av appar som Google Authenticator',
'TOTP Authenticator Setup Stages':'Konfigurationsfaser för TOTP-autentiserare',
'Invalid Token. Please ensure the time on your device is accurate and try again.':'Ogiltig token. Kontrollera att klockan på enheten går rätt och försök igen.',
'Assertion failed':'Verifieringen misslyckades',
'Invalid security key. Please re-register or contact an administrator.':'Ogiltig säkerhetsnyckel. Registrera den igen eller kontakta en administratör.',
'{brand_name} Login request':'Inloggningsbegäran för {brand_name}',
'Stages used to configure Authenticator when user doesn\'t have any compatible devices. After this configuration Stage passes, the user is not prompted again.':'Faser som används för att konfigurera en autentiserare när användaren saknar kompatibla enheter. När användaren har slutfört konfigurationen uppmanas hen inte igen.',
'If any of the user\'s device has been used within this threshold, this stage will be skipped':'Om någon av användarens enheter har använts inom den här tidsgränsen hoppas fasen över.',
'Additional trusted origins for WebAuthn registration. Matched exactly.':'Ytterligare betrodda ursprung för WebAuthn-registrering. Matchas exakt.',
'Authenticator Validation Stages':'Valideringsfaser för autentiserare',
'Authenticator Validate Stage Configuration Stage':'Konfigurationsfas för valideringsfas för autentiserare',
'Authenticator Validate Stage Configuration Stages':'Konfigurationsfaser för valideringsfas för autentiserare',
'No (allowed) MFA authenticator configured.':'Ingen tillåten MFA-autentiserare har konfigurerats.',
'WebAuthn Authenticator Setup Stages':'Konfigurationsfaser för WebAuthn-autentiserare',
'Authenticator WebAuthn Stage Device Type Restriction':'Begränsning av enhetstyp för WebAuthn-autentiseringsfas',
'Authenticator WebAuthn Stage Device Type Restrictions':'Begränsningar av enhetstyp för WebAuthn-autentiseringsfas',
'Public key, acquired your captcha Provider.':'Offentlig nyckel från captcha-leverantören.',
'Private key, acquired your captcha Provider.':'Privat nyckel från captcha-leverantören.',
'When enabled and the received captcha score is outside of the given threshold, the stage will show an error message. When not enabled, the flow will continue, but the data from the captcha will be available in the context for policy decisions':'När alternativet är aktiverat visas ett felmeddelande om poängen från captcha-kontrollen ligger utanför det angivna gränsvärdet. Om alternativet är inaktiverat fortsätter flödet, men captcha-data finns tillgängliga i kontexten för policybeslut.',
'Captcha Stages':'Captcha-faser',
'Failed to validate token':'Det gick inte att verifiera tokenen.',
'Invalid consent token, re-showing prompt':'Ogiltig samtyckestoken. Visar frågan igen.',
'Deny Stage':'Nekandefas',
'Deny Stages':'Nekandefaser',
'Dummy Stage':'Testfas',
'Dummy Stages':'Testfaser',
}
changes=[];review=[]
for i,r in enumerate(sel,1121):
 src=r['source_forms'].get('other','');tgt=r['target_forms'].get('other','')
 if src in fix and fix[src]!=tgt:changes.append({'id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source':src,'old_target_forms':r['target_forms'],'target_forms':{'other':fix[src]}})
 review.append({'row_number':i,'translation_id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source_forms':r['source_forms'],'target_forms':r['target_forms'],'row_reviewed':True,'changed_this_project_review':src in fix and fix[src]!=tgt})
(root/'line-review-coverage-backend-1121-1240.json').write_text(json.dumps({'project':'o:authentik:p:authentik','resource':'backend','locale':'sv_SE','scope':'rows 1121–1240 in API order','reviewed_rows':len(review),'rows':review},ensure_ascii=False,indent=2)+'\n')
(root/'reviewed-batch-020.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
env={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip().strip('"').strip("'")
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
for c in changes:
 u='https://rest.api.transifex.com/resource_translations/'+c['id'];q=s.get(u,timeout=60);q.raise_for_status();v=q.json()['data']['attributes'].get('strings')or{}
 if v!=c['old_target_forms']:raise RuntimeError('live value changed '+c['id'])
 q=s.patch(u,json={'data':{'type':'resource_translations','id':c['id'],'attributes':{'strings':c['target_forms']}}},timeout=60);q.raise_for_status();q=s.get(u,timeout=60);q.raise_for_status();a=q.json()['data']['attributes'];c['readback_forms']=a.get('strings')or{};c['readback_verified']=c['readback_forms']==c['target_forms'];c['reviewed_flag']=a.get('reviewed')
 if not c['readback_verified']:raise RuntimeError('readback mismatch '+c['id'])
(root/'reviewed-batch-020-readback.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
byid={c['id']:c for c in changes}
for r in rows:
 if r['translation_id'] in byid:r['target_forms']=byid[r['translation_id']]['target_forms']
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
for name in ['backend-translations.json','frontend-translations.json']:
 f=root/name;arr=json.loads(f.read_text())
 for t in arr:
  if t['id'] in byid:t['attributes']['strings']=byid[t['id']]['target_forms']
 f.write_text(json.dumps(arr,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'coverage':len(review),'changes':len(changes),'unmatched':sorted(set(fix)-{r['source_forms'].get('other','') for r in sel})},ensure_ascii=False))
