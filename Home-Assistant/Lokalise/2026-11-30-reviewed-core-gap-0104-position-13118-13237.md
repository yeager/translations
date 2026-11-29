# Home Assistant Core, batch 104: position 13118–13237

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 76 direkta källmatchningar, sju referenser och 37 historiska nycklar utan aktiv källväg. Alla 37 inaktiva nycklar var tidigare rapporterade; befintliga ändringar upprepades inte.

46 ändringar sparades i Lokalise och API-lästes tillbaka. 37 aktiva värden behölls. Alla sju aliasreferenser matchar efter livekontroll sina fyra ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd. Hunspell markerade inga svenska målord efter att saknade HA-produktnamn och facktermer lagts till; Hunspell-sv-testsviten passerade 20 tester och ändringarna pushades i commit `45f8a26`. TMX-appendverktyget som upptäcktes felaktigt i föregående bunt är fixat i commit `eb24e7ba`; 27 regressionstester passerade.

## Aktiva källnycklar

### 13118. `component::shopping_list::services::clear_completed_items::name`
- Engelska: Clear completed shopping list items
- Befintlig svenska: Rensa avklarade artiklar från inköpslistan
- Granskad svenska: Rensa avklarade varor från inköpslistan
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent och naturlig svensk benämning på inköpslistans poster.

### 13119. `component::shopping_list::services::complete_all::description`
- Engelska: Marks all items as completed in the shopping list (without removing them from the list).
- Befintlig svenska: Markerar alla artiklar som slutförda i inköpslistan (utan att ta bort dem från listan).
- Granskad svenska: Markerar alla varor som avklarade i inköpslistan utan att ta bort dem.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder ”varor” och undviker den onödiga upprepningen av ”listan”.

### 13120. `component::shopping_list::services::complete_all::name`
- Engelska: Complete all shopping list items
- Befintlig svenska: Markera alla artiklar i inköpslistan som slutförda
- Granskad svenska: Markera alla varor i inköpslistan som avklarade
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Svenskare och konsekvent term för inköpslistans poster.

### 13121. `component::shopping_list::services::complete_item::description`
- Engelska: Marks all items with matching name as completed in the shopping list. Skips items that are already complete.
- Befintlig svenska: Markerar alla artiklar med matchande namn som slutförda i inköpslistan. Hoppar över artiklar som redan är slutförda.
- Granskad svenska: Markerar alla varor med matchande namn som avklarade i inköpslistan. Hoppar över varor som redan är avklarade.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent och naturlig svensk term.

### 13122. `component::shopping_list::services::complete_item::fields::name::description`
- Engelska: The name of the item to mark as completed (without removing).
- Befintlig svenska: Namnet på den artikel som ska markeras som slutförd (utan borttagning).
- Granskad svenska: Namnet på varan som ska markeras som avklarad utan att den tas bort.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent term och naturligare formulering av parentesen.

### 13123. `component::shopping_list::services::complete_item::fields::name::name`
- Engelska: Name
- Befintlig svenska: Namn
- Granskad svenska: Namn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13124. `component::shopping_list::services::complete_item::name`
- Engelska: Complete shopping list item
- Befintlig svenska: Markera artikel i inköpslistan som slutförd
- Granskad svenska: Markera vara i inköpslistan som avklarad
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent terminologi.

### 13125. `component::shopping_list::services::incomplete_all::description`
- Engelska: Marks all items as incomplete in the shopping list.
- Befintlig svenska: Markerar alla artiklar som inte är slutförda i inköpslistan.
- Granskad svenska: Markerar alla varor i inköpslistan som inte är avklarade.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent svensk term för listans status.

### 13126. `component::shopping_list::services::incomplete_all::name`
- Engelska: Incomplete all shopping list items
- Befintlig svenska: Markera alla artiklar i inköpslistan som inte är slutförda
- Granskad svenska: Markera alla varor i inköpslistan som inte är avklarade
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent svensk term för listans status.

### 13127. `component::shopping_list::services::incomplete_item::description`
- Engelska: Marks the first item with matching name as incomplete in the shopping list.
- Befintlig svenska: Markerar den första artikeln med matchande namn som inte är slutförd i inköpslistan.
- Granskad svenska: Markerar den första varan med matchande namn som inte är avklarad i inköpslistan.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent svensk term.

