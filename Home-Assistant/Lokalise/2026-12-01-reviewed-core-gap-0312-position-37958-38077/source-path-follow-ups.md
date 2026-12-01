# Källsökvägar att följa upp – batch 0312

Dessa Lokalise-poster saknar en exakt motsvarighet i den kontrollerade Home Assistant Core-källan `caed1d35c8939e89e5a4431cb4e0efb5429eefca`. De behålls historiskt i TMX med uppföljningsstatus; ingen nyckel mappas utan belägg.

## Position 38 037 — `component::nibe_heatpump::exceptions::write_denied::message`

Nibe har nu `write_failed` med annan engelsk text som även innehåller `{error}`. Bekräfta faktisk runtime-användning innan eventuell mappning.

## Position 38 060 — `component::bring::exceptions::entry_not_loaded::message`

Ingen motsvarande nyckel hittades i aktuell `strings.json` eller Python-källkod. Behåll som historisk Lokalise-sökväg tills runtime-användning kan bekräftas.
