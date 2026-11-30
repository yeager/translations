# Efterkontroll av *codec* i GNOME:s svenska lokalisering

Kontrollerad 2026-11-29. Använd **kodek** i singular och **kodekar** i plural. Böj vid behov, till exempel *kodeken* och *kodekarna*. Översätt *codec plugin(s)* med *insticksmodul(er) för kodek/kodekar*.

## Omfattning och resultat

- 376 arkiverade kataloger på grenarna `main`, `master` och `gnome-51` kontrollerades via rapportindexet. 59 aktiva strängar med ordet *codec/codecs* i källan hittades; inga felaktiga former återstår i de granskade svenska filerna.
- GNOME-TM innehåller 61 käll-/målpar med *codec/codecs*; inga felaktiga svenska former hittades.
- Två strängar i gnome-network-displays hade *kodekinstick*. De rättades till *insticksmoduler för kodekar*. Filen är komplett mot aktuell POT och ändringen är validerad, men inte uppladdad till Damned Lies.
- `Audio.Codec` och `Audio.CodecVersion` är tekniska identifierare. `Free Lossless Audio Codec (FLAC)` är ett fullständigt standardnamn. Dessa lämnas oförändrade.

Se [gnome-network-displays eftergranskning](gnome-network-displays/master/po/codec-terminologiuppdatering-2026-11-29/README.md) för POT-hash, statistik och valideringsunderlag.
