# Hunspell-undantag — Dia (pågående)

Kontrollerat med Hunspell 1.7.3 och ordboken `sv_SE`. Acceleratorunderstreck (`_`) har tagits bort ur stavningskontrollens indata; själva PO-filen är oförändrad av detta steg.

## Undantagsklasser

- **Produktnamn och upphovspersoner:** Dia, GNOME, Visio, Cisco och translator-credit-namn.
- **Filformat, protokoll och standarder:** SVG, PNG, EPS, XFIG, WMF, WPG, DXF, CGM, Cairo, XSLT, UML, GRAFCET, SDL, TeX, PostScript, GPL och XML.
- **Källkods- och formatidentifierare:** `dia_plugin_init`, `DiaRenderScript`, `NULL`, `HOME`, `--filter`, `res:/...`, filnamn, CSS/SVG-attribut och tekniska nycklar.
- **Domäntermer och namn på diagramsamlingar:** Istar, KAOS, Gane–Sarson, Beziergon, Bezierkurva, pixbuf, spline, hydrocyklon, zenerdiod, pilparametrar, polylinje och UML-/nätverkskomponenter.
- **Sammansättningar:** många korrekta svenska sammansättningar med Dia-termer, formatnamn eller identifierare, exempelvis `gdk-pixbuf-baserade`, `XSLT-insticksmodul`, `entitetsrelationsdiagram` och `translationsrörelse`.


## Stavningskontroll — tillägg 2026-12-04

Hunspell-SV flaggade 839 tokenförekomster, varav 587 unika. De fem nytillkomna tokenen i batchen är kontrollerade och är formatfragment/identifierare: `0.3gcm` och `lu` kommer från printf-formatet `%0.3gcm` respektive `%lu`; `Esc` är tangentnamnet i `<Esc>`; `contents` är ett oförändrat attributnamn i `<contents>`; `d.dia` är filändelsen i `Diagram%d.dia`. Ingen ny vanlig svensk felstavning hittades.

## Arbetsstatus

Hunspell rapporterade 790 förekomster av 548 unika token i den pågående filen. Listan finns i [hunspell-unknown.txt](hunspell-unknown.txt). Den innehåller tekniska namn, kodfragment och svenska sammansättningar; varje misstänkt vanlig svensk ordform ska bedömas separat innan undantag godtas. Ordboken ändras inte automatiskt.

## Acceleratorfragment — batch 221–300

Hunspell flaggade `listra`, `ngra` och `nsticksmoduler` när den kördes på text med acceleratorunderstreck. De är delar av de korrekta orden `Klistra`, `Ångra` och `Insticksmoduler`, där understrykningen delar ordet i två token. Ingen ordform ändrades för att passa stavningskontrollen.


## Stavningskontroll — batch 301–380

Hunspell-SV `sv_SE` flaggade `Avgruppera` (korrekt verb), `Beziergon` (Dia-formverktyg), `Polylinje` och `Bezierkurva` (diagram-/geometriord), samt `-tooldata` och `toolmenuselect` (källkodsidentifierare). Inga vanliga svenska felstavningar hittades.


## Stavningskontroll — batch 387–460

Hunspell-SV `sv_SE` flaggade formatfragmenten `-inställningar` och `.shape-fil`, tangentnamnet `Esc`, tekniska namn/termerna `GTK`, `UML`, `Bézierkurva` och `Bézierpolygon`, samt svenska sammansättningar/orddelar `Förgrunds-`, `Pilstil`, `Polylinje` och `pilparametrar`. De kontrollerades i sammanhanget; inga vanliga svenska stavfel hittades.


## Stavningskontroll — batch 461–540

Hunspell-SV `sv_SE` flaggade formatfragmentet `-baserat`, klassnamnet `DiaObject`, format-/produktnamn som `EPS`, `GPL`, `GTK`, `PNG`, `PostScript`, `SVG`, `WMF` och `XFIG`, `MacOS`, `gzip`, samt sammansättningarna `GPL-licensen` och `SVG-figur`. De är kontrollerade i sammanhanget; inga vanliga svenska stavfel hittades.

Den uppdaterade helkatalogskörningen flaggar även identifierare och filnamn som `GCCXML`, `WPGEND`, `PyDia-HTML-dokumentation`, `userdata`, `toolmenuselect` och bildresursnamn, samt bitmönster som används i tekniska exempel. Fullständiga utdata finns i `hunspell-unique-final-2026-12-04.txt`; 791 träffar i 549 unika token granskades som teknik-/formattermer eller ordfragment.


## Stavningskontroll — batch 541–620

Hunspell-SV `sv_SE` flaggade `Pilegenskaper` (korrekt svensk sammansättning), `SVG-export` (formatnamn), `DataNode` och `dia_plugin_init()` (identifierare), `Bézierpunkt`/`Bézierpunktvärde` (geometriska facktermer), `p1`–`p3` (punktidentifierare) samt `strängtagg` (korrekt sammansättning). De granskades i källkodskontext; inga vanliga svenska stavfel hittades. Batchen omfattade 89 stavningskontrollerade översättningsformer.
