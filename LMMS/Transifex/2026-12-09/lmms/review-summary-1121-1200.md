# LMMS Transifex – rad 1121–1200

Samtliga 80 rader har radgranskats manuellt. 26 korrigeringar sparades med Transifex API och verifierades genom återläsning; kvittot innehåller 26 unika strängar.

Korrigeringarna omfattar Xpressive-reglage och relativ transponering, MIDI-händelser, ljudfilens pendelslinga och återgångspunkt, audioenhet/ljuddrivrutin samt automationens anslutningar, in-/utvärden, klipp, kurvhandtag och splinekurva. `Clear ghost notes` översattes som hjälpnoter efter kontroll av musikredigerarens betydelse. `Hermite-interpolering`, `hjälpnoter`, `låtredigeraren` och `splinekurvan` lades till i Hunspell-sv:s lexikon.

QA: `msgfmt --check` lyckades; `l10n-lint` rapporterade 0 fel och 0 varningar; svlang hittade inga anglicismer eller skrivregelfel. Hunspell lämnar endast parameteretiketterna W1–W3 och VOL, vilka är avsiktliga symboler. Kontot saknar Transifex granskar-roll och strängarna är inte märkta som reviewer-verifierade.
