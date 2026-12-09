# LMMS Transifex – poster 1680–1759

Alla 80 poster granskades rad för rad mot LMMS-källkod och svensk terminologi. 24 måltexter korrigerades via Transifex API och verifierades genom återläsning. Ändringarna omfattar arpeggioreglage, ackordstapling, MIDI-ingång och anslagsstyrka, filteretiketter, envelopp/LFO, instrumentets sololäge, cent, preset-texter och global transponering.

Källkoden bekräftar att MIDI velocity är notens anslagsstyrka, cents är tonhöjdsenheten cent, `CUTOFF` anger filtrets brytfrekvens och `Q/RESO` avser resonans. Arpeggiots `Skip` hoppar över toner, `Miss` väljer slumpmässig riktning och `Gate` bestämmer andelen av notintervallet som varje ton spelas. MIDI CC Rack visas som en styrkontrollsfunktion.

QA: `msgfmt --check` lyckades; l10n-lint har 0 fel och 0 varningar (informationsnotiser för kompakta UI-förkortningar); svlang hittar inga anglicismer eller skrivregelfel. Hunspell lämnar akronymer, preset-filformat, gränssnittsbegränsade förkortningar och facktermer; inga vanliga stavfel återstår.
