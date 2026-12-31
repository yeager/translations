# Strata – samlat lokalt delutkast

build.py sammanför de tre senaste granskningarna med de befintliga svenska GUI- och GTUI-katalogerna. Sex ytterligare texter har jämförts med källan och formulerats för sammanhanget. Källrevisioner finns i refs.json.

De tre *-sv.partial.json-filerna innehåller endast befintliga eller granskade svenska värden. *-missing.json visar återstående källtexter. coverage.json redovisar täckningen. Filerna är ofullständiga och ska inte ersätta kompletta kataloger i en leverans.

Bygget läser granskningsresultaten från syskonkatalogerna strata-gtui-sv-review-20261231, strata-live-sv-review-20261231 och strata-monitor-sv-review-20261231. Dessa finns också arkiverade i yeager/translations.

PR 10838 har ännu inte uppdaterats. Övriga kataloger och konflikter återstår.