### 13128. `component::shopping_list::services::incomplete_item::fields::name::description`
- Engelska: The name of the item to mark as incomplete.
- Befintlig svenska: Namnet på den artikel som ska markeras som ej slutförd.
- Granskad svenska: Namnet på varan som ska markeras som inte avklarad.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent term och idiomatisk formulering.

### 13129. `component::shopping_list::services::incomplete_item::fields::name::name`
- Engelska: Name
- Befintlig svenska: Namn
- Granskad svenska: Namn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13130. `component::shopping_list::services::incomplete_item::name`
- Engelska: Incomplete shopping list item
- Befintlig svenska: Markera artikel i inköpslistan som ej slutförd
- Granskad svenska: Markera vara i inköpslistan som inte är avklarad
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent term.

### 13131. `component::shopping_list::services::remove_item::description`
- Engelska: Removes the first item with matching name from the shopping list.
- Befintlig svenska: Tar bort den första artikeln med matchande namn från inköpslistan.
- Granskad svenska: Tar bort den första varan med matchande namn från inköpslistan.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent term.

### 13132. `component::shopping_list::services::remove_item::fields::name::description`
- Engelska: The name of the item to remove.
- Befintlig svenska: Namnet på artikeln som ska tas bort.
- Granskad svenska: Namnet på varan som ska tas bort.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent term.

### 13133. `component::shopping_list::services::remove_item::fields::name::name`
- Engelska: Name
- Befintlig svenska: Namn
- Granskad svenska: Namn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13134. `component::shopping_list::services::remove_item::name`
- Engelska: Remove shopping list item
- Befintlig svenska: Ta bort artikel från inköpslistan
- Granskad svenska: Ta bort vara från inköpslistan
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Konsekvent term.

### 13135. `component::shopping_list::services::sort::description`
- Engelska: Sorts all items by name in the shopping list.
- Befintlig svenska: Sorterar alla artiklar efter namn i inköpslistan.
- Granskad svenska: Sorterar alla varor i inköpslistan efter namn.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Använder den naturliga formuleringen ”efter namn”.

### 13136. `component::shopping_list::services::sort::fields::reverse::description`
- Engelska: Whether to sort in reverse (descending) order.
- Befintlig svenska: Om du vill sortera i omvänd (fallande) ordning.
- Granskad svenska: Anger om varorna ska sorteras i omvänd (fallande) ordning.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör booleans betydelse tydlig som inställning.

### 13137. `component::shopping_list::services::sort::fields::reverse::name`
- Engelska: Sort reverse
- Befintlig svenska: Sortera omvänt
- Granskad svenska: Sortera i omvänd ordning
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturligare och tydligare etikett.

### 13138. `component::shopping_list::services::sort::name`
- Engelska: Sort shopping list
- Befintlig svenska: Sortera inköpslista
- Granskad svenska: Sortera inköpslistan
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Bestämd form för listan som användaren sorterar.

### 13139. `component::simplisafe::services::remove_pin::description`
- Engelska: Removes a PIN by its label or value.
- Befintlig svenska: Tar bort en PIN-kod med dess etikett eller värde.
- Granskad svenska: Tar bort en PIN-kod med hjälp av etiketten eller PIN-koden.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör tydligt att borttagningen kan baseras på etikett eller själva koden.

### 13140. `component::simplisafe::services::remove_pin::fields::device_id::description`
- Engelska: The system to remove the PIN from.
- Befintlig svenska: Systemet som PIN-koden ska tas bort från.
- Granskad svenska: Systemet som PIN-koden ska tas bort från.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13141. `component::simplisafe::services::remove_pin::fields::device_id::name`
- Engelska: System
- Befintlig svenska: System
- Granskad svenska: System
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13142. `component::simplisafe::services::remove_pin::fields::label_or_pin::description`
- Engelska: The label/value to remove.
- Befintlig svenska: Etiketten/värdet som ska tas bort.
- Granskad svenska: Etiketten eller PIN-koden som ska tas bort.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Ersätter snedstrecket med tydlig svensk samordning.

