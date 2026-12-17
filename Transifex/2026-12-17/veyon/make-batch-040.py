import json
from pathlib import Path
P=Path('.');rows=[r for r in json.loads((P/'live-rows.json').read_text()) if r['resource'].endswith(':admin-manual')][900:950]
T={
901:'Den här katalogen öppnas som standard när användaren startar filöverföringen och ska välja vilka filer som ska överföras.',
904:'Alla mottagna filer sparas i den här katalogen på klientdatorn. Ändra katalog om filerna inte ska sparas i roten av användarens hemkatalog.',
906:'När användaren ska välja filer att överföra öppnas den katalog som användes senast, om det här alternativet är aktiverat. Inaktivera alternativet om standardkällkatalogen alltid ska öppnas.',
910:'Från och med Veyon 4.11.5 kan användaren i Veyon Master ange en annan målkatalog vid filöverföring. Relativa sökvägar tolkas i förhållande till den inloggade användarens hemkatalog. Om alternativet är inaktiverat på en elevdator ignoreras den begärda katalogen och den konfigurerade målkatalogen används.',
912:'Från och med Veyon 4.10 finns inställningar för den nya filinsamlingsfunktionen. I Veyon 4.10.3 och senare samlas filer bara in från datorer där en användare är inloggad. Från och med Veyon 4.11.0 kan du även ange källkatalog, filnamnsmönster och hur undermappar ska hanteras för varje insamling i dialogrutan :guilabel:`Samla in filer` i Veyon Master. Inställningarna nedan används om fälten lämnas tomma eller värdet :guilabel:`Standard` väljs. I Veyon 4.11.5 och senare visas även filer som inte kunde samlas in, tillsammans med orsaken.',
913:'De tre första alternativen gäller endast på klientdatorerna. Se till att konfigurera dem där eller i konfigurationsfilen som distribueras till elevdatorerna.',
918:'Med den här inställningen kan du ange sökmönster med jokertecken för filer som inte ska samlas in. Det kan vara användbart om skrivbordet är källkatalog och alla filer utom genvägar ska samlas in. Skilj flera mönster åt med semikolon eller mellanslag.',
925:'Ange var insamlade filer ska sparas på Veyon Master-datorn. Beroende på inställningarna nedan skapas lämpliga underkataloger automatiskt.',
927:'Du kan spara filerna direkt i målkatalogen eller i lämpliga underkataloger. Om du väljer :guilabel:`Undermapp efter datum och tid` skapas en ny undermapp automatiskt varje gång en filinsamling startar. Du kan också låta användaren som samlar in filerna ange ett namn varje gång.',
930:'Du kan ordna de insamlade filerna i underkataloger för varje filinsamling och dessutom gruppera dem efter ett attribut, till exempel inloggningsnamn eller datornamn. Attributet kan läggas till som prefix i filnamnen. Du kan också skapa underkataloger för respektive användare eller dator. Välj :guilabel:`Nej` om filerna inte ska grupperas.',
933:'Ange vilka attribut som ska användas för att gruppera insamlade filer i underkataloger eller som prefix i filnamn. Du kan välja :guilabel:`Användarens inloggningsnamn`, :guilabel:`Användarens fullständiga namn`, :guilabel:`Första delen av användarnamnet`, :guilabel:`Sista delen av användarnamnet` eller :guilabel:`Datornamn`. Om flera attribut används sammanfogas värdena med understreck, till exempel ``Smith_PC01``. Attribut med värdet :guilabel:`Ingen` hoppas över. Inställningarna är bara tillgängliga om :guilabel:`Gruppera insamlade filer` inte är inställt på :guilabel:`Nej`.',
935:'Från och med Veyon 4.5 finns en extra konfigurationssida med inställningar för WebAPI-insticksmodulen i den avancerade vyn.',
942:'En anslutning är en autentiseringsresurs som identifieras med ett anslutnings-UUID.',
943:'Giltighetstid',
944:'Varje anslutning är giltig under en begränsad tid, oavsett aktivitet. Det skiljer sig från tidsgränsen för inaktivitet. Ändra värdet om anslutningarna ska gälla kortare eller längre tid.',
947:'Om ingen begäran tas emot via en anslutning under längre tid än det angivna intervallet stängs anslutningen automatiskt.',
949:'Tidsgräns för autentisering',
950:'Ange hur lång tid en anslutning har på sig att autentiseras. Om autentiseringen inte slutförs inom den tiden stängs anslutningen automatiskt.'
}
proposals=[]
for j,text in T.items():
 r=rows[j-901];proposals.append({'row':j,'translation_id':r['translation_id'],'resource':r['resource'],'source':r['source_forms'],'old':r['target_forms'],'target':text,'basis':'Manual row-by-row review of Veyon file transfer, file collection and WebAPI settings; Swedish terminology, technical meaning and RST checked.'})
(P/'review-batch-040.json').write_text(json.dumps(proposals,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-040-input.txt').write_text('\n'.join(x['target'] for x in proposals)+'\n');print('proposals',len(proposals))
