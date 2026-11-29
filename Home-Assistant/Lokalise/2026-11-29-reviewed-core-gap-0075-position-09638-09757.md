# Home Assistant Core – granskning batch 75

Granskade Lokalise-positioner **9638–9757** (120 rader) mot Home Assistant Core `dev`, revision `caed1d35c8939e89e5a4431cb4e0efb5429eefca`.

## Resultat

- 79 direkta källmatchningar, 30 referenser och 11 gamla källvägar utan aktivt källblad. Alla 30 referenser verifierades mot 21 live-ägare. Tre aktiva YouTube-källägare identifierades för motsvarande gamla konfigurationsvägar.
- Samtliga 11 föråldrade vägar förekommer redan i den fullständiga källsaknadsrapporten från 2026-11-25. Åtta äldre värden bevaras enbart som historisk TM-information; tre motsvarar dagens gemensamma eller omflyttade ägare. De redovisas inte som nya aktiva saknade strängar.
- 21 strängar ändrades och samtliga 21 lästes tillbaka efter Lokalise API-sparning. Fyra av ändringarna rättar retroaktivt DSMR-etiketterna för effektproduktion och effektförbrukning i fas L1 och L2 så att de stämmer med L3. Tomma mål 0, platshållaravvikelser 0, redan radgranskade nycklar 0.
- Granskningen rättade DSMR:s effekt-, max- och elkvalitetsnamn; Yalex BLE-annonsering; ElectraSmart-feltext; Insteon-åsidosättning; Rituals rumsstorlek; Hass.io:s monteringsfel; och IMAP:s händelsedatamall.
- Svenska kraftnät definierar ”spänningsdipp” som en kortvarig spänningssänkning och använder termen i tekniska riktlinjer. Hunspell saknade `spänningsdipp` och `rumsstorlek`; båda orden och böjningarna är tillagda i verktygsgrenen och täcks av regressioner. De 20 Hunspell-testerna passerar. `svlang skrivregler --enable-interpunktion` och `svlang svengelska` gav inga fel. Ingen extra verktygsrelease skapades; dagens release fanns redan.
- Lokalise nekar granskningsflaggan `is_reviewed` med HTTP 403; textvärdena är sparade och API-återlästa.

## Sparade ändringar

