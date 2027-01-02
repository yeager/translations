Textkontroll
============

.. _asset-packs:

Referens 0
-------------------------

.. _asset-type-skybox:

Referens 1
-------------------------

.. _asset-type-template:

Referens 2
-------------------------

.. _config-cfg:

Referens 3
-------------------------

.. _file-type-save:

Referens 4
-------------------------

Du lägger till en bildmall i två steg. Först väljer du bilden som ska vara bakgrund och placerar den i resurspaketets mapp ``templates``, så här:

Sedan behöver vi skapa en :ref:`config-cfg`-fil för att definiera textrutorna. Öppna en textredigerare och spara en fil med namnet ``config.cfg`` bredvid bilden i resurspaketet. I filen anger vi bildens egenskap ``textboxes``, så här:

För varje textruta kan vi ange flera detaljer för att få mallen att se ut precis som vi vill. Nu fokuserar vi på de viktigaste:

``id``: Textrutans unika identifierare.

``x``: Den horisontella positionen för textrutans övre vänstra hörn.

``y``: Den vertikala positionen för textrutans övre vänstra hörn.

``w``: Textrutans bredd.

``h``: Textrutans höjd.

Alla mått anges i pixlar och origo (0, 0) ligger i bildens övre vänstra hörn. Ett högre ”x” flyttar därför textrutan åt höger och ett högre ”y” flyttar den nedåt.

En textruta kan till exempel definieras så här:

Det skapar en textruta med namnet ``my_textbox`` som ligger 100 pixlar åt höger och 100 pixlar nedåt från bildens övre vänstra hörn. Den är 500 pixlar bred och 200 pixlar hög.

I filen ``config.cfg`` kan du ha flera sådana textrutor, åtskilda av kommatecken:

Spara detta i ``config.cfg`` och starta sedan spelet. Öppna anteckningsboken och skapa en ny sida med mallen. Nu bör både bilden och de två textrutorna i bildens övre vänstra hörn visas!

Nu vet du hur du skapar mallar för anteckningsboken! Om du vill veta mer om mallar och hur du anpassar textrutor ytterligare kan du läsa :ref:`asset-type-template`.

Lägga till sparade spel

Om du skapar ett resurspaket för ett visst spel kan det vara bra att lägga till en färdig sparfil. Då kan spelarna komma igång direkt utan att behöva skapa och placera varje objekt för sig.

Ställ först i ordning bordet i spelet som du vill att spelarna ska se det. Gå sedan till :guilabel:`Meny` > :guilabel:`Spara spelet`, ange ett lämpligt namn och klicka på :guilabel:`Spara`. Då skapas två filer i mappen ``saves``, så här:

Filen ``.png`` är en miniatyrbild som spelet skapar när du sparar och som visas bredvid sparfilen. Filen ``.tc`` innehåller själva spardatan.

Du kan få en bättre miniatyrbild genom att placera kameran före sparningen och dölja gränssnittet (som standard med :guilabel:`F9`).

För att lägga till filerna i resurspaketet skapar du en mapp med namnet ``games`` och kopierar miniatyrbilden och sparfilen till den, så här:

När sparfilen har importerats kan du läsa in den i spelet genom att klicka på :guilabel:`Spel`, markera den i menyn och klicka på :guilabel:`Läs in`.

Du behöver inte använda den miniatyrbild som spelet skapar! I teorin kan du lägga vilken bild som helst bredvid sparfilen, så visas den bredvid filen i spelet. Det enda kravet är att bilden *måste* ha samma namn som sparfilen.

Mer information finns i :ref:`file-type-save`.

Lägga till himmelsbakgrunder

För att lägga till en egen himmelsbakgrund i spelet skapar du en mapp med namnet ``skyboxes`` i resurspaketet och lägger bilden i den, så här:

När himmelsbakgrunden har importerats kan du gå till :guilabel:`Rum` > :guilabel:`Himmelsbakgrund` > :guilabel:`Byt himmelsbakgrund` i spelet. Välj himmelsbakgrunden från resurspaketet och klicka sedan på :guilabel:`Verkställ`.

Spelet accepterar endast ekvirektangulära bilder som den här:

En 360-gradersbild av en stadspark, projicerad på en rektangulär
bild.

Om himmelsbakgrunden du vill lägga till är kubavbildad kan du läsa mer om hur du omvandlar den i :ref:`asset-type-skybox`.

Skapa ett eget resurspaket

Innan du kan lägga till något i spelet behöver du skapa ett eget resurspaket som spelet kan hitta när det startar. Det är lyckligtvis mycket enkelt!

Starta spelet om du inte redan har gjort det. Spelet skapar automatiskt en mapp i din dokumentmapp där vi kan lägga resurspaketet, så här:

När du har hittat mappen ``assets`` skapar du helt enkelt en mapp i den och ger den valfritt namn. I det här exemplet blir resurspaketets namn ``MyAssetPack``:

Det är allt! Allt du lägger till ska placeras i den nya mappen. Alla följande handledningar utgår från att du har skapat den.

När du har lagt till det du vill i resurspaketet kan du starta om spelet eller gå till :guilabel:`Inställningar` > :guilabel:`Allmänt` och klicka på :guilabel:`Importera resurser igen`. Då importerar spelet allt du har lagt till så att du kan använda det i spelet!

Handledningar

Det här kapitlet innehåller lättbegripliga handledningar om hur du lägger till eget innehåll i Tabletop Club!

De här handledningarna visar grunderna för att lägga till olika saker i spelet. Om du vill se hela specifikationen för vad du kan göra med systemet finns mer information i :ref:`asset-packs`.


