# Home Assistant Core – liveändringar som väntar på granskning

Lokalise-liveexporten innehåller **77 619** Core-nycklar med svensk/engelsk text (77 621 segment). Av **3 310** poster som skiljer sig från föregående snapshot matchar **2 544** en tidigare granskning utan efterföljande ändring. **370** poster har följdgranskats; **395** aktiva liveändringar återstår. Därutöver finns **1** källfrånvarande uppföljning som inte får tas in i aktiv Core-TMX. Senaste batchen verifierade 24 liveposter mot tidigare QA/API och TMX; inga dubblettändringar behövdes. Nästa aktiva nyckel-ID: **937286366**. Se [senaste batchrapport](2026-11-28-reconciled-live-delta-934410989-936526341.md) och [fullständig kö](2026-11-28-live-change-pending.md).


## Första posterna som återstår

| Key ID | Fullständig nyckel | Engelska | Svenska nu | Tidigare export |
|---:|---|---|---|---|
| 951645672 | `component::air_quality::conditions::is_radon_value::fields::threshold::name` | Threshold type | Tröskeltyp | Tröskelvärdestyp |
| 951745085 | `component::sensibo::exceptions::no_username::message` | Could not retrieve username, ensure your Sensibo account has a proper username and try again | Det gick inte att hämta användarnamnet. Kontrollera att ditt Sensibo-konto har ett giltigt användarnamn och försök igen. | Användarnamnet kunde inte hämtas. Ett giltigt användarnamn krävs för ditt Sensibo-konto. Försök igen. |
| 951753993 | `component::ukraine_alarm::exceptions::deprecated_state_region::message` | The region {region_name} is a state-level region, which is no longer supported. Remove this integration entry and add it again, selecting a district or community. | Regionen {region_name} ligger på delstatsnivå och stöds inte längre. Ta bort den här integrationsposten och lägg till den igen genom att välja ett distrikt eller en kommun. | Regionen {region_name} är en region på högsta administrativa nivå, som inte längre stöds. Ta bort den här integrationsposten och lägg till den igen genom att välja ett distrikt eller en kommun. |
| 951761348 | `component::mystrom::exceptions::cannot_connect::message` | No route to myStrom device: {host} | Ingen nätverksväg till myStrom-enheten {host}. | Ingen väg till myStrom-enheten: {host} |
| 951761363 | `component::prosegur::exceptions::cannot_connect::message` | Could not connect with Prosegur backend | Kunde inte ansluta till Prosegurs system. | Kunde inte ansluta till Prosegurs serverdel |
| 951941544 | `component::midea::entity::sensor::wash_program::state::color` | Color | Kulörtvätt | Färg |
| 951941554 | `component::midea::entity::sensor::wash_program::state::enzyme` | Enzyme | Enzymtvätt | Enzym |
| 951941563 | `component::midea::entity::sensor::wash_program::state::fresh_air` | Fresh air | Uppfräschning med luft | Friskluft |
| 951941564 | `component::midea::entity::sensor::wash_program::state::fresh_remove_wrinkle` | Fresh remove wrinkle | Uppfräschning för att ta bort skrynklor | Uppfräschning med skrynkelskydd |
| 951941627 | `component::midea::entity::sensor::wash_progress::state::hi_speed_spin` | High Speed Spinning | Snabbcentrifugering | Höghastighetscentrifugering |
| 951947658 | `component::unifiprotect::issues::setting_mirror_deprecated::title` | Read-only setting entity deprecated | Den skrivskyddade inställningsentiteten är föråldrad | Skrivskyddad inställningsentitet är föråldrad |
| 951960668 | `component::watergate::exceptions::auto_shut_off_update_failed::message` | Failed to update auto shut-off | Det gick inte att uppdatera inställningen för automatisk avstängning. | Det gick inte att uppdatera automatisk avstängning |
| 951964598 | `component::zonneplan::entity::sensor::earned_today::name` | Earned today | Intjänat belopp i dag | Intjänat i dag |
| 951964599 | `component::zonneplan::entity::sensor::energy_charged_today::name` | Energy charged today | Energi som laddats i dag | Energi laddad i dag |
| 951964600 | `component::zonneplan::entity::sensor::energy_discharged_today::name` | Energy discharged today | Energi som laddats ur i dag | Energi urladdad i dag |
| 951989058 | `component::neopool::entity::select::filtvalve_mode::name` | Backwash valve mode | Backspolningsventilens läge | Läge för backspolningsventil |
| 951989072 | `component::neopool::entity::select::intelligent_filt_min_time::name` | Intelligent: minimum filtration time | Intelligent läge: minsta filtreringstid | Intelligent: minsta filtreringstid |
| 952061493 | `component::bsblan::services::set_heating_schedule::fields::friday_slots::description` | Time periods for Friday. Add multiple slots for different heating periods throughout the day. | Tidsperioder för fredag. Lägg till flera intervall för olika perioder under dagen. | Tidsperioder för fredag. Lägg till flera intervall för olika uppvärmningsperioder under dagen. |
| 952061494 | `component::bsblan::services::set_heating_schedule::fields::friday_slots::name` | Friday time slots | Tidsintervall för fredag | Tidsintervall på fredag |
| 952061495 | `component::bsblan::services::set_heating_schedule::fields::monday_slots::description` | Time periods for Monday. Add multiple slots for different heating periods throughout the day. | Tidsperioder för måndag. Lägg till flera intervall för olika perioder under dagen. | Tidsperioder för måndag. Lägg till flera intervall för olika uppvärmningsperioder under dagen. |
| 952061496 | `component::bsblan::services::set_heating_schedule::fields::monday_slots::name` | Monday time slots | Tidsintervall för måndag | Tidsintervall på måndag |
| 952061497 | `component::bsblan::services::set_heating_schedule::fields::saturday_slots::description` | Time periods for Saturday. Add multiple slots for different heating periods throughout the day. | Tidsperioder för lördag. Lägg till flera intervall för olika perioder under dagen. | Tidsperioder för lördag. Lägg till flera intervall för olika uppvärmningsperioder under dagen. |
| 952061498 | `component::bsblan::services::set_heating_schedule::fields::saturday_slots::name` | Saturday time slots | Tidsintervall för lördag | Tidsintervall på lördag |
| 952061499 | `component::bsblan::services::set_heating_schedule::fields::sunday_slots::description` | Time periods for Sunday. Add multiple slots for different heating periods throughout the day. | Tidsperioder för söndag. Lägg till flera intervall för olika perioder under dagen. | Tidsperioder för söndag. Lägg till flera intervall för olika uppvärmningsperioder under dagen. |

