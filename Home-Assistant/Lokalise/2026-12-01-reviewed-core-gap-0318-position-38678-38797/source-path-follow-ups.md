# Källvägar och historik – batch 0318

Aktuell Core-källrevision: `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

- 84 Alexa-nycklar (positions 38 713–38 797) saknas i aktuell Alexa `strings.json`, men varje engelsk källtext matchar exakt i föregående ljudlistekälla. Upstream-ändringen `aea39133d0e` bytte till den nuvarande kortare ljudlistan och tog bort dessa gamla alternativ. De är därför granskade historiska Lokalise-poster, inte aktuella funktioner.
- 14 Template-nycklar (positions 38 680–38 681, 38 698–38 699 och 38 701–38 710) saknar den gamla sökvägen men har verifierade källalias: tillgänglighet/ytterligare alternativ pekar nu på delade Template-etiketter, och device-class-valen på Cover-ägarnas direkta referenser. Samtliga referenstexter och live-målägare jämfördes.
- Inga källvägar förblir olösta efter historik- och ägarkontrollerna. Shade och shutter var de två föråldrade målen; de synkades med aktuell referensägare och lästes tillbaka från Lokalise.
