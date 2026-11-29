# Home Assistant Core source-text report

Date: 2026-11-29

- Repository: `home-assistant/core`
- Issue: [#195310](https://github.com/home-assistant/core/issues/195310) (open)
- Source file: `homeassistant/components/scrape/strings.json`
- Full key: `component::scrape::config_subentries::entity::step::user::data_description::select`
- Source text: `Defines what tag to search for. Check Beautifulsoup CSS selectors for details.`
- Suggested correction: `Check the Beautiful Soup CSS selectors for details.`
- Reason: the third-party library name is styled “Beautiful Soup”; the source currently concatenates and lowercases it.
- Impact: source-text spelling/style only; no runtime behavior change.

No other unambiguous source-code text errors were found in this reviewed range.
