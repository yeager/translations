import json
from pathlib import Path
P=Path('.');rows=[r for r in json.loads((P/'live-rows.json').read_text()) if r['resource'].endswith(':admin-manual')][850:900]
T={
851:'Begränsa åtkomsten till medlemmar i särskilda användargrupper',
852:'I det här läget får endast medlemmar i särskilda användargrupper åtkomst till datorn. Ange vilka grupper som ska ha behörighet i avsnittet :ref:`RefAuthorizedUserGroups`.',
853:'Tillämpa åtkomstregler',
855:'Användargrupper med åtkomst till datorn',
856:'Det här åtkomstkontrolläget är enkelt att konfigurera. Den vänstra listan innehåller alla användargrupper från den valda bakänden. Som standard visas datorns lokala användargrupper. Om :ref:`LDAP/AD-integrering <LDAP>` har konfigurerats visas även LDAP-användargrupper. Välj en eller flera grupper och flytta dem till den högra listan med knapparna mellan listorna. Medlemmarna i grupperna i den högra listan får åtkomst till datorn. Glöm sedan inte att överföra konfigurationen till alla datorer.',
858:'En regeluppsättning för åtkomstkontroll och exempel på användningsfall beskrivs i kapitlet :ref:`Åtkomstregler <AccessControlRules>`.',
862:'Baskatalog för offentliga nyckelfiler',
863:'Den angivna baskatalogen innehåller en underkatalog för varje nyckelnamn, till exempel en användarroll. Den offentliga nyckelfilen ligger i respektive underkatalog, vilket gör det möjligt att ange separata åtkomstbehörigheter för dem. När nycklar skapas eller importeras sparas de offentliga nyckelfilerna i motsvarande underkatalog. Veyon Server använder också den här baskatalogen när den läser in en offentlig nyckelfil för autentisering.',
864:'**Förval:** *%GLOBALAPPDATA%/keys/public*',
865:'Baskatalog för privata nyckelfiler',
866:'Den angivna baskatalogen innehåller en underkatalog för varje nyckelnamn, till exempel en användarroll. Den privata nyckelfilen ligger i respektive underkatalog, vilket gör det möjligt att ange separata åtkomstbehörigheter för dem. När nycklar skapas eller importeras sparas de privata nyckelfilerna i motsvarande underkatalog. Veyon Master söker efter privata nyckelfiler som användaren har åtkomst till i baskatalogen och använder dem för att autentisera mot Veyon Server på klientdatorerna.',
867:'**Förval:** *%GLOBALAPPDATA%/keys/private*',
869:'Listan visar alla autentiseringsnycklar som hittats i nyckelfilskatalogerna. Hantera nycklarna med knapparna :guilabel:`Skapa nyckelpar`, :guilabel:`Ta bort nyckel`, :guilabel:`Importera nyckel`, :guilabel:`Exportera nyckel` och :guilabel:`Ange åtkomstgrupp`. Avsnittet :ref:`Nyckelfilsautentisering <ConfKeyFileAuthentication>` beskriver hur autentisering med nyckelfiler konfigureras.',
871:'På konfigurationssidan för demoservern kan du finjustera inställningar för att förbättra prestandan i demoläget. Ändra dem bara om prestandan inte är tillräcklig eller om det finns begränsad nätverksbandbredd för dataöverföringen.',
872:'Demoservern körs på datorn vars skärm delas, vanligtvis lärardatorn. Alla andra deltagande datorer ansluter via :ref:`demoserverporten <RefNetworkPortNumbers>` (standardport 11400, plus sessions-ID i fleranvändarläget). Inställningarna under :guilabel:`Justerbara inställningar` gäller därför på datorn vars skärm delas.',
873:'Justerbara inställningar',
877:'När skärmen sänds skickas bara de områden som har ändrats till klientdatorerna (inkrementella uppdateringar), vilket minskar nätverkstrafiken. Uppdateringarna skickas separat och asynkront till varje klient. Beroende på bandbredd och fördröjning kan klienterna därför komma ur synk. För att säkerställa att alla klienter visar samma bild skickas hela skärmbilden regelbundet som en *nyckelbildruta*. Den skickas till samtliga klienter när intervallet för nyckelbildrutor löper ut. Ju kortare intervallet är, desto högre blir processor- och nätverksbelastningen.',
880:'Demoservern lagrar alla skärmuppdateringar i en intern buffert innan de skickas vidare till klienterna. Det här värdet anger en mjuk gräns för hur mycket minne bufferten mellan två nyckelbildrutor får använda. När gränsen överskrids försöker servern skicka en ny nyckelbildruta, även om intervallet inte har löpt ut. Bufferten behåller dock alla data. Den återställs först om mängden data blir dubbelt så stor som gränsvärdet (den hårda gränsen). Öka värdet om skärmsändningen ofta avbryts eller fördröjs.',
882:'Bandbreddsgräns',
883:'Från och med Veyon 4.8 kan du begränsa den totala bandbredden för skärmsändning. Veyon mäter bandbredden mellan två nyckelbildrutor och jämför den med gränsvärdet. Om den överskrids sänker demoservern bildkvaliteten så att mindre data skickas till klienterna. Om bandbredden i stället understiger 80 % av gränsvärdet höjs bildkvaliteten igen.',
884:'Från och med Veyon 4.9.7 anpassas bandbredden automatiskt efter nätverksanslutningen och dess hastighet, om inte värdet har ändrats manuellt.',
886:'Minska uppdateringsfrekvensen för miniatyrbilder medan demoläget pågår',
887:'Medan demoläget pågår uppdateras miniatyrbilderna av de datorer som tar emot sändningen i Veyon Master bara var femte sekund och med lägsta bildkvalitet. Det minskar belastningen på nätverket och processorn. Inaktivera det här alternativet om miniatyrbilderna i stället ska uppdateras enligt inställningen på konfigurationssidan :ref:`Veyon Master <RefMaster>`.',
889:'På den här konfigurationssidan kan du fördefiniera program och webbplatser. De blir sedan tillgängliga för Veyon Masters användare via funktionerna :guilabel:`Starta program` och :guilabel:`Öppna webbplats` (se kapitlet :ref:`Programfunktioner <ProgramFeatures>` i användarhandboken).',
898:'Inställningar för distribution av filer',
899:'Inställningarna för filöverföring används på den dator som utför respektive del av överföringen. :guilabel:`Standardkällkatalog` och :guilabel:`Kom ihåg den senaste källkatalogen` gäller på lärardatorn (Veyon Master). :guilabel:`Fjärrmålkatalog`, :guilabel:`Skapa målkatalogen om den saknas` och :guilabel:`Tillåt Veyon Master att välja målkatalog` gäller på elevdatorerna. Se till att konfigurera de senare inställningarna på elevdatorerna eller i konfigurationsfilen som distribueras till dem.',
900:'Standardkällkatalog'
}
proposals=[]
for j,text in T.items():
 r=rows[j-851];proposals.append({'row':j,'translation_id':r['translation_id'],'resource':r['resource'],'source':r['source_forms'],'old':r['target_forms'],'target':text,'basis':'Manual row-by-row review of Veyon access control, key files and demo/file transfer settings; verified filesystem paths, UI labels, references and technical meaning.'})
(P/'review-batch-039.json').write_text(json.dumps(proposals,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-039-input.txt').write_text('\n'.join(x['target'] for x in proposals)+'\n');print('proposals',len(proposals))