### 13143. `component::simplisafe::services::remove_pin::fields::label_or_pin::name`
- Engelska: Label/PIN
- Befintlig svenska: Etikett/PIN
- Granskad svenska: Etikett eller PIN-kod
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör båda alternativen tydliga.

### 13144. `component::simplisafe::services::remove_pin::name`
- Engelska: Remove PIN
- Befintlig svenska: Ta bort PIN-kod
- Granskad svenska: Ta bort PIN-kod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13145. `component::simplisafe::services::set_pin::description`
- Engelska: Sets/updates a PIN.
- Befintlig svenska: Ställer in eller uppdaterar en PIN-kod.
- Granskad svenska: Ställer in eller uppdaterar en PIN-kod.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13146. `component::simplisafe::services::set_pin::fields::device_id::description`
- Engelska: The system to set the PIN on.
- Befintlig svenska: Systemet som PIN-koden ska ställas in på.
- Granskad svenska: Systemet där PIN-koden ska ställas in.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturligare svenska än ”ställa in på ett system”.

### 13147. `component::simplisafe::services::set_pin::fields::device_id::name`
- Engelska: System
- Befintlig svenska: System
- Granskad svenska: System
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13148. `component::simplisafe::services::set_pin::fields::label::description`
- Engelska: The label of the PIN.
- Befintlig svenska: Etiketten för PIN-koden.
- Granskad svenska: Etiketten för PIN-koden.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13149. `component::simplisafe::services::set_pin::fields::label::name`
- Engelska: Label
- Befintlig svenska: Etikett
- Granskad svenska: Etikett
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13150. `component::simplisafe::services::set_pin::fields::pin::description`
- Engelska: The value of the PIN.
- Befintlig svenska: Värdet för PIN-koden.
- Granskad svenska: PIN-kodens värde.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturligare och kortare beskrivning.

### 13151. `component::simplisafe::services::set_pin::fields::pin::name`
- Engelska: PIN
- Befintlig svenska: PIN
- Granskad svenska: PIN-kod
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Svensk och tydlig fältetikett.

### 13152. `component::simplisafe::services::set_pin::name`
- Engelska: Set PIN
- Befintlig svenska: Ställ in PIN-kod
- Granskad svenska: Ställ in PIN-kod
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13153. `component::simplisafe::services::set_system_properties::description`
- Engelska: Sets one or more system properties.
- Befintlig svenska: Ställer in en eller flera systemegenskaper.
- Granskad svenska: Ställer in en eller flera systemegenskaper.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13154. `component::simplisafe::services::set_system_properties::fields::alarm_duration::description`
- Engelska: The length of a triggered alarm.
- Befintlig svenska: Längden på ett utlöst larm.
- Granskad svenska: Hur länge ett utlöst larm ska pågå.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Beskriver larmets tidslängd naturligt.

### 13155. `component::simplisafe::services::set_system_properties::fields::alarm_duration::name`
- Engelska: Alarm duration
- Befintlig svenska: Larmets varaktighet
- Granskad svenska: Larmets varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13156. `component::simplisafe::services::set_system_properties::fields::alarm_volume::description`
- Engelska: The volume level of a triggered alarm.
- Befintlig svenska: Volymnivån för ett utlöst larm.
- Granskad svenska: Volymnivån för ett utlöst larm.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13157. `component::simplisafe::services::set_system_properties::fields::alarm_volume::name`
- Engelska: Alarm volume
- Befintlig svenska: Larmvolym
- Granskad svenska: Larmvolym
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13158. `component::simplisafe::services::set_system_properties::fields::chime_volume::description`
- Engelska: The volume level of the door chime.
- Befintlig svenska: Volymnivå för dörrklockan.
- Granskad svenska: Volymnivån för dörrklockan.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Lägger till bestämd artikel för en naturlig fältbeskrivning.

