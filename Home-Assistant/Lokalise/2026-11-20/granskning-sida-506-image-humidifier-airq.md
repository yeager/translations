# Home Assistant Core – svensk granskning, sida 506

Datum: 2026-11-20  
Status: granskad; **inga ändringar behövdes i Lokalise**.

Granskade nycklar omfattar Image, Humidifier och AirQ. Kemiska ämnesnamn, mätbegrepp och referenser är korrekta på svenska. Ingen ändring sparades.

## Komplettering 2026-11-29 — batch 78

Källvägen för en äldre AirQ-mätare kontrollerades igen. `absolute_humidity` saknas i aktuell `strings.json` och i integrationens sensorlista; posten är därför en olöst källuppföljning, inte ett verifierat aktivt strängmål.
