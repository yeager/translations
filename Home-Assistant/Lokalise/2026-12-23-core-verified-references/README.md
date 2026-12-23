# HA Core – komplettering av nya nycklar

23 tomma svenska mål i Lokalise kompletterades. 14 mål hämtades från sina uttryckliga källreferenser. De övriga följde befintliga HA-formuleringar i översättningsminnet efter kontroll mot aktuell källkod.

Core-revisionen var `1df285db9e72844c5aad46d6ff8fe47269116c15`. Källtext, nyckel-ID, svenska måls tomhet och referenser kontrollerades före skrivning. Alla 23 mål återlästes från Lokalise med exakt text och `is_unverified=false`.

`l10n-lint` gav 0 fel och 0 varningar. svlang gav inga skrivregelfel eller anglicismer. Hunspell flaggade endast delen `title` av platshållaren `{integration_title}`. HA:s kanoniska TMX och relevanta FOSS-termer användes som stöd. Tidigare granskade mål lämnades orörda.