### 13159. `component::simplisafe::services::set_system_properties::fields::chime_volume::name`
- Engelska: Chime volume
- Befintlig svenska: Dörrklockans volym
- Granskad svenska: Dörrklockans volym
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13160. `component::simplisafe::services::set_system_properties::fields::device_id::description`
- Engelska: The system whose properties should be set.
- Befintlig svenska: Systemet vars egenskaper ska ställas in.
- Granskad svenska: Systemet vars egenskaper ska ställas in.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13161. `component::simplisafe::services::set_system_properties::fields::device_id::name`
- Engelska: System
- Befintlig svenska: System
- Granskad svenska: System
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13162. `component::simplisafe::services::set_system_properties::fields::entry_delay_away::description`
- Engelska: How long to delay when entering while "away".
- Befintlig svenska: Hur lång fördröjning vid ingång medan man är 'borta'.
- Granskad svenska: Hur lång fördröjningen ska vara vid ingång i bortaläge.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förklarar att det gäller ingångsfördröjning när larmet är i bortaläge.

### 13163. `component::simplisafe::services::set_system_properties::fields::entry_delay_away::name`
- Engelska: Entry delay away
- Befintlig svenska: Ingångsfördröjning bortaläge
- Granskad svenska: Ingångsfördröjning i bortaläge
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturlig och tydlig svensk sammansättning.

### 13164. `component::simplisafe::services::set_system_properties::fields::entry_delay_home::description`
- Engelska: How long to delay when entering while "home".
- Befintlig svenska: Hur lång fördröjning vid ingång medan man är 'hemma'.
- Granskad svenska: Hur lång fördröjningen ska vara vid ingång i hemmaläge.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förklarar ingångsfördröjningen i hemmaläge.

### 13165. `component::simplisafe::services::set_system_properties::fields::entry_delay_home::name`
- Engelska: Entry delay home
- Befintlig svenska: Ingångsfördröjning hemmaläge
- Granskad svenska: Ingångsfördröjning i hemmaläge
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturlig och tydlig svensk sammansättning.

### 13166. `component::simplisafe::services::set_system_properties::fields::exit_delay_away::description`
- Engelska: How long to delay when exiting while "away".
- Befintlig svenska: Hur lång fördröjning vid utgång medan man är 'borta'.
- Granskad svenska: Hur lång fördröjningen ska vara vid utgång i bortaläge.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förklarar utgångsfördröjningen i bortaläge.

### 13167. `component::simplisafe::services::set_system_properties::fields::exit_delay_away::name`
- Engelska: Exit delay away
- Befintlig svenska: Utgångsfördröjning bortaläge
- Granskad svenska: Utgångsfördröjning i bortaläge
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturlig och tydlig svensk sammansättning.

### 13168. `component::simplisafe::services::set_system_properties::fields::exit_delay_home::description`
- Engelska: How long to delay when exiting while "home".
- Befintlig svenska: Hur lång fördröjning vid utgång medan man är 'hemma'.
- Granskad svenska: Hur lång fördröjningen ska vara vid utgång i hemmaläge.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förklarar utgångsfördröjningen i hemmaläge.

### 13169. `component::simplisafe::services::set_system_properties::fields::exit_delay_home::name`
- Engelska: Exit delay home
- Befintlig svenska: Utgångsfördröjning hemmaläge
- Granskad svenska: Utgångsfördröjning i hemmaläge
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturlig och tydlig svensk sammansättning.

### 13170. `component::simplisafe::services::set_system_properties::fields::light::description`
- Engelska: Whether the armed light should be visible.
- Befintlig svenska: Anger om indikatorlampan för ”Larmat” ska vara synlig.
- Granskad svenska: Anger om lampan som visar att systemet är larmat ska vara synlig.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förklarar vad ”armed light” visar i användargränssnittet.

### 13171. `component::simplisafe::services::set_system_properties::fields::light::name`
- Engelska: Light
- Befintlig svenska: Lampa
- Granskad svenska: Indikatorlampa
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Preciserar funktionen utifrån beskrivningen.

### 13172. `component::simplisafe::services::set_system_properties::fields::voice_prompt_volume::description`
- Engelska: The volume level of the voice prompt.
- Befintlig svenska: Volymnivån för röstmeddelanden.
- Granskad svenska: Volymnivån för röstmeddelandet.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Gör singularformen konsekvent med källans ”the voice prompt”.

### 13173. `component::simplisafe::services::set_system_properties::fields::voice_prompt_volume::name`
- Engelska: Voice prompt volume
- Befintlig svenska: Volym för röstmeddelanden
- Granskad svenska: Röstmeddelandets volym
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Kompakt etikett med samma innebörd.

