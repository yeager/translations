from pathlib import Path
import yaml,csv,re,collections
p=Path(__file__).resolve().parents[1]
fix={
'Link %{provider} to your Dawarich account':'Länka %{provider} till ditt Dawarich-konto',
'We found an existing Dawarich account for %{email}. Enter your password to link your %{provider} identity to that account and sign in.':'Vi hittade ett befintligt Dawarich-konto för %{email}. Ange ditt lösenord för att länka din %{provider}-identitet till kontot och logga in.',
'to your Dawarich account':'till ditt Dawarich-konto',
'We found an existing Dawarich account for':'Vi hittade ett befintligt Dawarich-konto för',
'. Enter your password to link your':'. Ange ditt lösenord för att länka din',
'identity to that account and sign in.':'-identitet till det kontot och logga in.',
'Email me a confirmation link instead':'Skicka mig en bekräftelselänk via e-post i stället',
'Reset it':'Återställ det','go back to sign in':'gå tillbaka till inloggningen',
'Confirm account linking':'Bekräfta kontolänkning','Link %{provider} and sign in':'Länka %{provider} och logga in',
'You can confirm your account email through the link below:':'Du kan bekräfta kontots e-postadress via länken nedan:',
'Confirm my account':'Bekräfta mitt konto',
"We're contacting you to notify you that your email is being changed to":'Vi kontaktar dig för att meddela att din e-postadress ändras till',
"We're contacting you to notify you that your email has been changed to":'Vi kontaktar dig för att meddela att din e-postadress har ändrats till',
"We're contacting you to notify you that your password has been changed.":'Vi kontaktar dig för att meddela att ditt lösenord har ändrats.',
'We received a request to reset the password for your Dawarich account. Use the link below to choose a new one.':'Vi fick en begäran om att återställa lösenordet för ditt Dawarich-konto. Använd länken nedan för att välja ett nytt.',
'This link expires in %{hours} hours.':'Den här länken upphör att gälla om %{hours} timmar.',
"If you didn't request this, please ignore this email.":'Om du inte begärde detta kan du bortse från meddelandet.',
"Your password won't change until you access the link above and create a new one.":'Ditt lösenord ändras först när du öppnar länken ovan och skapar ett nytt.',
'Your account has been locked due to an excessive number of unsuccessful sign in attempts.':'Ditt konto har låsts på grund av för många misslyckade inloggningsförsök.',
'Click the link below to unlock your account:':'Klicka på länken nedan för att låsa upp kontot:',
'Unlock my account':'Lås upp mitt konto','Enter your new password below.':'Ange ditt nya lösenord nedan.',
"Enter your email address and we'll send you instructions to reset your password.":'Ange din e-postadress så skickar vi instruktioner för att återställa lösenordet.',
'Send me reset password instructions':'Skicka instruktioner för lösenordsåterställning',
'Show API key and QR code':'Visa API-nyckel och QR-kod','Sign out and sign in again to view the key':'Logga ut och logga in igen för att visa nyckeln',
'Current API key':'Aktuell API-nyckel','Docs:':'Dokumentation:','Scan with Dawarich app':'Skanna med Dawarich-appen',
'Usage examples':'Användningsexempel','Dawarich iOS or Android app':'Dawarich-appen för iOS eller Android',
'Provide your instance URL:':'Ange instansens URL:','And provide your API key:':'Och ange din API-nyckel:',
'API documentation':'API-dokumentation','Generate new API key':'Skapa ny API-nyckel',
'Are you sure? This will invalidate the current API key.':'Är du säker? Den nuvarande API-nyckeln blir ogiltig.',
'You have used %{used} points of %{limit} available.':'Du har använt %{used} av %{limit} tillgängliga punkter.',
'Update your email address and password from one place.':'Ändra din e-postadress och ditt lösenord på ett ställe.',
'Connected with':'Ansluten med','Currently waiting confirmation for':'Väntar på bekräftelse för',
'(leave blank to keep the current one)':'(lämna tomt för att behålla det nuvarande)',
'characters minimum)':'tecken minst)', '(required to confirm your changes)':'(krävs för att bekräfta ändringarna)',
'(only needed to change your email or password. Never set a password? Sign out and use “Forgot your password?”)':'(behövs bara för att ändra e-post eller lösenord. Har du aldrig angett ett lösenord? Logga ut och välj ”Glömt ditt lösenord?”)',
"(only needed to change your email or password. Never set a password? Ask the server's administrator to set one in Settings, Users.)":'(behövs bara för att ändra e-post eller lösenord. Har du aldrig angett ett lösenord? Be serveradministratören ange ett under Inställningar → Användare.)',
'Import your data':'Importera dina data',
'Upload a ZIP file containing your exported Dawarich data to restore your points, trips, and settings. Integration connections (Immich, Photoprism, AirTrail, TeslaMate) are not restored; reconnect them in Settings → Integrations.':'Ladda upp en ZIP-fil med dina exporterade Dawarich-data för att återställa punkter, resor och inställningar. Anslutningar till integrationer (Immich, Photoprism, AirTrail, TeslaMate) återställs inte. Anslut dem igen under Inställningar → Integrationer.',
'Select ZIP archive':'Välj ZIP-arkiv','File will be uploaded directly to storage. Please be patient during upload.':'Filen laddas upp direkt till lagringen. Vänta medan uppladdningen pågår.',
'Trial status':'Provperiodens status','Plan usage':'Användning av planen',
"Your signup isn't complete yet — finish setting up your subscription to start your trial.":'Registreringen är inte klar än. Slutför prenumerationen för att starta provperioden.',
'Change plan, update your payment method, or cancel your subscription on Manager.':'Byt plan, uppdatera betalningsmetoden eller avsluta prenumerationen i Manager.',
'Manage your subscription, change plan, or update billing on Manager.':'Hantera prenumerationen, byt plan eller uppdatera faktureringsuppgifterna i Manager.',
'Use your API key for clients, imports, and external integrations.':'Använd din API-nyckel för klienter, importer och externa integrationer.',
'Data tools':'Dataverktyg','Export a backup or restore a previous archive.':'Exportera en säkerhetskopia eller återställ ett tidigare arkiv.',
'Import my data':'Importera mina data','Deleting your account is permanent and removes all your data.':'Om du raderar kontot tas alla dina data bort permanent.',
'Cancel my account':'Radera mitt konto','This is permanent and removes all your data. This cannot be undone.':'Alla dina data tas bort permanent. Det går inte att ångra.',
"We'll email you a link to confirm — your account is deleted only after you click it.":'',
'This is permanent and removes all your data. This cannot be undone. We\'ll email you a link to confirm — your account is deleted only after you click it.':'Alla dina data tas bort permanent. Det går inte att ångra. Vi skickar en bekräftelselänk via e-post. Kontot raderas först när du klickar på den.',
'Type your email (':'Ange din e-postadress (',') to confirm':') för att bekräfta',
'Enter your current password to confirm':'Ange ditt nuvarande lösenord för att bekräfta',
'Manage subscription':'Hantera prenumeration','Export my data':'Exportera mina data',
'Are you sure you want to export your data?':'Är du säker på att du vill exportera dina data?',
'Email me the confirmation link':'Skicka bekräftelselänken via e-post',
'Join %{family}!':'Gå med i %{family}!','You\'ve been invited by':'Du har blivit inbjuden av',
'to join their family. Create your account to accept the invitation and start sharing location data.':'att gå med i familjen. Skapa ett konto för att acceptera inbjudan och börja dela platsdata.',
'Almost there':'Snart klart','Only a few steps left until you get control over your location data.':'Bara några steg återstår innan du får kontroll över dina platsdata.',
'Use the form on this page.':'Använd formuläret på den här sidan.',
'Configure your mobile app':'Konfigurera mobilappen','Record new locations with the Dawarich app or OwnTracks.':'Registrera nya positioner med Dawarich-appen eller OwnTracks.',
'Import your history':'Importera din historik','Add your Google Timeline export and older GPX or GeoJSON files.':'Lägg till din export från Google Tidslinje och äldre GPX- eller GeoJSON-filer.',
'Your email (%{email}) will be used for this account':'Din e-postadress (%{email}) används för det här kontot',
'%{count} characters minimum':'Minst %{count} tecken','Password Confirmation':'Bekräfta lösenord',
'How do you plan to use Dawarich?':'Hur tänker du använda Dawarich?',
'I want to use the cloud version':'Jag vill använda molnversionen',
"I'm self-hosting and exploring the demo":'Jag kör själv och utforskar demon',
'Create Account & Join Family':'Skapa konto och gå med i familjen',
'Sign in to join %{family}!':'Logga in för att gå med i %{family}!',
'to join their family. Sign in to your account to accept the invitation.':'att gå med i familjen. Logga in på ditt konto för att acceptera inbjudan.',
"Don't have an account yet?":'Har du inget konto ännu?',
'Log in to your location history':'Logga in på din platshistorik','Take control of your location data':'Ta kontroll över dina platsdata',
'Your whole history on one map':'Hela din historik på en karta','See every point, route and visit on an interactive map.':'Se varje punkt, rutt och besök på en interaktiv karta.',
'Bring your data with you':'Ta med dina data','Import from Google Timeline, OwnTracks, GPX, GeoJSON and more.':'Importera från Google Tidslinje, OwnTracks, GPX, GeoJSON med mera.',
"See where you've been":'Se var du har varit','Countries, cities and distance, broken down by year and month.':'Länder, städer och avstånd, uppdelade efter år och månad.',
'Your data stays yours':'Dina data förblir dina','No ads, and your location history is never sold.':'Inga annonser och din platshistorik säljs aldrig.',
"Sign in using your organization's identity provider":'Logga in via organisationens identitetsleverantör',
'Create one here':'Skapa ett här','Sign in & Accept Invitation':'Logga in och acceptera inbjudan',
'Enter the 6-digit code from your authenticator app to continue.':'Ange den sexsiffriga koden från autentiseringsappen för att fortsätta.',
'Authentication code':'Autentiseringskod','You can also use a backup code.':'Du kan också använda en reservkod.',
'Back to login':'Tillbaka till inloggningen',"Didn't receive unlock instructions?":'Fick du inga instruktioner för upplåsning?',
"Forgot your password or locked out? Ask the server's administrator.":'Glömt lösenordet eller utelåst? Kontakta serveradministratören.',
'Resend unlock instructions':'Skicka upplåsningsinstruktionerna igen',
"Enter your email address and we'll send you instructions to unlock your account.":'Ange din e-postadress så skickar vi instruktioner för att låsa upp kontot.',
}
path=p/'main-draft/sv.yml'
d=yaml.safe_load(path.read_text())
with (p/'qa/main-draft-review.tsv').open() as h: rows=list(csv.DictReader(h,delimiter='\t'))
source=yaml.safe_load((p/'upstream/config/locales/en.yml').read_text())['en']
for r in rows:
 if r['English'] not in fix:continue
 val=fix[r['English']]
 if not val:continue
 cur=d['sv']
 for k in r['key'].split('.')[:-1]: cur=cur[int(k)] if isinstance(cur,list) else cur[k]
 k=r['key'].split('.')[-1]
 if isinstance(cur,list):cur[int(k)]=val
 else:cur[k]=val
 r['Swedish draft']=val;r['origin']='Contextual correction';r['review']='context reviewed'
path.write_text(yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=110))
with (p/'qa/main-draft-review.tsv').open('w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0].keys(),delimiter='\t');w.writeheader();w.writerows(rows)
print('context-reviewed',sum(r['review']=='context reviewed' for r in rows))
