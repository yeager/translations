# Hunspell-SV: granskade signaler — gnome-panel/master/clock

Hunspell-SV kördes på måltexterna från hela katalogen. De 37 unika signalerna kontrollerades manuellt. Inga felstavningar hittades.

| Kategori | Signaler | Bedömning |
|---|---|---|
| Person- och företagsnamn | `Cutler`, `Sun`, `Microsystems`, `Mueth` | Källans upphovspersoner och Sun Microsystems; ska behållas. |
| Licens och filnamn | `Free`, `Documentation`, `License`, `GFDL`, `Foundation`, `COPYING-DOCS`, `LICENSE`, `FREE`, `DOCUMENTATION` | Delar av licensens formella namn, akronym och filnamn; inte svensk löptext. |
| Bildreferens och tekniska identifierare | `external`, `figures`, `clock`, `applet.png`, `md5`, `2a84bd039efeba783468a1e8f0df950c` | Oförändrad källmarkerad bild-/checksumme-referens. |
| Systemnamn och enheter | `root`, `mph` | Kontonamn och standardiserad enhetsbeteckning. |
| Versionsnummer | `v2.0`–`v2.7` | Versionsidentifierare. |
| Korrekta sammansättningar | `12-timmarsformat`, `24-timmarsformat`, `framsidestexter` | Korrekt svensk böjning/sammansättning; Hunspell känner inte igen alla sammansatta former. |
| Böjningsfragment i sammansättning | `12-`, `förmiddags-` | Första ledet i `12-timmarsformat` och samordnad sammansättning med `förmiddags- och eftermiddagsangivelse`; inte fristående ord. |
| Interpunktion i identifierare | `GFDL.` | Akronym med avslutande meningspunkt. |

Alla poster kan verifieras i `hunspell-unknown-unique-2026-12-04.txt`; råutdata finns i `hunspell-unknown-2026-12-04.txt`.
