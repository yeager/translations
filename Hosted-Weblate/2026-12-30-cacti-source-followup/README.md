# Cacti – kontroll mot källkod

16 av 17 föreslagna rättelser hittades som exakta källsträngar i de sparade pluginrevisionernas PHP- och JavaScript-kod. För den återstående strängen, ”The Device has no Stream Data Sources.”, hittades närliggande texter men ingen exakt träff. Kontrollera aktuell Stream-revision före inskickning.

source-matches.json anger revision, fil, rad och filhash. check.py läser pluginernas källträd från /tmp/cacti-followup-source. Träden hämtades från Cacti/plugin_<namn> på GitHub vid revisionerna i cacti-sv/qa/source-revisions.json. Weblates API var otillgängligt med HTTP 520 vid senaste försöket. Inga nya rättelser skickades in.
