# Hunspell-undantag för accerciser/master/help

Katalogen stavningskontrollerades med Hunspell 1.7.3 och svensk `sv_SE`-ordlista. Stavningskontrollen gav 175 signaler i texten efter att kodexempel och källidentiska rader undantagits. Varje unik signal granskades i sitt sammanhang; inga återstående svenska stavfel hittades.

Undantagen är främst:

- Produkt- och egennamn: `Accerciser`, `GNOME`, `gnome.org`.
- Standardiserade namn och förkortningar: `AT-SPI`, `ATK`, `IPython`, `pyatspi`, `URI`, `MDI`.
- AT-SPI-gränssnittsnamn och Python/API-identifierare som ska stå kvar: `Accessible`, `Action`, `Application`, `Component`, `Document`, `Selection`, `Streamable Content`, `Table`, `TableCell`, `Value`, `click`, `clicked`, `press`, `acc`, `None`, `focused`, `hotkeys`, `onAccChanged`, `help` och `shift`.
- Exempelkommandon och kod: `sudo`, `root`, `install`, `build`, `-C`, `gtk.Frame` och kodens engelska strängvärden. Källans kodexempel bevarades oförändrade.
- Svenska fackord och sammansättningar som ordlistan inte känner igen, exempelvis `hjälpmedelskomponent`, `hjälpmedelsgränssnitt`, `hjälpmedelshierarki`, `AT-SPI-gränssnitt`, `AT-SPI-händelseklasser`, `insticksmodul`, `basinsticksmoduler`, `konsolinsticksmodul`, `snabbtangentsåtgärd`, `tangentkod`, `återanropsmetod`, `gråmarkerade`, `valideringsvy` och `stegningsruta`.

Övriga signaler gäller böjningar, bindestreck i sammansättningar och tekniska interface-namn. De svenska formuleringarna granskades manuellt. Källidentiska figurreferenser och kodblock är avsiktligt oförändrade, inte missade översättningar.
