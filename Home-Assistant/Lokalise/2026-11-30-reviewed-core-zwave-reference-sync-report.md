# Retroaktiv Home Assistant Z-Wave-referenssynkronisering

37 nycklar uppdaterades via Lokalise API och lästes tillbaka efter granskning av återanvända Z-Wave-fält. Samtliga relevanta strängar i aktuella källor refererar till samma sex `set_value`-ägare. Detta inkluderar alla 36 aktuella referensmål i sju Z-Wave-tjänster och de sex ägarnycklarna samt sex direktöversatta motsvarigheter i `invoke_cc_api`.

## Ändringar

| Fullständig nyckel | Befintlig text | Sparad text |
|---|---|---|
| `component::zwave_js::services::set_value::fields::area_id::description` | Det eller de områden som ska vara mål för åtgärden. Om ett område anges kommer alla Z-wave-enheter och -entiteter i det området att vara mål för åtgärden. | Området eller områdena som omfattas av åtgärden. Om ett område anges omfattar åtgärden alla Z-Wave-enheter och entiteter i området. |
| `component::zwave_js::services::set_value::fields::area_id::name` | Områdes-ID(n) | Områdes-ID:n |
| `component::zwave_js::services::set_value::fields::device_id::description` | De enhet(er) som är mål för åtgärden. | Enheten eller enheterna som omfattas av åtgärden. |
| `component::zwave_js::services::set_value::fields::device_id::name` | Enhets-ID(n) | Enhets-ID:n |
| `component::zwave_js::services::set_value::fields::entity_id::name` | Entitets-ID(n) | Entitets-ID:n |
| `component::zwave_js::services::bulk_set_partial_config_parameters::fields::area_id::description` | Det eller de områden som ska vara mål för åtgärden. Om ett område anges kommer alla Z-wave-enheter och -entiteter i det området att vara mål för åtgärden. | Området eller områdena som omfattas av åtgärden. Om ett område anges omfattar åtgärden alla Z-Wave-enheter och entiteter i området. |
| `component::zwave_js::services::bulk_set_partial_config_parameters::fields::area_id::name` | Områdes-ID(n) | Områdes-ID:n |
| `component::zwave_js::services::bulk_set_partial_config_parameters::fields::device_id::description` | De enhet(er) som är mål för åtgärden. | Enheten eller enheterna som omfattas av åtgärden. |
| `component::zwave_js::services::bulk_set_partial_config_parameters::fields::device_id::name` | Enhets-ID(n) | Enhets-ID:n |
| `component::zwave_js::services::bulk_set_partial_config_parameters::fields::entity_id::name` | Entitets-ID(n) | Entitets-ID:n |
| `component::zwave_js::services::multicast_set_value::fields::area_id::description` | Det eller de områden som ska vara mål för åtgärden. Om ett område anges kommer alla Z-wave-enheter och -entiteter i det området att vara mål för åtgärden. | Området eller områdena som omfattas av åtgärden. Om ett område anges omfattar åtgärden alla Z-Wave-enheter och entiteter i området. |
| `component::zwave_js::services::multicast_set_value::fields::area_id::name` | Områdes-ID(n) | Områdes-ID:n |
| `component::zwave_js::services::multicast_set_value::fields::device_id::description` | De enhet(er) som är mål för åtgärden. | Enheten eller enheterna som omfattas av åtgärden. |
| `component::zwave_js::services::multicast_set_value::fields::device_id::name` | Enhets-ID(n) | Enhets-ID:n |
| `component::zwave_js::services::multicast_set_value::fields::entity_id::name` | Entitets-ID(n) | Entitets-ID:n |
| `component::zwave_js::services::ping::fields::area_id::description` | Det eller de områden som ska vara mål för åtgärden. Om ett område anges kommer alla Z-wave-enheter och -entiteter i det området att vara mål för åtgärden. | Området eller områdena som omfattas av åtgärden. Om ett område anges omfattar åtgärden alla Z-Wave-enheter och entiteter i området. |
| `component::zwave_js::services::ping::fields::area_id::name` | Områdes-ID(n) | Områdes-ID:n |
| `component::zwave_js::services::ping::fields::device_id::description` | De enhet(er) som är mål för åtgärden. | Enheten eller enheterna som omfattas av åtgärden. |
| `component::zwave_js::services::ping::fields::device_id::name` | Enhets-ID(n) | Enhets-ID:n |
| `component::zwave_js::services::ping::fields::entity_id::name` | Entitets-ID(n) | Entitets-ID:n |
| `component::zwave_js::services::refresh_notifications::fields::area_id::description` | Det eller de områden som ska vara mål för åtgärden. Om ett område anges kommer alla Z-wave-enheter och -entiteter i det området att vara mål för åtgärden. | Området eller områdena som omfattas av åtgärden. Om ett område anges omfattar åtgärden alla Z-Wave-enheter och entiteter i området. |
| `component::zwave_js::services::refresh_notifications::fields::area_id::name` | Områdes-ID(n) | Områdes-ID:n |
| `component::zwave_js::services::refresh_notifications::fields::device_id::description` | De enhet(er) som är mål för åtgärden. | Enheten eller enheterna som omfattas av åtgärden. |
| `component::zwave_js::services::refresh_notifications::fields::device_id::name` | Enhets-ID(n) | Enhets-ID:n |
| `component::zwave_js::services::refresh_notifications::fields::entity_id::name` | Entitets-ID(n) | Entitets-ID:n |
| `component::zwave_js::services::reset_meter::fields::area_id::description` | Det eller de områden som ska vara mål för åtgärden. Om ett område anges kommer alla Z-wave-enheter och -entiteter i det området att vara mål för åtgärden. | Området eller områdena som omfattas av åtgärden. Om ett område anges omfattar åtgärden alla Z-Wave-enheter och entiteter i området. |
| `component::zwave_js::services::reset_meter::fields::area_id::name` | Områdes-ID(n) | Områdes-ID:n |
| `component::zwave_js::services::reset_meter::fields::device_id::description` | De enhet(er) som är mål för åtgärden. | Enheten eller enheterna som omfattas av åtgärden. |
| `component::zwave_js::services::reset_meter::fields::device_id::name` | Enhets-ID(n) | Enhets-ID:n |
| `component::zwave_js::services::reset_meter::fields::entity_id::name` | Entitets-ID(n) | Entitets-ID:n |
| `component::zwave_js::services::set_config_parameter::fields::area_id::description` | Det eller de områden som ska vara mål för åtgärden. Om ett område anges kommer alla Z-wave-enheter och -entiteter i det området att vara mål för åtgärden. | Området eller områdena som omfattas av åtgärden. Om ett område anges omfattar åtgärden alla Z-Wave-enheter och entiteter i området. |
| `component::zwave_js::services::set_config_parameter::fields::area_id::name` | Områdes-ID(n) | Områdes-ID:n |
| `component::zwave_js::services::set_config_parameter::fields::device_id::description` | De enhet(er) som är mål för åtgärden. | Enheten eller enheterna som omfattas av åtgärden. |
| `component::zwave_js::services::set_config_parameter::fields::device_id::name` | Enhets-ID(n) | Enhets-ID:n |
| `component::zwave_js::services::set_config_parameter::fields::entity_id::name` | Entitets-ID(n) | Entitets-ID:n |
| `component::zwave_js::services::invoke_cc_api::fields::area_id::description` | Område(n) som omfattas av åtgärden. Om ett område anges omfattas alla Z-Wave-enheter och entiteter i området av åtgärden. | Området eller områdena som omfattas av åtgärden. Om ett område anges omfattar åtgärden alla Z-Wave-enheter och entiteter i området. |
| `component::zwave_js::services::invoke_cc_api::fields::device_id::description` | Enhet(er) som omfattas av åtgärden. | Enheten eller enheterna som omfattas av åtgärden. |

Alla 37 uppdaterade Lokalise-värden lästes tillbaka. Källreferenser och engelska texter matchar. `svlang skrivregler` gav inga fel. Hunspell gav inga träffar. Granskningsflaggor ändrades inte.
