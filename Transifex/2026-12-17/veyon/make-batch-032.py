import json
from pathlib import Path
P=Path(__file__).parent
rows=json.loads((P/'live-rows.json').read_text()); rows=[r for r in rows if r['resource'].endswith(':admin-manual')][500:550]
T={
1:'Använda LDAP-bakändar',
2:'När LDAP-integreringen har konfigurerats och testats kan LDAP-bakändarna aktiveras. Då behöver du anpassa :ref:`katalogen över nätverksobjekt <RefNetworkObjectDirectory>` och användargruppsbakänden för :ref:`datoråtkomstkontrollen <ComputerAccessControl>`. Plats- och datorinformationen från LDAP-katalogen används i Veyon Master först när katalogen över nätverksobjekt har växlats till *LDAP*.',
3:'När du har bytt bakände för datoråtkomstkontrollen bör du kontrollera alla tidigare konfigurerade åtkomstregler noggrant. Grupp- och platsinformationen ändras, vilket innebär att reglerna i många fall inte längre gäller eller inte tillämpas korrekt.',
4:'Veyons :ref:`kommandoradsgränssnitt <CommandLineInterface>` har flera LDAP-specifika funktioner. Alla funktionerna finns i modulen ``ldap``. Du kan visa en lista över alla kommandon med ``veyon-cli ldap help`` och hjälptexten för ett visst kommando med ``veyon-cli ldap help <command>``.',
5:'Med det här kommandot kan du automatiskt fastställa bas-DN:et och spara det permanent i konfigurationen. Ange URL:en till en LDAP-server och eventuellt ett attribut för namnkontext som parametrar:',
6:'Specialtecken som ``@`` och ``:`` – särskilt i lösenord – kan anges med URL-kodning (`percent-encoding <https://en.wikipedia.org/wiki/Percent-encoding>`_).',
7:'Med det här kommandot kan du söka efter LDAP-objekt (``locations``, ``computers``, ``groups``, ``users``). Det används främst för testning, men kan även användas när du utvecklar skript för systemintegrering.',
19:'LDAP-organisationsenheter',
20:'Rekursiva sökningar',
24:'Fullständiga domännamn (FQDN)',
26:'Datorns plats',
27:'Objektfilter',
28:'LDAP-objektfilter',
29:'LDAP-filter',
32:'LDAP-bakände',
35:'På Windows kan program som standard inte generera *Secure Attention Sequence* (Ctrl+Alt+Del), alltså simulera en tangenttryckning på dessa tangenter. När du aktiverar det här alternativet skrivs en princip till Windows-registret som ändrar beteendet. Vi rekommenderar att du låter alternativet vara aktiverat så att du kan skicka :kbd:`Ctrl+Alt+Del` när du fjärrstyr en dator. Annars kan det bli omöjligt att låsa upp en fjärrstyrd dator eller logga in som användare, eftersom du i de flesta fall först måste trycka på :kbd:`Ctrl+Alt+Del`.',
37:'Program (eller särskilda verktyg) kan ibland, avsiktligt eller oavsiktligt, störa Veyons mekanismer för skärmbildstagning. Då visar Veyon en svart skärm trots att användaren kan se och använda skrivbordet som vanligt. Veyon kan då korrigera egenskaperna för det problematiska fönstret, avsluta processen som hör till fönstret eller logga ut användaren. Välj åtgärd utifrån önskat beteende:',
39:' :guilabel:`Korrigera fönsteregenskaper`: egenskaperna för det problematiska fönstret korrigeras.'.strip(),
40:' :guilabel:`Avsluta tillhörande process`: processen som hör till det störande fönstret avslutas.'.strip(),
42:'Inställningen sparas i konfigurationsnyckeln ``Windows/InterferingWindowsHandling``. En inställning från en äldre version av Veyon (nyckeln ``Windows/InterferingWindowHandling``) följer inte med vid uppgraderingen. Du måste därför konfigurera den igen.',
44:'Veyon har två mekanismer för att autentisera användare i Windows (det vill säga verifiera användarnamn och lösenord) när :ref:`inloggningsautentisering <ConfLogonAuthentication>` används. Standardmekanismen har fungerat väl i många år. Den bygger på `Security Support Provider Interface <https://en.wikipedia.org/wiki/Security_Support_Provider_Interface>`_ och fungerar i nästan alla miljöer. Testa mekanismen i din miljö genom att välja :guilabel:`Inloggningsautentisering` som :ref:`autentiseringsmetod <RefAuthentication>` och klicka på :guilabel:`Testa`.',
46:'Om standardmekanismen inte fungerar i din miljö kan du prova en alternativ reservmekanism. Den använder en funktion på hög nivå i operativsystemet för att internt logga in nätverksanvändaren och verifiera användaruppgifterna. Inloggningen kan ta längre tid än autentiseringen med standardmekanismen. Använd därför reservmekanismen endast i sista hand.'
}
# Map selected local rows by their 1-based position in this 50-row batch.
proposals=[]
for j,text in T.items():
 r=rows[j-1]; old=r['target_forms']
 proposals.append({'row':500+j,'translation_id':r['translation_id'],'resource':r['resource'],'source':r['source_forms'],'old':old,'target':text,'basis':'Manual row-by-row review of Veyon admin manual; preserve RST, commands and labels; use Swedish technical terms.'})
(P/'review-batch-032.json').write_text(json.dumps(proposals,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-032-input.txt').write_text('\n'.join(p['target'] for p in proposals)+'\n')
print('proposals',len(proposals))
