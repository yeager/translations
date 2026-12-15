import json
from pathlib import Path
import requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());sel=rows[1240:1412]
fix={
'The time window used to count recent account recovery attempts. If the number of attempts exceed recovery_max_attempts within this period, further attempts will be rate-limited. (Format: hours=1;minutes=2;seconds=3).':'Tidsperiod som används för att räkna nyliga kontåterställningsförsök. Om antalet försök under perioden överstiger recovery_max_attempts begränsas ytterligare försök (format: hours=1;minutes=2;seconds=3).',
'Email Stages':'E-postfaser',
'Successfully verified Email.':'E-postadressen har verifierats.',
'Email sent.':'E-postmeddelandet har skickats.',
'Email Successfully sent.':'E-postmeddelandet har skickats.',
'Send email.':'Skicka e-post.',
"We're excited to have you get started. First, you need to confirm your account. Just press the button below.":'Välkommen! Bekräfta först kontot genom att klicka på knappen nedan.',
"We're excited to have you get started. First, you need to confirm your account. Just open the link below.":'Välkommen! Bekräfta först kontot genom att öppna länken nedan.',
'This invitation expires %(expires)s.':'Inbjudan upphör att gälla %(expires)s.',
'If you cannot click the button above, please copy and paste the following URL into your browser:':'Om du inte kan klicka på knappen ovan kopierar du följande URL och klistrar in den i webbläsaren:',
'If you cannot click the link above, please copy and paste the following URL into your browser:':'Om du inte kan klicka på länken ovan kopierar du följande URL och klistrar in den i webbläsaren:',
'This email was sent from the notification transport %(name)s.':'Det här e-postmeddelandet skickades via aviseringstransporten %(name)s.',
"If you did not request a password change, please ignore this email. The link above is valid for %(expires)s.":'Om du inte har begärt att ändra lösenordet kan du bortse från det här e-postmeddelandet. Länken ovan är giltig i %(expires)s.',
'When enabled, user fields are matched regardless of their casing.':'När alternativet är aktiverat matchas användarfält oavsett skiftläge.',
'Otherwise, the text that the user entered will be shown':'I annat fall visas texten som användaren angav.',
'Optional enrollment flow, which is linked at the bottom of the page.':'Valfritt registreringsflöde som länkas längst ned på sidan.',
'Optional recovery flow, which is linked at the bottom of the page.':'Valfritt återställningsflöde som länkas längst ned på sidan.',
'Optional passwordless flow, which is linked at the bottom of the page.':'Valfritt lösenordslöst flöde som länkas längst ned på sidan.',
'Identification Stage Source':'Källa för identifieringsfas',
'Identification Stage Sources':'Källor för identifieringsfas',
'If this flag is set, this Stage will jump to the next Stage when no Invitation is given. By default this Stage will cancel the Flow when no invitation is given.':'Om flaggan aktiveras går fasen vidare till nästa fas när ingen inbjudan har angetts. Som standard avbryter fasen flödet om ingen inbjudan har angetts.',
'When enabled, the invitation will be deleted after usage.':'När alternativet är aktiverat tas inbjudan bort efter användning.',
'Optional fixed data to enforce on user enrollment.':'Valfria fasta uppgifter som måste anges när användaren registrerar sig.',
'Invalid invite/invite not found':'Ogiltig inbjudan eller inbjudan hittades inte',
'Selection of backends to test the password against.':'Välj vilka lösenordssystem lösenordet ska kontrolleras mot.',
'How many attempts a user has before the flow is canceled. This only cancels the flow, it does not lock the user\'s password.':'Hur många försök användaren får innan flödet avbryts. Detta avbryter bara flödet och låser inte användarens lösenord.',
'How many consecutive failed attempts lock the user\'s password until an administrator unlocks it. Set to 0 to never lock.':'Efter hur många misslyckade försök i rad användarens lösenord låses tills en administratör låser upp det. Ange 0 om det aldrig ska låsas.',
'Warning shown when the user has one password attempt remaining. Leave blank to show no warning.':'Varning som visas när användaren bara har ett lösenordsförsök kvar. Lämna tomt om ingen varning ska visas.',
'Message shown when the user\'s password has been locked. Leave blank to show a generic authentication error.':'Meddelande som visas när användarens lösenord har låsts. Lämna tomt om ett allmänt autentiseringsfel ska visas.',
'When enabled, provides a \'show password\' button with the password input field.':'När alternativet är aktiverat visas en knapp för att visa lösenordet bredvid lösenordsfältet.',
'Password Device':'Lösenordsenhet',
'Password Devices':'Lösenordsenheter',
'Text: Simple Text input':'Text: enkel textinmatning',
'Text (read-only): Simple Text input, but cannot be edited.':'Text (skrivskyddad): enkel textinmatning som inte kan redigeras.',
'Username: Same as Text input, but checks for and prevents duplicate usernames.':'Användarnamn: som textinmatning, men kontrollerar och förhindrar dubbletter av användarnamn.',
'Password: Masked input, multiple inputs of this type on the same prompt need to be identical.':'Lösenord: maskerad inmatning. Flera inmatningsfält av den här typen i samma formulär måste innehålla samma värde.',
'Password with show button: Masked input w/show button, multiple inputs of this type on the same prompt need to be identical.':'Lösenord med visningsknapp: maskerad inmatning med en knapp för att visa lösenordet. Flera sådana fält i samma formulär måste innehålla samma värde.',
'Separator: Static Separator Line':'Avdelare: statisk avdelarlinje',
'Static: Static value, displayed as-is.':'Statiskt värde: visas som det är.',
'Alert (Info): Static alert box with info styling':'Informationsruta: statisk ruta med informationsformat',
'Alert (Warning): Static alert box with warning styling':'Varningsruta: statisk ruta med varningsformat',
'Alert (Danger): Static alert box with danger styling':'Felruta: statisk ruta med felmeddelandeformat',
'authentik: Selection of locales authentik supports':'authentik: urval av språkversioner som authentik stöder',
'Optionally pre-fill the input with an initial value. When creating a fixed choice field, enable interpreting as expression and return a list to return multiple default choices.':'Fyll vid behov i ett startvärde. Om du skapar ett fält med fasta val kan du aktivera tolkning som uttryck och returnera en lista för att ange flera standardval.',
'Prompt':'Fråga',
'Prompts':'Frågor',
'Prompt Stage':'Frågefas',
'Prompt Stages':'Frågefaser',
'Prompt Stage Field':'Fält för frågefas',
'Prompt Stage Fields':'Fält för frågefas',
'Prompt Stage Validation Policy':'Valideringspolicy för frågefas',
'Prompt Stage Validation Policys':'Valideringspolicyer för frågefas',
'Target URL should be present when mode is Static.':'Mål-URL måste anges när läget är statiskt.',
'Target Flow should be present when mode is Flow.':'Målflöde måste anges när läget är flöde.',
'Redirect Stage':'Omdirigeringsfas',
'Redirect Stages':'Omdirigeringsfaser',
'Bind sessions created by this stage to the configured network':'Knyt sessioner som skapas i den här fasen till det konfigurerade nätverket.',
'Bind sessions created by this stage to the configured GeoIP location':'Knyt sessioner som skapas i den här fasen till den konfigurerade GeoIP-platsen.',
'Offset the session will be extended by when the user picks the remember me option. Default of 0 means that the remember me option will not be shown. (Format: hours=-1;minutes=-2;seconds=-3)':'Tidsperiod som sessionen förlängs med när användaren väljer ”Kom ihåg mig”. Standardvärdet 0 innebär att alternativet inte visas (format: hours=-1;minutes=-2;seconds=-3).',
'When set to a non-zero value, authentik will save a cookie with a longer expiry,to remember the device the user is logging in from. (Format: hours=-1;minutes=-2;seconds=-3)':'Om ett värde skilt från 0 anges sparar authentik en kaka med längre giltighetstid för att komma ihåg enheten som användaren loggar in från (format: hours=-1;minutes=-2;seconds=-3).',
'No Pending user to login.':'Det finns ingen väntande användare att logga in.',
'Only internal users can be added to user switching.':'Endast interna användare kan läggas till vid användarbyte.',
'When set, newly created users are inactive and cannot login.':'Om alternativet aktiveras är nya användare inaktiva och kan inte logga in.',
'Optionally add newly created users to this group.':'Lägg vid behov till nya användare i den här gruppen.',
'User Write Stage':'Fas för att skriva användardata',
'User Write Stages':'Faser för att skriva användardata',
'No Pending data.':'Det finns inga väntande data.',
'Tasks that must complete for this task to run.':'Uppgifter som måste slutföras innan den här uppgiften kan köras.',
'Retry failed task':'Försök köra den misslyckade uppgiften igen',
'Worker status':'Arbetarstatus',
'Worker statuses':'Arbetarstatusar',
'Unique schedule identifier':'Unik schemaläggningsidentifierare',
'User schedule identifier':'Användarens schemaläggningsidentifierare',
'Manually trigger a schedule':'Starta ett schema manuellt',
'Remove old worker statuses.':'Ta bort gamla arbetarstatusar.',
'object ID':'Objekt-ID',
'Group channel':'Gruppkanal',
'Group channels':'Gruppkanaler',
'Task last modified time':'Tidpunkt då uppgiften senast ändrades',
'Number of retries':'Antal återförsök',
'Planned execution time':'Planerad körningstid',
'Result expiry time':'Tidpunkt då resultatet upphör att gälla',
'%(value)s is not a valid crontab':'%(value)s är inte ett giltigt crontab-uttryck',
'Args to send to the actor':'Argument som ska skickas till aktören',
'Kwargs to send to the actor':'Nyckelordsargument som ska skickas till aktören',
'When to schedule tasks':'När uppgifter ska schemaläggas',
'Pause this schedule':'Pausa schemat',
}
changes=[];review=[]
for i,r in enumerate(sel,1241):
 src=r['source_forms'].get('other','');tgt=r['target_forms'].get('other','')
 if src in fix and fix[src]!=tgt:changes.append({'id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source':src,'old_target_forms':r['target_forms'],'target_forms':{'other':fix[src]}})
 review.append({'row_number':i,'translation_id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source_forms':r['source_forms'],'target_forms':r['target_forms'],'row_reviewed':True,'changed_this_project_review':src in fix and fix[src]!=tgt})
(root/'line-review-coverage-backend-1241-1412.json').write_text(json.dumps({'project':'o:authentik:p:authentik','resource':'backend','locale':'sv_SE','scope':'rows 1241–1412 in API order','reviewed_rows':len(review),'rows':review},ensure_ascii=False,indent=2)+'\n')
(root/'reviewed-batch-021.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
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
(root/'reviewed-batch-021-readback.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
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
