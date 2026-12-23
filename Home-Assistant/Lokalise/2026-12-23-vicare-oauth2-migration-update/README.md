# ViCare OAuth2-migrering: uppdaterad svensk instruktion

Datum: 2026-12-23. Rättningen är sparad direkt i Lokalise och verifierad med API-readback.

## Vad ändrades

Nyckeln `component::vicare::issues::update_redirect_uri::description` hade en svensk text från den tidigare källversionen. Den sade att den befintliga sessionen fortsätter fungera, kallade uppdateringen icke-brådskande och utelämnade att URI:n `vicare://oauth-callback/everest` från äldre guider inte fungerar.

Den aktuella HA Core-källtexten säger att sessionen som följde med migreringen löper ut efter cirka 180 dagar, instruerar användaren att lägga till `{redirect_url}` i API-klienten och sedan autentisera på nytt via **Reconfigure**, samt varnar uttryckligen för den gamla URI:n. Den svenska texten har uppdaterats så att samtliga dessa fakta och stegen finns med.

## Verifiering

- Källfil: `homeassistant/components/vicare/strings.json`.
- HA Core commit: `454105a479c32624746b2b963a4a0a572799637b`.
- Lokalise preflight bekräftade nyckel-ID, översättnings-ID, exakt engelskt segment och tidigare svenska text.
- API-readback matchar den nya svenska texten exakt. `is_fuzzy=false`, `is_unverified=false`.
- `l10n-lint`: en post, 0 fel och 0 varningar; platshållare och URL-markörer bevarade.
- `svlang skrivregler`: inga fel. `svlang consistency`: ren. `svlang svengelska`: inga träffar.
- Hunspell-sv flaggade endast Viessmann och Developer, egennamn i portalnamnet.
- `msgfmt`: meddelandet kompilerades, inga fatala fel.
- HA:s kanoniska TMX innehåller den äldre engelska källtexten och gamla översättningen. Den bedömdes som inaktuell eftersom den aktuella källan ändrades efter TMX-versionen. Den gemensamma FOSS-termkällan stöder bland annat “autentisera på nytt” och “URI”.
