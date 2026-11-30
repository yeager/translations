# GNOME-inventeringens rapportbyggare

Kör `python3 build_gnome_sv_inventory.py` i den här katalogen. Byggaren skriver HTML- och Markdown-rapporten till katalogen `GNOME-granskning/` och återanvänder `inventory-source-cache.json` i 24 timmar. En ny fullständig hämtning från Damned Lies sker först när cachen saknas eller har löpt ut.

Rapporten innehåller GNOME:s översättningsstatus, en separat rad med granskningsstatistik, sökfält, statusfilter, räknare för filtrerade rader och sorterbara katalogtabeller.
