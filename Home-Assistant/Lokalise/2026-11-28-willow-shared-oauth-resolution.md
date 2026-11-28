# Willow OAuth2-källuppföljning · 2026-11-28

## Resultat

Lokalise-nyckeln `component::willow::config::abort::oauth_implementation_unavailable` (key ID `931975928`, translation ID `9700185193`) saknar egen post i Willow-integreringens aktuella `strings.json`. Detta är väntat: `homeassistant/helpers/config_entry_oauth2_flow.py` anger att de delade OAuth2-avbrotten översätts av Home Assistant-integreringen så att varje flöde inte behöver duplicera dem. Testet `tests/helpers/test_config_entry_oauth2_flow.py::test_abort_if_oauth_implementation_unavailable` bekräftar att resultatets `translation_domain` är `HOMEASSISTANT_DOMAIN`.

`homeassistant/strings.json` mappar `oauth_implementation_unavailable` till `common::config_flow::abort::oauth2_implementation_unavailable`. Den delade Lokalise-posten `component::homeassistant::config::abort::oauth_implementation_unavailable` (key ID `921252341`, translation ID `9561554837`) verifierades live: engelska `No OAuth2 implementations are currently available.` och svenska `Inga OAuth2-implementationer är tillgängliga just nu.` Canonical TMX innehåller den delade posten.

## TMX-åtgärd

Den föråldrade Willow-specifika posten togs bort ur den aktiva kanoniska TMX-filen. Den historiska QA och API-readbacken finns kvar i äldre rapporter; källfrånvarande strängar ska inte ligga som aktiva TM-par. Willow använder fortsatt den delade Home Assistant-översättningen. Ingen ändring behövdes i Lokalise.

Verifierad Core-revision: `1d07105b760c73093145526a51758938e87cc658`.