### 13174. `component::simplisafe::services::set_system_properties::name`
- Engelska: Set system properties
- Befintlig svenska: Ställ in systemegenskaper
- Granskad svenska: Ställ in systemegenskaper
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13175. `component::smarttub::services::reset_reminder::description`
- Engelska: Resets the maintenance reminder on a hot tub.
- Befintlig svenska: Återställer underhållspåminnelsen för ett spabad.
- Granskad svenska: Återställer underhållspåminnelsen för ett spabad.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13176. `component::smarttub::services::reset_reminder::fields::days::description`
- Engelska: The number of days when the next reminder should trigger.
- Befintlig svenska: Antalet dagar då nästa påminnelse ska utlösas.
- Granskad svenska: Antalet dagar tills nästa påminnelse ska utlösas.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturligare tidsangivelse.

### 13177. `component::smarttub::services::reset_reminder::fields::days::name`
- Engelska: Days
- Befintlig svenska: Dagar
- Granskad svenska: Dagar
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13178. `component::smarttub::services::reset_reminder::name`
- Engelska: Reset a reminder
- Befintlig svenska: Återställ en påminnelse
- Granskad svenska: Återställ en påminnelse
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13179. `component::smarttub::services::set_primary_filtration::description`
- Engelska: Updates the primary filtration settings.
- Befintlig svenska: Uppdaterar inställningarna för primär filtrering.
- Granskad svenska: Uppdaterar inställningarna för primär filtrering.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13180. `component::smarttub::services::set_primary_filtration::fields::duration::description`
- Engelska: The desired duration of the primary filtration cycle.
- Befintlig svenska: Önskad varaktighet för den primära filtreringscykeln.
- Granskad svenska: Önskad varaktighet för den primära filtreringscykeln.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13181. `component::smarttub::services::set_primary_filtration::fields::duration::name`
- Engelska: Duration
- Befintlig svenska: Varaktighet
- Granskad svenska: Varaktighet
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13182. `component::smarttub::services::set_primary_filtration::fields::start_hour::description`
- Engelska: The hour of the day at which to begin the primary filtration cycle.
- Befintlig svenska: Den timme på dagen då den primära filtreringscykeln ska påbörjas.
- Granskad svenska: Timmen på dygnet då den primära filtreringscykeln ska starta.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Förtydligar att fältet är dygnets timme.

### 13183. `component::smarttub::services::set_primary_filtration::fields::start_hour::name`
- Engelska: Start hour
- Befintlig svenska: Starttimme
- Granskad svenska: Starttimme
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13184. `component::smarttub::services::set_primary_filtration::name`
- Engelska: Update primary filtration settings
- Befintlig svenska: Uppdatera inställningarna för primär filtrering
- Granskad svenska: Uppdatera inställningarna för primär filtrering
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13185. `component::smarttub::services::set_secondary_filtration::description`
- Engelska: Updates the secondary filtration settings.
- Befintlig svenska: Uppdaterar inställningarna för sekundär filtrering.
- Granskad svenska: Uppdaterar inställningarna för sekundär filtrering.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13186. `component::smarttub::services::set_secondary_filtration::fields::mode::description`
- Engelska: The secondary filtration mode.
- Befintlig svenska: Det sekundära filtreringsläget.
- Granskad svenska: Det sekundära filtreringsläget.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13187. `component::smarttub::services::set_secondary_filtration::fields::mode::name`
- Engelska: Mode
- Befintlig svenska: Läge
- Granskad svenska: Läge
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13188. `component::smarttub::services::set_secondary_filtration::name`
- Engelska: Update secondary filtration settings
- Befintlig svenska: Uppdatera inställningarna för sekundär filtrering
- Granskad svenska: Uppdatera inställningarna för sekundär filtrering
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13189. `component::smarttub::services::snooze_reminder::description`
- Engelska: Temporarily suppresses the maintenance reminder on a hot tub.
- Befintlig svenska: Pausar tillfälligt underhållspåminnelsen för ett spabad.
- Granskad svenska: Pausar tillfälligt underhållspåminnelsen för ett spabad.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13190. `component::smarttub::services::snooze_reminder::fields::days::description`
- Engelska: The number of days to snooze the reminder.
- Befintlig svenska: Antalet dagar som påminnelsen ska pausas.
- Granskad svenska: Antalet dagar som påminnelsen ska skjutas upp.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: ”Snooze” betyder att påminnelsen skjuts upp, inte pausas.