| Fullständig nyckel | Befintlig text | Föreslagen och sparad text | Motivering |
|---|---|---|---|
| `component::dsmr::entity::sensor::instantaneous_active_power_l3_negative::name` | Effektproduktion fas L3 | Producerad effekt i fas L3 | Gör etiketten idiomatisk och tydlig om producerad effekt per fas; samma rättelse tillämpas retroaktivt på L1 och L2. |
| `component::dsmr::entity::sensor::instantaneous_active_power_l3_positive::name` | Effektförbrukning fas L3 | Förbrukad effekt i fas L3 | Gör etiketten idiomatisk och tydlig om förbrukad effekt per fas; samma rättelse tillämpas retroaktivt på L1 och L2. |
| `component::dsmr::entity::sensor::max_current_per_phase::name` | Max ström per fas | Maximal ström per fas | Expanderar det talspråkliga ”Max” till svensk adjektivform. |
| `component::dsmr::entity::sensor::max_power_per_phase::name` | Max effekt per fas | Maximal effekt per fas | Expanderar det talspråkliga ”Max” till svensk adjektivform. |
| `component::dsmr::entity::sensor::voltage_sag_l1_count::name` | Spänningsfall i fas L1 | Antal spänningsdippar i fas L1 | Återger räknarvärdet som antal spänningsdippar, med elkvalitetstermen som används av Svenska kraftnät. |
| `component::dsmr::entity::sensor::voltage_sag_l2_count::name` | Spänningsfall i fas L2 | Antal spänningsdippar i fas L2 | Återger räknarvärdet som antal spänningsdippar, med elkvalitetstermen som används av Svenska kraftnät. |
| `component::dsmr::entity::sensor::voltage_sag_l3_count::name` | Spänningsfall i fas L3 | Antal spänningsdippar i fas L3 | Återger räknarvärdet som antal spänningsdippar, med elkvalitetstermen som används av Svenska kraftnät. |
| `component::dsmr::entity::sensor::voltage_swell_l1_count::name` | Spänningsökning i fas L1 | Antal spänningshöjningar i fas L1 | Återger räknarvärdet som antal spänningshöjningar. |
| `component::dsmr::entity::sensor::voltage_swell_l2_count::name` | Spänningsökning i fas L2 | Antal spänningshöjningar i fas L2 | Återger räknarvärdet som antal spänningshöjningar. |
| `component::dsmr::entity::sensor::voltage_swell_l3_count::name` | Spänningsökning i fas L3 | Antal spänningshöjningar i fas L3 | Återger räknarvärdet som antal spänningshöjningar. |
| `component::yalexs_ble::options::step::device_options::description` | Om låset inte stöder push-uppdateringar via annonser eller om du vill att låsfunktionen ska vara mer responsiv kan du aktivera alltid uppkopplat läge. Alltid ansluten gör att låset förblir anslutet till Home Assistant via Bluetooth, vilket kommer att använda mer batteri. | Om låset inte stöder push-uppdateringar via Bluetooth-annonsering eller om du vill att låset ska reagera snabbare, kan du aktivera läget Alltid ansluten. Då förblir låset anslutet till Home Assistant via Bluetooth, vilket ökar batteriförbrukningen. | Precisera BLE-annonsering, förkorta meningen och uttryck batterikonsekvensen naturligt. |
| `component::electrasmart::config::error::invalid_phone_number` | Antingen fel telefonnummer eller oregistrerad användare | Telefonnumret är felaktigt eller användaren är inte registrerad. | Ersätter en elliptisk ordagrann fras med en tydlig, grammatisk feltext. |
| `component::insteon::options::step::init::menu_options::add_override` | Lägg till en enhetsåsidosättning. | Lägg till en åsidosättning för enheten. | Gör ”device override” begripligt som en åsidosättning av enhetens inställningar. |
| `component::insteon::options::step::init::menu_options::remove_override` | Ta bort en åsidosättning av en enhet. | Ta bort enhetens åsidosättning. | Gör ”device override” begripligt som en åsidosättning av enhetens inställningar. |
| `component::rituals_perfume_genie::entity::select::room_size_square_meter::name` | Rumstorlek | Rumsstorlek | Rättar sammansättningen från ”Rumstorlek” till ”Rumsstorlek”. |
| `component::hassio::issues::issue_mount_mount_failed::fix_flow::step::fix_menu::description` | Det gick inte att konfigurera `{reference}`. Detta kan inträffa när lagringsenheten inte går att nå eller när lokala data blockerar monteringsplatsen. Kontrollera värdloggarna för felmeddelanden från monteringstjänsten för mer information.<br><br>Använd kommandot ”reload” för att försöka igen. Om du behöver uppdatera `{reference}`, gå till [lagring]({storage_url}). | Det gick inte att montera `{reference}`. Det kan hända om lagringsenheten inte går att nå eller om lokala data blockerar monteringsplatsen. Kontrollera värdloggarna efter fel från monteringstjänsten för mer information.<br><br>Välj ”Ladda om” för att försöka igen. Om du behöver ändra `{reference}`, gå till [lagring]({storage_url}). | Korrigerar ”set up” efter funktionens monteringskontext och använder den svenska menyåtgärden Ladda om. |
| `component::imap::options::step::init::data::custom_event_data_template` | Mall för att skapa anpassad händelsedata | Mall för att skapa data för en anpassad händelse | Gör beskrivningen av en mall för data till en anpassad händelse idiomatisk. |
| `component::dsmr::entity::sensor::instantaneous_active_power_l1_negative::name` | Effektproduktion fas L1 | Producerad effekt i fas L1 | Retroaktiv konsekvensrättning av samma DSMR fasetikett som i den aktuella batchen. |
| `component::dsmr::entity::sensor::instantaneous_active_power_l1_positive::name` | Effektförbrukning fas L1 | Förbrukad effekt i fas L1 | Retroaktiv konsekvensrättning av samma DSMR fasetikett som i den aktuella batchen. |
| `component::dsmr::entity::sensor::instantaneous_active_power_l2_negative::name` | Effektproduktion fas L2 | Producerad effekt i fas L2 | Retroaktiv konsekvensrättning av samma DSMR fasetikett som i den aktuella batchen. |
| `component::dsmr::entity::sensor::instantaneous_active_power_l2_positive::name` | Effektförbrukning fas L2 | Förbrukad effekt i fas L2 | Retroaktiv konsekvensrättning av samma DSMR fasetikett som i den aktuella batchen. |

Nästa Lokalise-position: **9758**.
