# Uppföljningar

- `component::unifiprotect::entity::number::auto_lock_timeout::name` (36826) och `component::unifiprotect::entity::binary_sensor::package_detected::name` (36809) saknas i aktuell Core strings.json och kod; historiskt Lokalise-värde behölls, källväg behöver bekräftas.
- Fem andra äldre UniFi Protect-nycklar i batchen saknas i aktuell källtext; de har märkts som source-path-follow-up i TMX. Samtliga saknade nycklar är äldre källvägar, inte tomma mål.
- Locale review-status kunde inte ändras via Lokalise API (tidigare HTTP 403, batch 0299); alla 120 mål har is_unverified=false. Inga nya statusförsök gjordes.
- Home Assistant-källrevision: `45570187c1096169efe67aad1dcf0890aef6f935`.