### 13191. `component::smarttub::services::snooze_reminder::fields::days::name`
- Engelska: Days
- Befintlig svenska: Dagar
- Granskad svenska: Dagar
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13192. `component::smarttub::services::snooze_reminder::name`
- Engelska: Snooze a reminder
- Befintlig svenska: Skjut upp en påminnelse
- Granskad svenska: Skjut upp en påminnelse
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13201. `component::snapcast::services::restore::description`
- Engelska: Restores a previously taken snapshot of a media player.
- Befintlig svenska: Återställer en tidigare ögonblicksbild av en mediaspelare.
- Granskad svenska: Återställer mediaspelarens tidigare sparade uppspelningstillstånd.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Precisering mot Snapcasts implementation: snapshot sparar gruppens uppspelningstillstånd och restore återskapar det.

### 13202. `component::snapcast::services::restore::name`
- Engelska: Restore
- Befintlig svenska: Återställ
- Granskad svenska: Återställ
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13203. `component::snapcast::services::set_latency::description`
- Engelska: Sets the latency of a speaker.
- Befintlig svenska: Ställer in fördröjningen för en högtalare.
- Granskad svenska: Ställer in högtalarens fördröjning.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Naturligare ordföljd.

### 13204. `component::snapcast::services::set_latency::fields::latency::description`
- Engelska: Latency in milliseconds.
- Befintlig svenska: Fördröjning i millisekunder.
- Granskad svenska: Fördröjning i millisekunder.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13205. `component::snapcast::services::set_latency::fields::latency::name`
- Engelska: Latency
- Befintlig svenska: Fördröjning
- Granskad svenska: Fördröjning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13206. `component::snapcast::services::set_latency::name`
- Engelska: Set latency
- Befintlig svenska: Ställ in fördröjning
- Granskad svenska: Ställ in fördröjningen
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Lägger till bestämd form för den inställbara fördröjningen.

### 13207. `component::snapcast::services::snapshot::description`
- Engelska: Takes a snapshot of what is currently playing on a media player.
- Befintlig svenska: Tar en ögonblicksbild av vad som för närvarande spelas upp på en mediaspelare.
- Granskad svenska: Sparar mediaspelarens aktuella uppspelningstillstånd.
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Precisering mot Snapcasts implementation: snapshot sparar gruppens uppspelningstillstånd och restore återskapar det.

### 13208. `component::snapcast::services::snapshot::name`
- Engelska: Snapshot
- Befintlig svenska: Ögonblicksbild
- Granskad svenska: Spara uppspelningstillstånd
- Ändring sparad i Lokalise och API-verifierad.
- Kommentar: Precisering mot Snapcasts implementation: snapshot sparar gruppens uppspelningstillstånd och restore återskapar det.

## Historiska nycklar utan aktuell källväg

