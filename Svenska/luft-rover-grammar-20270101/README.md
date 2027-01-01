# Luft – svensk språkgranskning

Två kontextuella korrigeringar i Rover och tangentbordsredigeraren. Singularformen anger nu en träff och tangentföljden beskrivs tydligare. Ändringarna sparades i Babblebird. API-kontrollen i verification.json visar att båda värdena återlästes oförändrade från källan och med sparad översättning.

## Kontroller

build.py kontrollerar Fluent-syntax och variabelnamn. msgfmt kontrollerar arkivets PO-format. l10n-lint, svlang, Hunspell, termbanken och översättningsminnet kördes på urvalet. Resultaten finns i respektive fil. Automatiska träffar behöver bedömas i sitt sammanhang. Arkivet är ett granskningsunderlag och innebär ingen formell godkännandemarkering.
