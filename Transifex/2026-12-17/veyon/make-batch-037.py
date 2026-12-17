import json
from pathlib import Path
P=Path('.');rows=[r for r in json.loads((P/'live-rows.json').read_text()) if r['resource'].endswith(':admin-manual')][750:800]
T={
757:'Alla bildfiler som skapas med skärmbildsfunktionen sparas i den här katalogen. Om du vill samla filerna i en central katalog kan du ange en annan sökväg här.',
760:'I den här katalogen kan du lägga en konfigurationsmall för den användarspecifika Veyon Master-konfigurationen. Mallen kan till exempel ange samma placering av datorerna för alla användare. Kopiera :file:`VeyonMaster.json` från en referensanvändares konfigurationskatalog hit om du vill fördefiniera alla inställningar. Du kan också öppna menyn för knappen :guilabel:`Använd anpassad datorplacering` i Veyon Master och välja :guilabel:`Spara datorernas positioner`. Den sparade filen innehåller endast den anpassade datorplaceringen och kan användas som konfigurationsmall.',
764:'Den här inställningen anger hur ofta miniatyrbilderna av datorerna uppdateras i Veyon Master. Ju kortare intervall, desto högre blir processorbelastningen på Veyon Master-datorn och den totala belastningen på nätverket.',
766:'Från och med Veyon 4.8 kan du anpassa kvaliteten på bilddata som överförs mellan klient- och masterdatorer i övervakningsläget för att begränsa bandbreddsanvändningen. Alternativet *Högsta* använder förlustfri bildkodning, vilket var standard före Veyon 4.8. Alternativet *Lägsta* använder JPEG-kodning. Det minskar bandbreddsanvändningen betydligt, men ger tydligt synliga bildartefakter.',
767:'**Förval:** *Medel*',
769:'Välj ett av de tillgängliga bildförhållandena om skärmarna på de övervakade datorerna har olika bildförhållanden och du vill att miniatyrbilderna ska visas på ett enhetligt sätt.',
770:'**Förval:** *Automatiskt*',
772:'Med den här inställningen kan du ange det vågräta och lodräta avståndet mellan miniatyrbilderna.',
775:'Från och med Veyon 4.11.4 anger den här inställningen hur långa dator- och användarnamn under miniatyrbilderna hanteras. Med :guilabel:`Fullständiga namn (förminskar alla miniatyrbilder)` visas hela namnen, vilket kan göra alla miniatyrbilder mindre. Med :guilabel:`Största miniatyrbilder (förkortade namn)` behåller miniatyrbilderna sin storlek och långa namn förkortas med en ellips.',
776:'**Förval:** *Fullständiga namn (förminskar alla miniatyrbilder)*',
778:'Från och med Veyon 4.11.3 kan du dölja skärminnehållet från de övervakade datorerna i övervakningsvyn, till exempel av integritetsskäl. Med :guilabel:`Oskärpa` visas miniatyrbilderna oskarpa. Med :guilabel:`Dold` visas bara en datorikon i stället för skärminnehållet. Inställningen påverkar inte fjärrstyrningsfönster.',
780:'Text under miniatyrbild',
781:'Ange vilken text som ska visas under datorernas miniatyrbilder i övervakningsvyn. Om datornamnet inte är viktigt för användarna kan du i stället visa enbart användarnamnet. Välj mellan :guilabel:`Användar- och datornamn`, :guilabel:`Endast användarnamn`, :guilabel:`Endast datornamn` och :guilabel:`Dator- och användarnamn`.',
782:'**Förval:** *Användar- och datornamn*',
784:'Ange hur datorerna ska sorteras i övervakningsvyn. Om du bara visar användarnamn kan det vara lämpligt att också välja *Endast användarnamn* som sorteringsordning. Med :guilabel:`Endast efternamn` sorteras datorerna efter det sista ordet i den inloggade användarens fullständiga namn (vanligtvis efternamnet) eller efter inloggningsnamnet om fullständigt namn saknas.',
785:'**Förval:** *Dator- och användarnamn*',
787:'Ange bakgrundsfärg för övervakningsvyn.',
790:'Ange färgen på texten som visas under datorernas miniatyrbilder i övervakningsvyn.',
793:'Precis som i övervakningsläget kan du ändra bildkvaliteten i fjärranslutningsfönster för att vid behov begränsa bandbreddsanvändningen.',
794:'**Förval:** *Högsta*',
796:'Det här avsnittet visas bara i den avancerade vyn.',
797:'Källa för datornamn',
798:'Som standard använder Veyon Master datornamnet från den konfigurerade nätverksobjektkatalogen och visar det under miniatyrbilderna, beroende på inställningarna i användargränssnittet. Om datorn saknar ett särskilt datornamn används värdadressen (värdnamnet eller IP-adressen) i stället. Du kan ändra detta genom att välja en annan källa för datornamnet: :guilabel:`Värdadress`, :guilabel:`Klientadress för sessionen`, :guilabel:`Klientnamn för sessionen`, :guilabel:`Värdnamn för sessionen`, :guilabel:`Sessionsmetadata` (se :ref:`RefSessionMetadata`), :guilabel:`Användarens fullständiga namn` eller :guilabel:`Användarens inloggningsnamn`. Klientadressen och klientnamnet avser klientdatorn i en fjärrsession, till exempel en tunn klient.',
800:'Datorns UID-roll'
}
proposals=[]
for j,text in T.items():
 r=rows[j-751];proposals.append({'row':j,'translation_id':r['translation_id'],'resource':r['resource'],'source':r['source_forms'],'old':r['target_forms'],'target':text,'basis':'Manual row-by-row review of Veyon Master configuration; screen-monitoring terminology, UI captions, references and technical meaning checked.'})
(P/'review-batch-037.json').write_text(json.dumps(proposals,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-037-input.txt').write_text('\n'.join(x['target'] for x in proposals)+'\n');print('proposals',len(proposals))