Nästa aktiva nyckel-ID: **951645672**. Aktiv granskning återstår för **227** delta-poster; **2711** matchar tidigare granskningar och **371** har följdgranskats.

## Example automation using `{new_action_1}` action:

{example_yaml_1}

## Example automation using `{new_action_2}` action:

{example_yaml_2} | Åtgärden `{action}` är föråldrad och tas bort i en framtida version.

Uppdatera dina automationer och skript så att de i stället använder aviseringsentiteterna med åtgärden `{new_action_1}` eller `{new_action_2}`.

## Exempel på automation med åtgärden `{new_action_1}`:

{example_yaml_1}

## Exempel på automation med åtgärden `{new_action_2}`:

{example_yaml_2} | Åtgärden `{action}` är föråldrad och tas bort i en framtida version.

Uppdatera dina automationer och skript så att de använder aviseringsentiteterna med åtgärderna `{new_action_1}` eller `{new_action_2}` i stället.

## Exempel på automation som använder åtgärden `{new_action_1}`:

{example_yaml_1}

## Exempel på automation som använder åtgärden `{new_action_2}`:

{example_yaml_2} |
| 950449332 | `component::nfandroidtv::services::send_message::fields::interactive::description` | Interactive mode that enables manual dismissal or expansion for additional details via the remote control. | Interaktivt läge där du kan avvisa aviseringen eller visa fler uppgifter med fjärrkontrollen. | Interaktivt läge som gör det möjligt att avvisa manuellt eller visa mer information med fjärrkontrollen. |

Nästa aktiva nyckel-ID: **951645672**. Aktiv granskning återstår för **275** delta-poster; **2663** matchar tidigare granskningar och **371** har följdgranskats.
