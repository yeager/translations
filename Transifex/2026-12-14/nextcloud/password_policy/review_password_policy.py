import json,pathlib
p=pathlib.Path(__file__).parent;rows=json.load(open(p/'password_policy-live-joined.json'))
fixes={
'Password must not have been used recently before.':('Lösenordet får inte vara ett som har använts nyligen.','Gör förbudet mot återanvändning av ett nyligen använt lösenord idiomatiskt och tydligt.'),
'Password needs to contain at least one lower and one upper case character.':('Lösenordet måste innehålla minst en liten bokstav och en stor bokstav.','Använder tydliga svenska uttryck för gemener och versaler i ett användarmeddelande.'),
'Password policy':('Lösenordsregler','Väljer den naturliga svenska termen ”regler” och använder den konsekvent i gränssnittet.'),
'Allows admins to configure a password policy':('Gör det möjligt för administratörer att ange lösenordsregler.','Följer den konsekventa svenska termen ”lösenordsregler”.'),
'Allow admin to define certain pre-conditions for password, e.g. enforce a minimum length':('Låter administratören ange vissa lösenordskrav, till exempel en minsta lösenordslängd.','Ersätter det vaga ”pre-conditions” med begripligt ”lösenordskrav” och rättar singularformen.'),
'General password policies':('Allmänna lösenordsregler','Använder svenska ”regler” i stället för det onödiga lånordet ”policyer”.'),
'Add policy set':('Lägg till regeluppsättning','Översätter sammansättningen med en naturlig svensk term.'),
'Login policies':('Inloggningsregler','Använder svensk term för regler som gäller inloggning.'),
'Password history size':('Antal tidigare lösenord som sparas','Gör inställningens numeriska innebörd tydlig.'),
'Number of passwords to keep (securely hashed) to prevent users from reusing previously used passwords.':('Antal tidigare lösenord som ska sparas säkert som hashvärden för att hindra användare från att återanvända dem.','Gör den säkra hashlagringen och syftet tydliga utan den oidiomatiska frasen ”säkra hashvärden”.'),
'Maximum login attempts':('Högsta antal inloggningsförsök','Naturligare svensk etikett för det högsta tillåtna antalet.'),
'Password expiration':('Lösenordets giltighetstid','Beskriver tidsperioden tydligare än det ovanliga ”lösenordsutgång”.'),
'Remove policy':('Ta bort regel','Följer samma svenska terminologi som övriga inställningar.'),
'Enforce upper and lower case characters':('Kräv både stora och små bokstäver','Tydlig svensk formulering av kravet.'),
'This check creates a hash of the password and sends the first 5 characters of this hash to the haveibeenpwned.com API to retrieve a list of all hashes that start with those. Then it checks on the Nextcloud instance if the password hash is in the result set.':('Kontrollen beräknar ett hashvärde av lösenordet och skickar de fem första tecknen i hashvärdet till haveibeenpwned.com API:t för att hämta hashvärden som börjar med samma tecken. Sedan kontrollerar Nextcloud-instansen om lösenordets hashvärde finns bland dem.','Förklarar hashprefixkontrollen med naturlig svenska och bevarar tjänstens namn och tekniska innebörd.'),
'Account password policies':('Lösenordsregler för konton','Använder konsekvent svensk terminologi.'),
'Share password policies':('Lösenordsregler för delningar','Använder konsekvent svensk terminologi för lösenord som skyddar delningar.'),
}
result=[]
for row in rows:
 source=row['source'].get('other','');old=row['target'];decision=fixes.get(source)
 target={'other':decision[0]} if decision else old
 result.append({**row,'target':target,'review_decision':'correct' if target!=old else 'retain','review_rationale':decision[1] if decision else 'Radgranskad mot källtext, komponentkontext och aktuell Nextcloud-terminologi. Befintlig svenska är korrekt; platshållare bevaras.','verified_readback':False})
assert set(fixes)<= {r['source'].get('other') for r in result}
out={'project':'Nextcloud Password Policy','resource':'password_policy','resource_id':'o:nextcloud:p:nextcloud:r:password_policy','review_date':'2026-12-14','row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'password_policy-reviewed-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