- Position 13193: `component::smtp::services::reload::description` — `Reloads smtp notify services.` → `Laddar om SMTP-aviseringstjänster.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13194: `component::smtp::services::reload::name` — `Reload` → `Ladda om`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13195: `component::snapcast::services::join::description` — `Groups players together in a single group.` → `Grupperar spelare i en och samma grupp.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13196: `component::snapcast::services::join::fields::entity_id::description` — `The players to join to the "master".` → `Spelare som ska anslutas till "huvudenheten".`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13197: `component::snapcast::services::join::fields::entity_id::name` — `Entity` → `Entitet`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13198: `component::snapcast::services::join::fields::master::description` — `Entity ID of the player to synchronize to.` → `Entitets-ID för spelaren som ska synkroniseras med.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13199: `component::snapcast::services::join::fields::master::name` — `Master` → `Huvudenhet`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13200: `component::snapcast::services::join::name` — `Join` → `Anslut`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13209: `component::snapcast::services::unjoin::description` — `Removes one or more players from a group.` → `Tar bort en eller flera spelare från en grupp.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13210: `component::snapcast::services::unjoin::name` — `Unjoin` → `Koppla bort`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13211: `component::snips::services::feedback_off::description` — `Turns feedback sounds off.` → `Stänger av återkopplingsljud.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13212: `component::snips::services::feedback_off::fields::site_id::description` — `Site to turn sounds on, defaults to all sites.` → `Plats för att aktivera ljud, standard är alla platser.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13213: `component::snips::services::feedback_off::fields::site_id::name` — `Site ID` → `Plats-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13214: `component::snips::services::feedback_off::name` — `Feedback off` → `Stäng av återkoppling`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13215: `component::snips::services::feedback_on::description` — `Turns feedback sounds on.` → `Slår på återkopplingsljud.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13216: `component::snips::services::feedback_on::fields::site_id::description` — `Site to turn sounds on, defaults to all sites.` → `Plats för att aktivera ljud, standard är alla platser.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13217: `component::snips::services::feedback_on::fields::site_id::name` — `Site ID` → `Plats-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13218: `component::snips::services::feedback_on::name` — `Feedback on` → `Aktivera återkoppling`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13219: `component::snips::services::say::description` — `Sends a TTS message to Snips.` → `Skickar ett TTS-meddelande till Snips.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13220: `component::snips::services::say::fields::custom_data::description` — `Custom data that will be included with all messages in this session.` → `Anpassad data som kommer att inkluderas med alla meddelanden i den här sessionen.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13221: `component::snips::services::say::fields::custom_data::name` — `Custom data` → `Anpassade data`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13222: `component::snips::services::say::fields::site_id::description` — `Site to use to start session, defaults to default.` → `Plats som ska användas för att starta sessionen. Om inget anges används standardplatsen.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13223: `component::snips::services::say::fields::site_id::name` — `Site ID` → `Plats-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13224: `component::snips::services::say::fields::text::description` — `Text to say.` → `Text som ska sägas upp.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13225: `component::snips::services::say::fields::text::name` — `Text` → `Text`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13226: `component::snips::services::say::name` — `Say` → `Säg`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13227: `component::snips::services::say_action::description` — `Sends a TTS message to Snips to listen for a response.` → `Skickar ett TTS-meddelande till Snips för att lyssna efter ett svar.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13228: `component::snips::services::say_action::fields::can_be_enqueued::description` — `Whether the session should wait for an open session to end. Otherwise it is dropped if another session is already running.` → `Anger om sessionen ska vänta på att en öppen session avslutas. Annars avbryts den om en annan session redan är igång.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13229: `component::snips::services::say_action::fields::can_be_enqueued::name` — `Can be enqueued` → `Kan placeras i kö`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13230: `component::snips::services::say_action::fields::custom_data::description` — `Custom data that will be included with all messages in this session.` → `Anpassad data som kommer att inkluderas med alla meddelanden i den här sessionen.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13231: `component::snips::services::say_action::fields::custom_data::name` — `Custom data` → `Anpassade data`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13232: `component::snips::services::say_action::fields::intent_filter::description` — `Optional Array of Strings - A list of intents names to restrict the NLU resolution to on the first query.` → `Valfri strängmatris – en lista med avsiktsnamn som begränsar NLU-tolkningen vid den första frågan.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13233: `component::snips::services::say_action::fields::intent_filter::name` — `Intent filter` → `Avsiktsfilter`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13234: `component::snips::services::say_action::fields::site_id::description` — `Site to use to start session, defaults to default.` → `Plats som ska användas för att starta sessionen. Om inget anges används standardplatsen.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13235: `component::snips::services::say_action::fields::site_id::name` — `Site ID` → `Plats-ID`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13236: `component::snips::services::say_action::fields::text::description` — `Text to say.` → `Text som ska sägas upp.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13237: `component::snips::services::say_action::fields::text::name` — `Text` → `Text`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.

## Osäker referens och uppföljning

Uppföljning: verifiera fortfarande RainMachine-appens menyväg `Settings > Weather > Developer` mot enheten. Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; språktexterna är däremot sparade och API-återlästa.

Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; översättningstexterna är sparade och API-återlästa. Ingen av de fem aktiva referenserna behövde ändras.

## TMX och fortsatt status

TMX: 53340 poster (92 nya och 28 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `917dbea8ed7ef727923c5d1429a151e50d824054c5cbfe037a95a78784d8485d`.

Nästa position: **13238**. Core-granskningen fortsätter; omfattningen är inte färdig.
