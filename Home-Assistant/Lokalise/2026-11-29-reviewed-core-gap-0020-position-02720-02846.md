# Home Assistant Core – dokumentationslucka 20

Radgranskad 2026-11-29 mot Core-revision `d196f8e1c81f381e13aff5c16173a065e4d63d8a`. Urvalet är nästa 120 nycklar i stigande indexordning utan tidigare radgranskningspost, positionsvärden 2720–2846. **115** har aktuell källväg: 73 direkta källmatchningar och 42 referensnycklar. Fem äldre nycklar saknar aktuell källväg; samtliga var redan identifierade i Git-historikrapporten och förs vidare utan dubblerat översättningsarbete.

**14 korrigeringar** sparades och API-återlästes; 101 aktuella mål verifierades och behölls. Referenser: 42/42 aliasträffar matchar ägarnas källtext och svenska mål live. Platshållare 120/120; pluralnycklar 0.

## Rad-för-rad-granskning

| Position | Fullständig nyckel | Engelska | Svenska före | Svenska efter | Kommentar / status |
|---:|---|---|---|---|---|
| 2720 | `component::shelly::device_automation::trigger_type::triple` | {subtype} triple clicked | {subtype} trippelklickades | ”{subtype}” trycktes ned tre gånger | Shelly-händelsen gäller en fysisk knapp och följer den granskade terminologin för knapptryckningar. Ändringen sparad i Lokalise och återläst. |
| 2721 | `component::somfy_mylink::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2722 | `component::somfy_mylink::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2723 | `component::somfy_mylink::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2724 | `component::somfy_mylink::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2725 | `component::somfy_mylink::config::step::user::data::host` | Host | Värd | Värd | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2726 | `component::somfy_mylink::config::step::user::data::port` | Port | Port | Port | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2727 | `component::somfy_mylink::config::step::user::data::system_id` | System ID | System-ID | System-ID | Radgranskad; befintlig översättning behålls. |
| 2729 | `component::somfy_mylink::options::abort::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2730 | `component::somfy_mylink::options::step::init::title` | Configure MyLink options | Konfigurera MyLink-alternativ | Konfigurera MyLink-alternativ | Radgranskad; befintlig översättning behålls. |
| 2731 | `component::zwave_js::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2732 | `component::zwave_js::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2733 | `component::zwave_js::config::error::invalid_ws_url` | Invalid websocket URL | Ogiltig WebSocket-URL | Ogiltig WebSocket-URL | Radgranskad; befintlig översättning behålls. |
| 2734 | `component::zwave_js::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2735 | `component::roomba::config::abort::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2737 | `component::roomba::config::step::link::title` | Retrieve password | Hämta lösenord | Hämta lösenord | Radgranskad; befintlig översättning behålls. |
| 2738 | `component::roomba::config::step::link_manual::data::password` | Password | Lösenord | Lösenord | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2740 | `component::roomba::config::step::link_manual::title` | Enter password | Ange lösenord | Ange lösenord | Radgranskad; befintlig översättning behålls. |
| 2741 | `component::roomba::config::step::manual::data::host` | Host | Värd | Värd | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2742 | `component::roomba::config::step::manual::description` | No Roomba or Braava have been discovered on your network. | Inga Roomba eller Braava har upptäckts i ditt nätverk. | Inga Roomba eller Braava har upptäckts i ditt nätverk. | Radgranskad; befintlig översättning behålls. |
| 2743 | `component::roomba::config::step::manual::title` | Manually connect to the device | Anslut till enheten manuellt | Anslut till enheten manuellt | Radgranskad; befintlig översättning behålls. |
| 2744 | `component::somfy_mylink::options::step::init::data::target_id` | Configure options for a cover. | Konfigurera alternativ för ett skydd. | Konfigurera alternativ för ett solskydd. | Somfy MyLink-komponenten exponerar solskydd; ”skydd” är en felaktig ordagrann översättning av cover. Ändringen sparad i Lokalise och återläst. |
| 2745 | `component::somfy_mylink::options::step::target_config::data::reverse` | Cover is reversed | Skyddet är omvänt | Solskyddet är omvänt | Somfy MyLink hanterar solskydd; byt det missvisande ”skyddet” mot rätt enhetsterm. Ändringen sparad i Lokalise och återläst. |
| 2746 | `component::somfy_mylink::options::step::target_config::description` | Configure options for `{target_name}` | Konfigurera alternativ för `{target_name}` | Konfigurera alternativ för `{target_name}` | Radgranskad; befintlig översättning behålls. |
| 2747 | `component::somfy_mylink::options::step::target_config::title` | Configure MyLink cover | Konfigurera MyLink-skydd | Konfigurera MyLink-solskydd | Titeln gäller inställningar för Somfy MyLink-solskydd. Ändringen sparad i Lokalise och återläst. |
| 2748 | `component::foscam::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2749 | `component::foscam::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2750 | `component::foscam::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2751 | `component::foscam::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2752 | `component::foscam::config::step::user::data::host` | Host | Värd | Värd | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2753 | `component::foscam::config::step::user::data::password` | Password | Lösenord | Lösenord | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2754 | `component::foscam::config::step::user::data::port` | Port | Port | Port | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2756 | `component::foscam::config::step::user::data::username` | Username | Användarnamn | Användarnamn | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2757 | `component::somfy_mylink::config::flow_title` | {mac} ({ip}) | {mac} ({ip}) | {mac} ({ip}) | Radgranskad; befintlig översättning behålls. |
| 2758 | `component::roomba::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2759 | `component::roomba::config::abort::not_irobot_device` | Discovered device is not an iRobot device | Upptäckt enhet är inte en iRobot-enhet | Den upptäckta enheten är inte en iRobot-enhet. | Lägger till den saknade bestämda artikeln. Ändringen sparad i Lokalise och återläst. |
| 2760 | `component::roomba::config::flow_title` | {name} ({host}) | {name} ({host}) | {name} ({host}) | Radgranskad; befintlig översättning behålls. |
| 2761 | `component::powerwall::config::flow_title` | {name} ({ip_address}) | {name} ({ip_address}) | {name} ({ip_address}) | Radgranskad; befintlig översättning behålls. |
| 2762 | `component::unifi::config::abort::reauth_successful` | Re-authentication was successful | Återautentisering lyckades | Återautentisering lyckades | Historisk Lokalise-nyckel utan matchande aktuell Core-källväg; tidigare identifierad i Git-historikrapporten, måltexten behålls och källvägen följs upp. |
| 2763 | `component::unifi::config::flow_title` | {name} ({host}) | {name} ({host}) | {name} ({host}) | Radgranskad; befintlig översättning behålls. |
| 2764 | `component::lutron_caseta::config::abort::not_lutron_device` | Discovered device is not a Lutron device | Upptäckt enhet är inte en Lutron-enhet | Upptäckt enhet är inte en Lutron-enhet | Radgranskad; befintlig översättning behålls. |
| 2765 | `component::lutron_caseta::config::flow_title` | {name} ({host}) | {name} ({host}) | {name} ({host}) | Radgranskad; befintlig översättning behålls. |
| 2768 | `component::lutron_caseta::config::step::user::data::host` | Host | Värd | Värd | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2769 | `component::lutron_caseta::config::step::user::description` | Enter the IP address of the device. | Ange enhetens IP-adress. | Ange enhetens IP-adress. | Radgranskad; befintlig översättning behålls. |
| 2770 | `component::lutron_caseta::config::step::user::title` | Automatically connect to the bridge | Automatisk anslutning till bryggan | Automatisk anslutning till bryggan | Radgranskad; befintlig översättning behålls. |
| 2771 | `component::econet::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2772 | `component::econet::config::abort::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2773 | `component::econet::config::abort::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2774 | `component::econet::config::error::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2775 | `component::econet::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2776 | `component::econet::config::step::user::data::email` | Email | E-post | E-post | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2777 | `component::econet::config::step::user::data::password` | Password | Lösenord | Lösenord | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2778 | `component::econet::config::step::user::title` | Set up Rheem EcoNet Account | Konfigurera Rheem EcoNet-konto | Konfigurera Rheem EcoNet-konto | Radgranskad; befintlig översättning behålls. |
| 2779 | `component::lutron_caseta::device_automation::trigger_subtype::button_1` | First button | Första knappen | Första knappen | Radgranskad; befintlig översättning behålls. |
| 2780 | `component::lutron_caseta::device_automation::trigger_subtype::button_2` | Second button | Andra knappen | Andra knappen | Radgranskad; befintlig översättning behålls. |
| 2781 | `component::lutron_caseta::device_automation::trigger_subtype::button_3` | Third button | Tredje knappen | Tredje knappen | Radgranskad; befintlig översättning behålls. |
| 2782 | `component::lutron_caseta::device_automation::trigger_subtype::button_4` | Fourth button | Fjärde knappen | Fjärde knappen | Radgranskad; befintlig översättning behålls. |
| 2783 | `component::lutron_caseta::device_automation::trigger_subtype::close_1` | Close 1 | Stäng 1 | Stäng 1 | Radgranskad; befintlig översättning behålls. |
| 2784 | `component::lutron_caseta::device_automation::trigger_subtype::close_2` | Close 2 | Stäng 2 | Stäng 2 | Radgranskad; befintlig översättning behålls. |
| 2785 | `component::lutron_caseta::device_automation::trigger_subtype::close_3` | Close 3 | Stäng 3 | Stäng 3 | Radgranskad; befintlig översättning behålls. |
| 2786 | `component::lutron_caseta::device_automation::trigger_subtype::close_4` | Close 4 | Stäng 4 | Stäng 4 | Radgranskad; befintlig översättning behålls. |
| 2787 | `component::lutron_caseta::device_automation::trigger_subtype::close_all` | Close all | Stäng alla | Stäng alla | Radgranskad; befintlig översättning behålls. |
| 2788 | `component::lutron_caseta::device_automation::trigger_subtype::group_1_button_1` | First Group first button | Första gruppens första knapp | Första gruppens första knapp | Radgranskad; befintlig översättning behålls. |
| 2789 | `component::lutron_caseta::device_automation::trigger_subtype::group_1_button_2` | First Group second button | Första gruppens andra knapp | Första gruppens andra knapp | Radgranskad; befintlig översättning behålls. |
| 2790 | `component::lutron_caseta::device_automation::trigger_subtype::group_2_button_1` | Second Group first button | Andra gruppens första knapp | Andra gruppens första knapp | Radgranskad; befintlig översättning behålls. |
| 2791 | `component::lutron_caseta::device_automation::trigger_subtype::group_2_button_2` | Second Group second button | Andra gruppens andra knapp | Andra gruppens andra knapp | Radgranskad; befintlig översättning behålls. |
| 2792 | `component::lutron_caseta::device_automation::trigger_subtype::lower` | Lower | Sänk | Sänk | Radgranskad; befintlig översättning behålls. |
| 2793 | `component::lutron_caseta::device_automation::trigger_subtype::lower_1` | Lower 1 | Sänk 1 | Sänk 1 | Radgranskad; befintlig översättning behålls. |
| 2794 | `component::lutron_caseta::device_automation::trigger_subtype::lower_2` | Lower 2 | Sänk 2 | Sänk 2 | Radgranskad; befintlig översättning behålls. |
| 2795 | `component::lutron_caseta::device_automation::trigger_subtype::lower_3` | Lower 3 | Sänk 3 | Sänk 3 | Radgranskad; befintlig översättning behålls. |
| 2796 | `component::lutron_caseta::device_automation::trigger_subtype::lower_4` | Lower 4 | Sänk 4 | Sänk 4 | Radgranskad; befintlig översättning behålls. |
| 2797 | `component::lutron_caseta::device_automation::trigger_subtype::lower_all` | Lower all | Sänk alla | Sänk alla | Radgranskad; befintlig översättning behålls. |
| 2798 | `component::lutron_caseta::device_automation::trigger_subtype::off` | Off | Av | Av | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2799 | `component::lutron_caseta::device_automation::trigger_subtype::on` | On | På | På | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2800 | `component::lutron_caseta::device_automation::trigger_subtype::open_1` | Open 1 | Öppna 1 | Öppna 1 | Radgranskad; befintlig översättning behålls. |
| 2801 | `component::lutron_caseta::device_automation::trigger_subtype::open_2` | Open 2 | Öppna 2 | Öppna 2 | Radgranskad; befintlig översättning behålls. |
| 2802 | `component::lutron_caseta::device_automation::trigger_subtype::open_3` | Open 3 | Öppna 3 | Öppna 3 | Radgranskad; befintlig översättning behålls. |
| 2803 | `component::lutron_caseta::device_automation::trigger_subtype::open_4` | Open 4 | Öppna 4 | Öppna 4 | Radgranskad; befintlig översättning behålls. |
| 2804 | `component::lutron_caseta::device_automation::trigger_subtype::open_all` | Open all | Öppna alla | Öppna alla | Radgranskad; befintlig översättning behålls. |
| 2805 | `component::lutron_caseta::device_automation::trigger_subtype::raise` | Raise | Höj | Höj | Radgranskad; befintlig översättning behålls. |
| 2806 | `component::lutron_caseta::device_automation::trigger_subtype::raise_1` | Raise 1 | Höj 1 | Höj 1 | Radgranskad; befintlig översättning behålls. |
| 2807 | `component::lutron_caseta::device_automation::trigger_subtype::raise_2` | Raise 2 | Höj 2 | Höj 2 | Radgranskad; befintlig översättning behålls. |
| 2808 | `component::lutron_caseta::device_automation::trigger_subtype::raise_3` | Raise 3 | Höj 3 | Höj 3 | Radgranskad; befintlig översättning behålls. |
| 2809 | `component::lutron_caseta::device_automation::trigger_subtype::raise_4` | Raise 4 | Höj 4 | Höj 4 | Radgranskad; befintlig översättning behålls. |
| 2810 | `component::lutron_caseta::device_automation::trigger_subtype::raise_all` | Raise all | Höj alla | Höj alla | Radgranskad; befintlig översättning behålls. |
| 2811 | `component::lutron_caseta::device_automation::trigger_subtype::stop` | Stop (favorite) | Stoppa (favorit) | Stoppa (favorit) | Radgranskad; befintlig översättning behålls. |
| 2812 | `component::lutron_caseta::device_automation::trigger_subtype::stop_1` | Stop 1 | Stoppa 1 | Stoppa 1 | Radgranskad; befintlig översättning behålls. |
| 2813 | `component::lutron_caseta::device_automation::trigger_subtype::stop_2` | Stop 2 | Stoppa 2 | Stoppa 2 | Radgranskad; befintlig översättning behålls. |
| 2814 | `component::lutron_caseta::device_automation::trigger_subtype::stop_3` | Stop 3 | Stoppa 3 | Stoppa 3 | Radgranskad; befintlig översättning behålls. |
| 2815 | `component::lutron_caseta::device_automation::trigger_subtype::stop_4` | Stop 4 | Stoppa 4 | Stoppa 4 | Radgranskad; befintlig översättning behålls. |
| 2816 | `component::lutron_caseta::device_automation::trigger_subtype::stop_all` | Stop all | Stoppa alla | Stoppa alla | Radgranskad; befintlig översättning behålls. |
| 2817 | `component::lutron_caseta::device_automation::trigger_type::press` | "{subtype}" pressed | "{subtype}" trycktes | ”{subtype}” trycktes ned | Detta beskriver att en fysisk Lutron-knapp trycks ned. Ändringen sparad i Lokalise och återläst. |
| 2818 | `component::lutron_caseta::device_automation::trigger_type::release` | "{subtype}" released | "{subtype}" släpptes | ”{subtype}” släpptes upp | Beskriver att den fysiska knappen släpps upp och skiljer händelsen från knapptryckningen. Ändringen sparad i Lokalise och återläst. |
| 2819 | `component::zwave_js::config::abort::addon_get_discovery_info_failed` | Failed to get Z-Wave JS app discovery info. | Det gick inte att hämta upptäcktsinformation för Z-Wave-tillägget. | Det gick inte att hämta upptäcktsinformation för Z-Wave JS-appen. | Aktuell källa avser Z-Wave JS-appen, inte ett allmänt tillägg. Ändringen sparad i Lokalise och återläst. |
| 2820 | `component::zwave_js::config::abort::addon_info_failed` | Failed to get Z-Wave JS app info. | Det gick inte att hämta information om Z-Wave-tillägget. | Det gick inte att hämta information om Z-Wave JS-appen. | Synkar appnamnet med den aktuella källtexten. Ändringen sparad i Lokalise och återläst. |
| 2821 | `component::zwave_js::config::abort::addon_install_failed` | Failed to install the Z-Wave JS app. | Det gick inte att installera Z-Wave-tillägget. | Det gick inte att installera Z-Wave JS-appen. | Aktuell källa avser appen. Ändringen sparad i Lokalise och återläst. |
| 2822 | `component::zwave_js::config::abort::addon_set_config_failed` | Failed to set Z-Wave JS app configuration. | Det gick inte att konfigurera Z-Wave-tillägget. | Det gick inte att konfigurera Z-Wave JS-appen. | Aktuell källa avser appen. Ändringen sparad i Lokalise och återläst. |
| 2823 | `component::zwave_js::config::abort::already_in_progress` | This is already being configured. Finish the existing configuration before starting again. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Konfigurationen pågår redan. Slutför den innan du startar en ny. | Historisk Lokalise-nyckel utan matchande aktuell Core-källväg; tidigare identifierad i Git-historikrapporten, måltexten behålls och källvägen följs upp. |
| 2824 | `component::zwave_js::config::abort::cannot_connect` | Failed to connect | Det gick inte att ansluta | Det gick inte att ansluta | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2825 | `component::zwave_js::config::error::addon_start_failed` | Failed to start the Z-Wave JS app. Check the configuration. | Det gick inte att starta Z-Wave JS-appen. Kontrollera inställningarna. | Det gick inte att starta Z-Wave JS-appen. Kontrollera inställningarna. | Radgranskad; befintlig översättning behålls. |
| 2826 | `component::zwave_js::config::progress::install_addon` | Installation can take several minutes | Installationen kan ta flera minuter | Installationen kan ta flera minuter | Radgranskad; befintlig översättning behålls. |
| 2827 | `component::zwave_js::config::step::hassio_confirm::title` | Set up Z-Wave integration with the Z-Wave add-on | Konfigurera Z-Wave-integrationen med Z-Wave JS-tillägget | Konfigurera Z-Wave-integrationen med Z-Wave JS-tillägget | Historisk Lokalise-nyckel utan matchande aktuell Core-källväg; tidigare identifierad i Git-historikrapporten, måltexten behålls och källvägen följs upp. |
| 2828 | `component::zwave_js::config::step::install_addon::title` | Installing app | Installerar tillägg | Installerar app | Översätter aktuell källa ”Installing app” korrekt. Ändringen sparad i Lokalise och återläst. |
| 2829 | `component::zwave_js::config::step::manual::data::url` | URL | URL | URL | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2830 | `component::zwave_js::config::step::on_supervisor::data::use_addon` | Use the Z-Wave JS app | Använd Z-Wave JS-tillägget | Använd Z-Wave JS-appen | Aktuell källtext kallar tjänsten app. Ändringen sparad i Lokalise och återläst. |
| 2831 | `component::zwave_js::config::step::on_supervisor::description` | Do you want to use the Z-Wave JS app? | Vill du använda Z-Wave JS-tillägget? | Vill du använda Z-Wave JS-appen? | Aktuell källtext kallar tjänsten app. Ändringen sparad i Lokalise och återläst. |
| 2832 | `component::zwave_js::config::step::on_supervisor::title` | Select connection method | Välj anslutningsmetod | Välj anslutningsmetod | Radgranskad; befintlig översättning behålls. |
| 2833 | `component::zwave_js::config::step::configure_addon::data::usb_path` | USB device path | USB-enhetens sökväg | USB-enhetens sökväg | Historisk Lokalise-nyckel utan matchande aktuell Core-källväg; tidigare identifierad i Git-historikrapporten, måltexten behålls och källvägen följs upp. |
| 2834 | `component::zwave_js::config::step::configure_addon::title` | Enter the Z-Wave add-on configuration | Ange konfigurationen för Z-Wave JS-tillägget | Ange konfigurationen för Z-Wave JS-tillägget | Historisk Lokalise-nyckel utan matchande aktuell Core-källväg; tidigare identifierad i Git-historikrapporten, måltexten behålls och källvägen följs upp. |
| 2835 | `component::number::device_automation::action_type::set_value` | Set value for {entity_name} | Ange värde för {entity_name} | Ange värde för {entity_name} | Radgranskad; befintlig översättning behålls. |
| 2837 | `component::huisbaasje::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2838 | `component::huisbaasje::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2839 | `component::huisbaasje::config::error::unknown` | Unexpected error | Oväntat fel | Oväntat fel | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2840 | `component::huisbaasje::config::step::user::data::password` | Password | Lösenord | Lösenord | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2841 | `component::huisbaasje::config::step::user::data::username` | Username | Användarnamn | Användarnamn | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2842 | `component::fritzbox_callmonitor::config::abort::already_configured` | Device is already configured | Enheten är redan konfigurerad | Enheten är redan konfigurerad | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2843 | `component::fritzbox_callmonitor::config::abort::insufficient_permissions` | User has insufficient permissions to access FRITZ!Box settings and its phonebooks. | Användaren har otillräckliga behörigheter för att komma åt AVM FRITZ!Box-inställningarna och dess telefonböcker. | Användaren har otillräckliga behörigheter för att komma åt AVM FRITZ!Box-inställningarna och dess telefonböcker. | Radgranskad; befintlig översättning behålls. |
| 2844 | `component::fritzbox_callmonitor::config::abort::no_devices_found` | No devices found on the network | Inga enheter hittades i nätverket | Inga enheter hittades i nätverket | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2845 | `component::fritzbox_callmonitor::config::error::invalid_auth` | Invalid authentication | Ogiltig autentisering | Ogiltig autentisering | Radgranskad; befintlig översättning behålls. Referensägare liveverifierad. |
| 2846 | `component::fritzbox_callmonitor::config::flow_title` | {name} | {name} | {name} | Radgranskad; befintlig översättning behålls. |

## Osäkerheter och verktyg

- Somfy MyLink-källkod hanterar shade-enheter genom en cover-plattform; här översätts det kontextuellt som solskydd. Lutron Caséta-händelser gäller fysiska fjärrkontrollknappar. Z-Wave-källan kallar tjänsten app, därför har aktuella app-rader harmoniserats.
- Fem historiska nycklar saknar aktuell Core-källväg: UniFi reauth_successful och Z-Wave already_in_progress, äldre hassio_confirm-titel, configure_addon usb_path och configure_addon title. Alla fem identifierades redan i Git-historikrapporten 2026-11-29; måltexterna har inte omtolkats och följs upp där.
- `svlang skrivregler --enable-interpunktion`: inga fel. `svlang svengelska`: inga träffar. Platshållare matchar 120/120.
- Alla fjorton aktuella Lokalise-ändringar skrevs via API och lästes tillbaka. Reviewed-flaggan kan inte sättas med tillgänglig API-behörighet. QA, fullständigt manifest, källrevision och TMX ingår.
