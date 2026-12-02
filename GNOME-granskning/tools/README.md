# GNOME-inventeringens rapportbyggare

Kör `python3 build_gnome_sv_inventory.py` i den här katalogen. Byggaren skriver HTML- och Markdown-rapporten till katalogen `GNOME-granskning/` och återanvänder `inventory-source-cache.json` under samma UTC-kalenderdag. En ny fullständig hämtning från Damned Lies görs högst en gång per dag, när cachen saknas eller kommer från en tidigare UTC-dag.

Rapporten innehåller GNOME:s översättningsstatus, en separat rad med granskningsstatistik, sökfält, statusfilter, räknare för filtrerade rader och sorterbara katalogtabeller.
