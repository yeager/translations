from pathlib import Path
import json
p=Path(__file__).resolve().parent/'proposed/frontend/src/lang/sv-SE.json'
d=json.loads(p.read_text())
fix={
'Create your admin account':'Skapa ditt administratörskonto',
'PasswordsDoNotMatch':'Lösenorden stämmer inte överens.',
'Repeat Password':'Upprepa lösenordet',
'signedInDispDisabled':'Autentisering inaktiverad.',
'addFirstStackMsg':'Skapa din första stack med Compose!',
'downStack':'Stoppa och inaktivera','discardStack':'Förkasta ändringar',
'cancel':'Avbryt','stackNotManagedByDockgeMsg':'Den här stacken hanteras inte av Dockge.',
'general':'Allmänt','scanFolder':'Skanna stackmappen','dockerImage':'Avbildning',
'restartPolicyUnlessStopped':'Om den inte stoppats','restartPolicyOnFailure':'Vid fel','restartPolicy':'Omstartspolicy',
'disableauth.message1':'Är du säker på att du vill {disableAuth}?',
'disableauth.message2':'Det är avsett för scenarier {scenarios}',
'scenarios':'där du tänker använda autentisering från tredje part',
'passwordNotMatchMsg':'De angivna lösenorden stämmer inte överens.',
'autoGet':'Hämta automatiskt','applyToYAML':'Tillämpa på YAML',
'Please use this option carefully!':'Använd det här alternativet med försiktighet!',
'Enable Auth':'Aktivera autentisering','Disable Auth':'Inaktivera autentisering',
'I understand, please disable':'Jag förstår, inaktivera',
'Lowercase only':'Endast gemener','Convert to Compose':'Konvertera till Compose','Docker Run':'Docker Run',
'reverseProxyMsg1':'Använder du en omvänd proxy?','reverseProxyMsg2':'Se hur du konfigurerar den för WebSocket',
'Lost connection to the socket server. Reconnecting...':'Anslutningen till socketservern bröts. Återansluter…',
'url':'URL:er','dockgeAgent':'Dockge-agent','currentEndpoint':'Aktuell','dockgeURL':'Dockge-URL (t.ex. http://127.0.0.1:5001)',
'agentOnline':'Online','agentOffline':'Offline','connect':'Anslut',
'removeAgentMsg':'Är du säker på att du vill ta bort den här agenten?',
'name':'Dockge-agentens visningsnamn','updatedName':'Nytt visningsnamn för Dockge-agenten',
'Deployed':'Distribuerad','Downed':'Nedstängd',
'CurrentHostname':'(Inte angivet: använd aktuellt värdnamn)',
'New Container Name...':'Nytt containernamn…','Network name...':'Nätverksnamn…',
'NoNetworksAvailable':'Inga nätverk är tillgängliga. Lägg först till interna nätverk eller aktivera externa nätverk på höger sida.',
'memory':'Minne','Console is not enabled':'Konsolen är inte aktiverad',
'ConsoleNotEnabledMSG1':'Konsolen är ett kraftfullt verktyg som låter dig köra valfria kommandon, till exempel {docker} och {rm}, i Dockge-containern via det här webbgränssnittet.',
'ConsoleNotEnabledMSG2':'Det kan vara farligt eftersom Dockge-containern är ansluten till värdens Docker-daemon. Kommandon som {rmRf} kan också slå ut Dockge.',
'dockerCode':'docker','confirmLeaveStack':'Du redigerar en stack. Är du säker på att du vill lämna sidan?',
}
for k,v in fix.items():
 assert k in d,k
 d[k]=v
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print('corrected',len(fix))
